# Prompt: the live draw list

Paste this into a Claude chat in this repo, with the saved Zoom chat attached or its path filled in.

---

We're doing Ana's live draw. Only people who wrote "draw" in the Zoom chat take part, one entry each. Give me a clean list I can copy so Ana can paste it into the wheel.

Files:
- Zoom chat: `<path to the saved chat .txt>`
- Participant report with emails, if I have one: `<path to the .csv, or "none">`
- Only count messages between `<start time, or "whole chat">` and `<end time, or "whole chat">` (the times as they appear in the chat file).
- Also leave out: `<team names on the call besides Ana and Sean, or "nobody else">`

Do this:
1. Run `python3 tools/draw/draw.py "<chat>" --participants "<csv>" --from <start> --to <end> --exclude "<name>"`, leaving out any option I didn't give. It writes `wheel.txt`, `entries.csv` and `review.txt` next to the chat.
2. Read the chat file yourself as well, and check the script's list against it: everyone who wrote "draw" is on it once, nobody who didn't is on it, and Ana, Sean and the team are not on it.
3. Show me what's in `review.txt` (misspelled "draw"s, which are already on the list, and names too short to read) and ask me about anything that needs a decision. Don't add or drop anyone without asking.
4. Then give me the final list in one code block: one full name per line, nothing else, ready to paste into the wheel. Zoom extras are cut ("Jill Hart-The Coach's Alchemist" becomes "Jill Hart", "Karen she/her" becomes "Karen").
5. Under it, say how many people are on the wheel and how many repeat "draw" messages were left out.

Rules:
- One entry per person, however many times they typed "draw". People are matched by Zoom name and, if there's a participant report, by email, so a renamed or rejoined person still counts once.
- Misspellings count: "draww", "drawww", "drw", "darw", "draq" are all in. Words that only contain "draw" ("drawing", "withdraw") don't count, and neither does "drew".
- Don't invent or guess names or emails. If a Zoom name has no real name in it, ask me.
- Don't send anything to anyone. When a name is drawn, look it up in `entries.csv` and give me the full Zoom name and email, if we have one, so we can contact the winner.
- No em dashes.

---

## How to get the files from Zoom

- **The chat:** during the call, open Chat, then **⋯ → Save chat**. After the call it's in the Zoom folder in Documents, as `meeting_saved_chat.txt`. Save it before the meeting ends: Zoom only keeps it automatically if auto-save is on.
- **Emails (optional):** zoom.us → **Reports → Usage**, find the meeting, click the participant count, tick "Show unique users", then **Export**. Only needed to catch someone who renamed themselves or joined from two devices.
