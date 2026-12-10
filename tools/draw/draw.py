#!/usr/bin/env python3
"""Ana's live draw: turn a saved Zoom chat into a clean list for the wheel.

Who counts: anyone who wrote "draw" in the chat (any case, on its own or in a sentence: "draw", "DRAW!",
"draw please"), misspellings included ("draww", "drawww", "drw", "darw", "draq", "sraw"; Sean, Dec 11). Words that
only contain it ("drawing", "withdraw", "drawer") do not count, and neither does "drew".

One entry per person. People are matched by their Zoom name; with a participant report (Zoom > Reports >
Usage > Participants, exported as CSV) they are matched by email too, so someone who renamed themselves mid-call
or joined twice still gets one entry.

Usage:
  python3 tools/draw/draw.py CHAT.txt [--participants PARTICIPANTS.csv] [--exclude "Ana Calin" --exclude Sean]
                                     [--from 19:40:00] [--to 20:05:00] [--out DIR]

Writes to DIR (default: next to the chat file):
  wheel.txt     one full name per line, ready to paste into the wheel
  entries.csv   wheel name, full Zoom name, email (if known), time of their first "draw"
  review.txt    misspelled entries (added, listed so you can see them) and anything else to look at
Prints the same summary.
"""
import argparse, csv, os, re, sys, unicodedata

HOSTS = ['ana calin', 'ana', 'sean', 'sean canela', 'how we grow', 'host', 'co-host']

# Zoom's saved chat, old and new layouts:
#   19:42:10 From  Jane Doe  to  Everyone: draw
#   19:42:10 From Jane Doe To Everyone:\n\tdraw
#   19:42:10	 From Jane Doe : draw
#   2026-12-10 01:01:15 From Jane Doe to Everyone:\n\tdraw   (2026 layout: a date first; replies quote the earlier
#   message on a "Replying to ..." line, and reactions follow as "Name:❤️" or "Name, Name:👍🏻")
LINE = re.compile(r'^(?:\d{4}-\d{2}-\d{2}\s+)?(\d{1,2}:\d{2}:\d{2})\s+From\s+(.+?)(?:\s+to\s+(.+?))?\s*:\s?(.*)$', re.I)
# "draw" and its misspellings, as a whole word: draww, drawww, draaw, drw, darw, dtaw, sraw, eraw, draq, drae...
DRAW = re.compile(r'(?<![a-z])(dra+w+|drw+|darw+|d[rtey]a+w+|[sef]ra+w+|dra+[qe]|drqw+|dr4w+)(?![a-z])', re.I)
EXACT = re.compile(r'(?<![a-z])draw(?![a-z])', re.I)
REPLY = re.compile(r'^Replying to ".*":\s*$', re.I)
REACTION = re.compile(r'^[^:\n]{1,300}:\s*[^\w\s]{1,12}\s*$')


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.lower())).strip()


def clean_name(raw):
    # drop Zoom extras: "(she/her)", "| Coach", emoji, "iPhone"
    n = re.sub(r'\(.*?\)|\[.*?\]', ' ', raw)
    n = re.sub(r'(?i)\b(she|he|they)\s*/\s*(her|him|them|they|she|he)(\s*/\s*\w+)?\b', ' ', n)   # "Karen she/her"
    n = n.lstrip('@')   # "@AccessNewEarth"
    n = re.split(r'\s[|/\-]\s', n)[0]
    # "Jill Hart-The Coach's Alchemist": a tagline glued on with a hyphen. Cut only when both sides have 2+ words,
    # so "Mary-Jane Smith" and "Anna Smith-Jones" stay whole.
    m = re.match(r'^(\S+\s+\S[^-]*?)-(\S+(?:\s+\S+)+)$', n.strip())
    if m:
        n = m.group(1)
    n = ''.join(ch for ch in n if unicodedata.category(ch)[0] in 'LNZP' or ch in " '-")
    n = re.sub(r"(?i)\b(iphone|ipad|android|samsung|galaxy|'s)\b", ' ', n)
    return re.sub(r'\s+', ' ', n).strip(" .,'-")


def tidy_case(name):
    # "jill hart" or "JILL HART" reads better on the wheel as "Jill Hart"; mixed case is left as typed
    if name.islower() or name.isupper():
        return name.title()
    return name[:1].upper() + name[1:]   # "tatiana Garabedian" -> "Tatiana Garabedian"; "de Jong" inside stays


def read_chat(path):
    msgs, cur = [], None
    with open(path, encoding='utf-8-sig', errors='replace') as fh:
        for raw in fh:
            line = raw.rstrip('\n')
            m = LINE.match(line.strip())
            if m:
                t, who, to, text = m.groups()
                cur = {'time': t, 'who': who.strip(), 'to': (to or 'Everyone').strip(), 'text': text.strip()}
                msgs.append(cur)
            elif cur is not None and line.strip():
                body = line.strip()
                if REPLY.match(body) or REACTION.match(body):
                    continue   # someone else's words or an emoji reaction, not this person's message
                cur['text'] = (cur['text'] + ' ' + body).strip()   # new layouts: the message is on the next line
    return msgs


def tsec(t):
    h, m, s = (int(x) for x in t.split(':'))
    return h * 3600 + m * 60 + s


def read_participants(path):
    by_name = {}
    with open(path, encoding='utf-8-sig', errors='replace') as fh:
        rows = list(csv.reader(fh))
    head = None
    for i, r in enumerate(rows):
        low = [c.strip().lower() for c in r]
        if any('name' in c for c in low) and any('email' in c for c in low):
            head = i
            break
    if head is None:
        return by_name
    low = [c.strip().lower() for c in rows[head]]
    ni = next(i for i, c in enumerate(low) if 'name' in c)
    ei = next(i for i, c in enumerate(low) if 'email' in c)
    for r in rows[head + 1:]:
        if len(r) > max(ni, ei) and r[ei].strip():
            by_name.setdefault(norm(r[ni]), r[ei].strip().lower())
    return by_name


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('chat')
    ap.add_argument('--participants')
    ap.add_argument('--exclude', action='append', default=[])
    ap.add_argument('--from', dest='start')
    ap.add_argument('--to', dest='end')
    ap.add_argument('--out')
    a = ap.parse_args()

    hosts = set(norm(h) for h in HOSTS + a.exclude)
    emails = read_participants(a.participants) if a.participants else {}
    msgs = read_chat(a.chat)
    if not msgs:
        sys.exit('No chat lines found. Is this the saved Zoom chat (.txt)?')

    people, review = {}, []
    for m in msgs:
        if a.start and tsec(m['time']) < tsec(a.start):
            continue
        if a.end and tsec(m['time']) > tsec(a.end):
            continue
        who = clean_name(m['who'])
        if not who or norm(who) in hosts or norm(m['who']) in hosts:
            continue
        hit = DRAW.search(m['text'])
        if not hit:
            continue
        if not EXACT.search(m['text']):
            review.append(f"{m['time']}  {m['who']}: {m['text']}   (misspelled \"draw\", added)")
        # a private message to the host counts too: they wrote "draw" in the chat
        email = emails.get(norm(m['who'])) or emails.get(norm(who)) or ''
        key = 'e:' + email if email else 'n:' + norm(who)
        if key not in people:
            people[key] = {'full': tidy_case(who), 'email': email, 'time': m['time'], 'raw': m['who']}

    # the wheel shows the full name (Sean, Dec 11), cleaned of Zoom extras like "| Coach" or "(she/her)"
    entries = list(people.values())
    for p in entries:
        p['wheel'] = p['full']
    groups = {}
    for p in entries:
        groups.setdefault(p['wheel'].lower(), []).append(p)
    for dup in groups.values():
        if len(dup) > 1:
            review.append('Same name, different people (by email): ' + ', '.join(f"{p['full']} <{p['email']}>" for p in dup)
                          + '. They are on the wheel twice; tell them apart when one wins.')
    for p in entries:
        if len(re.sub(r'[^A-Za-z]', '', p['wheel'])) < 2:
            review.append(f"Name too short to read on the wheel: {p['raw']!r}. Ask Sean what to put, or leave it.")

    entries.sort(key=lambda p: tsec(p['time']))
    out = a.out or os.path.dirname(os.path.abspath(a.chat))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'wheel.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(p['wheel'] for p in entries) + '\n')
    with open(os.path.join(out, 'entries.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['wheel name', 'zoom name', 'email', 'first draw at'])
        for p in entries:
            w.writerow([p['wheel'], p['raw'], p['email'], p['time']])
    with open(os.path.join(out, 'review.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(review) + ('\n' if review else 'Nothing to review.\n'))

    total_draw = sum(1 for m in msgs if DRAW.search(m['text']))
    print(f'{len(msgs)} chat messages, {total_draw} with "draw", {len(entries)} people on the wheel '
          f'({total_draw - len(entries)} repeats or host messages left out).')
    if not emails and a.participants:
        print('Participant report had no Name and Email columns: matched by Zoom name only.')
    elif not a.participants:
        print('No participant report: matched by Zoom name only (someone who renamed themselves could appear twice).')
    print(f'Files: {out}/wheel.txt, entries.csv, review.txt')
    if review:
        print('\nTo review:\n' + '\n'.join(review))
    print('\n--- wheel.txt ---\n' + '\n'.join(p['wheel'] for p in entries))


if __name__ == '__main__':
    main()
