#!/usr/bin/env python3
"""Writes /replays/ and /replays/day-1|2|3/ for the Exit Plan site from one template.
Run from the 2026-ana-calin checkout root."""
import os, json

SLIDES = {
    1: [('title-day1', 'Day 1 title slide: Find your first readers'),
        ('day1-p5', 'Mine started with twelve readers. Today, about 80,000 people read it'),
        ('day1-p51', 'How did I get here? The hard way'),
        ('day1-p16', 'Two copies, the workshop that barely sold'),
        ('day1-p17', 'A whole stadium, and I forgot to sell tickets'),
        ('day1-p20', 'What have my readers already asked me to help them do?'),
        ('day1-p38', 'Your Exit Plan is a one-page plan to earn from what you know')],
    2: [('title-day2', 'Day 2 title slide: Choose a product worth building a business around'),
        ('day2-p88', 'The value staircase'),
        ('day2-p105', 'Listen for questions about buying'),
        ('day2-p108', 'Three questions before you build it'),
        ('day2-p141', 'The order I use now: ask, sell it, then build')],
    3: [('title-day3', 'Day 3 title slide: From your first sale to steady income'),
        ('day3-p37', 'A clear email answers four things. Who it’s for, what they get, the price, how to buy'),
        ('day3-p35', 'The whole email she sends. Subject: The Return is open'),
        ('day3-p52', 'Where does the next sale come from? I put the offer where people are already reading'),
        ('day3-p63', 'One round. Invite real people, make the one offer they ask for, sell it by email, deliver, go again')],
}
INSIDE = {
    1: ['Why my first workshop sold two copies', 'The question I missed, and the one to ask your readers', 'Your Exit Plan: one page to earn from what you know'],
    2: ['The value staircase: what people still pay for', 'Three questions to ask before you build', 'How to pick a first price to try'],
    3: [],
}
TITLE = {1: 'Find your first readers and give them a reason to choose you.',
         2: 'Choose a product worth building a business around.',
         3: 'From your first sale to steady income.'}
SHORT = {1: 'Your people', 2: 'What to sell', 3: 'The path'}


def page(day):
    # day 0 = /replays/: the newest open replay, picked in the browser
    slides = SLIDES[day or 2]
    imgs = ''.join('<img src="/img/slides/%s.webp" alt="Slide: %s" width="800" height="450"%s>' % (f, a, '' if i < 3 else ' loading="lazy"') for i, (f, a) in enumerate(slides))
    dup = ''.join('<img src="/img/slides/%s.webp" alt="" width="800" height="450" loading="lazy">' % f for f, a in slides)
    canon = '/replays/' + ('day-%d/' % day if day else '')
    return TEMPLATE.replace('{{IMGS}}', imgs).replace('{{DUP}}', dup).replace('{{DAY}}', str(day)).replace('{{THUMB}}', str(day or 2)).replace('{{CANON}}', canon) \
        .replace('{{DATA}}', json.dumps({'slides': {k: [f for f, a in v] for k, v in SLIDES.items()}, 'inside': INSIDE, 'title': TITLE, 'short': SHORT}, ensure_ascii=False)) \
        .replace('{{T}}', ('Day %d replay' % day) if day else 'Replays') \
        .replace('{{INITIAL_TITLE}}', ('Watch the Day %d <em>replay</em>.' % day) if day else 'Watch the <em>replays</em>.')


TEMPLATE = r'''<!doctype html>
<html lang="en">
<head>
<!-- exitplan.howwegrowtoday.com{{CANON}} (Thea, Dec 10). Written by tools/replays/gen_replays.py: edit that, not this.
     The Substack link to the free replays: first name and email, then straight to the replay page. /replays/ picks the
     newest replay still open; /replays/day-N/ is one day. Same sign-up as /zoom/ (api/ana-register.js: Kit form,
     Flodesk, the Registrants Sheet), with ref=substack and utm_medium=replays. Windows from assets/replay-settings.js. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#FFF8EE">
<title>The Exit Plan · {{T}}</title>
<meta name="description" content="Watch the free replays of The Exit Plan with Ana Calin.">
<meta property="og:title" content="The Exit Plan · {{T}}">
<meta property="og:description" content="Watch the free replays of The Exit Plan with Ana Calin.">
<meta property="og:image" content="https://exitplan.howwegrowtoday.com/img/share-exit-plan-first-h-20261114.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/fav/favicon.ico?v=dc986e96" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/img/fav/favicon-32.png?v=dc986e96">
<link rel="icon" type="image/png" sizes="192x192" href="/img/fav/favicon-192.png?v=dc986e96">
<link rel="apple-touch-icon" href="/img/fav/apple-touch-icon.png?v=dc986e96">
<link rel="preload" as="image" href="/img/real/ana-zoom-live.webp">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/g/manrope-normal-b222d8.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/g/instrument-serif-normal-c008db.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/g/instrument-serif-italic-26082c.woff2" crossorigin>
<style>@font-face{font-family:'Instrument Serif';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/g/instrument-serif-normal-c008db.woff2) format('woff2')}@font-face{font-family:'Instrument Serif';font-style:italic;font-weight:400;font-display:swap;src:url(/assets/fonts/g/instrument-serif-italic-26082c.woff2) format('woff2')}@font-face{font-family:'Manrope';font-style:normal;font-weight:400 800;font-display:swap;src:url(/assets/fonts/g/manrope-normal-b222d8.woff2) format('woff2')}</style>
<style>
:root{--ink:#1A1412;--sun:#FFD400;--pink:#F72585;--blue:#1B63A9;--cream:#FFF8EE;--bg:#F4F8FC;--mut:#5E504A;--serif:"Instrument Serif",Georgia,serif;--sans:Manrope,Helvetica,Arial,sans-serif}
*{box-sizing:border-box}
html,body{margin:0}
body{min-height:100vh;min-height:100dvh;color:var(--ink);font:500 16px/1.45 var(--sans);background:linear-gradient(var(--grid) 50%,transparent 0) 0 0/36px 36px,linear-gradient(90deg,var(--grid) 50%,transparent 0) 0 0/36px 36px,var(--bg)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

/* the call: a light screen-share window, the day's real slides running past, Ana's face in the corner as on the live */
.stage{position:relative;padding:16px 14px 4px;background:radial-gradient(70% 60% at 50% 0,rgba(255,212,0,.16),rgba(255,212,0,0) 72%)}
.brand{display:inline-flex;align-items:center;gap:8px;color:var(--ink);font:800 13px/1 var(--sans);letter-spacing:.02em;text-transform:none}
.brand img{width:30px;height:30px;border-radius:50%;box-shadow:0 0 0 1.5px rgba(26,20,18,.15)}
.top{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:8px 10px;margin:0 auto 14px;font:800 11px/1 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--mut)}
.top .rp{display:inline-flex;align-items:center;gap:6px;background:var(--ink);color:var(--sun);border-radius:999px;padding:6px 11px 6px 9px}
.top .rp svg{width:9px;height:9px;fill:var(--sun)}
.win{position:relative;max-width:780px;margin:0 auto;background:#fff;border:1.5px solid rgba(26,20,18,.16);border-radius:16px;box-shadow:0 18px 40px -24px rgba(26,20,18,.45);overflow:hidden}
.wbar{display:flex;align-items:center;gap:6px;padding:9px 12px;border-bottom:1.5px solid rgba(26,20,18,.12);background:#FFFBF3;font:700 12px/1 var(--sans);color:var(--mut)}
.wbar>i{width:9px;height:9px;border-radius:50%;background:#F08F8F}.wbar>i+i{background:#F5CF5B}.wbar>i+i+i{background:#8BCB86}
.wbar .rec{display:inline-flex;align-items:center;gap:5px;margin-left:8px;padding:3px 7px 3px 5px;border-radius:5px;background:rgba(229,50,45,.1);color:#C42A25;font:800 9.5px/1 var(--sans);letter-spacing:.12em}
.wbar .rec u{width:6px;height:6px;border-radius:50%;background:#E5322D;animation:blink 1.2s ease-in-out infinite}
.wbar .wt{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
@keyframes blink{50%{opacity:.25}}
.strip{position:relative;padding:14px 0 14px;background:linear-gradient(#FFF8EE,#FFF3DF)}
.track{display:flex;gap:12px;width:max-content;animation:run 46s linear infinite}
.win:hover .track{animation-play-state:paused}
.track img{display:block;width:236px;height:133px;object-fit:cover;border-radius:8px;background:#F3ECE0;box-shadow:0 0 0 1px rgba(26,20,18,.12),0 10px 18px -12px rgba(40,25,15,.55)}
@keyframes run{to{transform:translateX(calc(-50% - 6px))}}
.pip{position:absolute;right:10px;bottom:10px;z-index:2;width:128px;aspect-ratio:16/10;border-radius:10px;overflow:hidden;background:#2A211E;box-shadow:0 0 0 2px #fff,0 10px 20px -10px rgba(26,20,18,.5)}
.pip img{width:100%;height:100%;object-fit:cover;object-position:50% 40%;display:block}
.pip .nm{position:absolute;left:5px;bottom:5px;display:inline-flex;align-items:center;gap:4px;padding:3px 6px 3px 5px;border-radius:5px;background:rgba(26,20,18,.66);color:#fff;font:700 9.5px/1 var(--sans)}
.pip .eq{display:inline-flex;align-items:flex-end;gap:1.5px;height:9px}
.pip .eq b{width:2px;background:#6EE07A;border-radius:1px;animation:eq .9s ease-in-out infinite}
.pip .eq b:nth-child(2){animation-delay:.2s}.pip .eq b:nth-child(3){animation-delay:.45s}
@keyframes eq{0%,100%{height:3px}50%{height:9px}}
.pip::after{content:"";position:absolute;inset:0;border-radius:10px;box-shadow:inset 0 0 0 1.5px rgba(110,224,122,.9);pointer-events:none}
@keyframes talk{0%,100%{opacity:.25}50%{opacity:1}}
@media (min-width:700px){.track img{width:300px;height:169px}.pip{width:190px;right:16px;bottom:14px}.stage{padding-top:24px}}
@media (prefers-reduced-motion:reduce){.track,.pip::after,.pip .eq b,.wbar .rec u{animation:none}.strip{overflow-x:auto}}
.cap{margin:0;padding:12px 18px 0;text-align:center;font:italic 400 16px/1.3 var(--serif);color:var(--mut)}

main{width:auto;max-width:480px;margin:14px 10px calc(24px + env(safe-area-inset-bottom));padding:24px 18px 22px;background:#fff;border-radius:22px;box-shadow:0 0 0 1px rgba(26,20,18,.06),0 20px 44px -30px rgba(26,20,18,.4)}
@media (min-width:520px){main{margin:16px auto 32px;padding:28px 22px 24px}}
main form{border-color:rgba(26,20,18,.12);box-shadow:none;background:#FFFCF6}
main .more a,main .more span{background:#FAF7F2}
.ey{margin:0;text-align:center;font:800 11px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--acc)}
/* each day takes its title slide's colour (Thea, Dec 10): Day 1 blue, Day 2 pink, Day 3 sunshine yellow with magenta */
body{--acc:var(--blue);--grid:rgba(27,99,169,.03)}
body.d1{--bg:#EEF4FB;--grid:rgba(27,99,169,.05);--acc:#1B63A9}
body.d2{--bg:#FFF6F9;--grid:rgba(224,33,138,.025);--acc:#D0167A}
body.d3{--bg:#FFF1B8;--grid:rgba(230,160,0,.09);--acc:#C2127A}
body.d3{background-image:radial-gradient(60% 40% at 50% 0,rgba(255,212,0,.55),transparent 70%),linear-gradient(var(--grid) 50%,transparent 0),linear-gradient(90deg,var(--grid) 50%,transparent 0);background-size:auto,36px 36px,36px 36px}
h1 em{color:var(--acc)}
h1{font:400 44px/1 var(--serif);margin:8px 0 8px;text-align:center;text-wrap:balance}
h1 em{font-style:italic;background:linear-gradient(transparent 70%,var(--sun) 70%);padding:0 2px}
.lead{margin:0 auto 14px;max-width:360px;text-align:center;font:500 16px/1.4 var(--sans);color:#3D332E;text-wrap:balance}
.clock[hidden]{display:none}
.clock{width:max-content;max-width:100%;margin:0 auto 16px;padding:8px 12px 7px;border-radius:12px;background:#FFF1F1;border:1.5px solid rgba(229,50,45,.4);text-align:center}
.clock .row{display:flex;align-items:center;justify-content:center;gap:8px}
.clock .cl{display:flex;align-items:center;gap:6px;margin:0;font:800 11px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#C42A25}
.clock .cl i{width:7px;height:7px;border-radius:50%;background:#E5322D;animation:ping 1.2s ease-out infinite}
.clock .cd[hidden]{display:none}
.clock .cd{display:flex;align-items:center;gap:3px}
.clock .u{display:inline-flex;align-items:baseline;gap:1px;padding:5px 6px 4px;border-radius:6px;background:var(--ink);color:#fff}
.clock .u b{font:800 16px/1 var(--sans);font-variant-numeric:tabular-nums}
.clock .u small{font:700 10px/1 var(--sans);color:rgba(255,255,255,.65)}
.clock .sep{font:800 14px/1 var(--sans);color:#C42A25}
.clock .cw{margin:6px 0 0;font:600 12px/1.3 var(--sans);color:#8A2420}
.clock .cw b{font-weight:800}
.clock.gone{background:#F6F3EF;border-color:rgba(26,20,18,.12)}.clock.gone .cl{color:var(--mut)}.clock.gone .cl i{background:#9A8E86;animation:none}.clock.gone .cw{color:var(--mut)}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(229,50,45,.55)}100%{box-shadow:0 0 0 7px rgba(229,50,45,0)}}
@media (prefers-reduced-motion:reduce){.clock .cl i{animation:none}}
@keyframes pulse{50%{opacity:.3}}
@media (prefers-reduced-motion:reduce){.clock i{animation:none}}
.inside[hidden]{display:none}
.inside{margin:0 0 16px;padding:0;list-style:none;display:grid;gap:7px}
.inside li{display:flex;gap:10px;align-items:flex-start;font:600 14.5px/1.35 var(--sans)}
.inside li::before{content:"";flex:none;width:18px;height:18px;margin-top:1px;border-radius:50%;background:var(--sun) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%231A1412' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/12px no-repeat}

/* the ticket: the form */
form{position:relative;background:#fff;border:1.5px solid rgba(26,20,18,.16);border-radius:18px;padding:16px 16px 14px;box-shadow:0 18px 36px -24px rgba(26,20,18,.45)}
.tk{margin:0 0 10px;text-align:center;font:800 11px/1 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--mut)}
.field{position:relative;margin:0 0 9px}
.field input{width:100%;height:52px;padding:0 16px;border:1.5px solid rgba(26,20,18,.22);border-radius:12px;background:#FFFDF8;font:600 16.5px/1 var(--sans);color:var(--ink);outline:none;transition:border-color .2s,box-shadow .2s}
.field input:focus{border-color:var(--ink);box-shadow:0 0 0 3px rgba(255,212,0,.55)}
.field .err{display:none;margin:5px 2px 0;font:700 12.5px/1.2 var(--sans);color:#C0122F;text-align:left}
.field.bad input{border-color:#C0122F}.field.bad .err{display:block}
.send{display:flex;align-items:center;gap:12px;width:100%;min-height:58px;margin-top:4px;padding:6px 16px 6px 6px;border:1.5px solid var(--ink);border-radius:14px;background:var(--sun);color:var(--ink);font:800 19px/1.1 var(--sans);cursor:pointer;box-shadow:2px 2px 0 var(--ink);transition:transform .12s,box-shadow .12s}
.send:active{transform:translate(2px,2px);box-shadow:1px 1px 0 var(--ink)}
.send .pl{position:relative;flex:none;display:grid;place-items:center;width:84px;height:47px;border-radius:8px;overflow:hidden;background:var(--ink);box-shadow:0 0 0 1.5px var(--ink)}
.send .pl img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.send .pl svg{position:relative;width:24px;height:24px;padding:4px;border-radius:50%;background:rgba(26,20,18,.78);fill:var(--sun)}
@media (max-width:420px){.send .pl{width:72px;height:41px}}
.send .bt{flex:1;text-align:left}
.send .bt small{display:block;margin-top:3px;font:700 12px/1.1 var(--sans);letter-spacing:.02em;opacity:.72}
.send .bt{min-width:0}.send .bt small{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media (max-width:420px){.send .bt small{font-size:11px;letter-spacing:0}.send{gap:10px;padding-right:12px}}
.send .ar{flex:none;width:24px;height:24px;transition:transform .2s}
.send:hover .ar{transform:translateX(4px)}
.send[disabled]{opacity:.85;cursor:wait}
.note{margin:10px 0 0;text-align:center;font:500 12.5px/1.4 var(--sans);color:var(--mut);text-wrap:balance}

/* the other days, small */
.more{margin:22px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.more a,.more span{display:block;height:100%;padding:9px 6px 8px;border-radius:12px;border:1.5px solid rgba(26,20,18,.18);background:rgba(255,255,255,.7);text-align:center;text-decoration:none;color:var(--ink);font:800 11px/1.1 var(--sans);letter-spacing:.08em}
.more b{display:block;margin-top:2px;font:400 22px/1 var(--serif);letter-spacing:0}
.more small{display:block;margin-top:3px;font:700 10.5px/1.15 var(--sans);letter-spacing:0;color:#7A6A60}
.more .on{background:var(--sun);border-color:transparent}
.more .on small{color:var(--ink)}
.more .off{opacity:.5}
.more a:hover{border-color:var(--ink)}
.more .lv{border-color:rgba(214,40,40,.55);background:#FFF4F3}
.more .lv small{color:#C62828}
.more .lv small::before{content:"";display:inline-block;width:6px;height:6px;margin:0 4px 1px 0;border-radius:50%;background:#E53935;animation:blink 1.4s ease-in-out infinite}
@keyframes blink{50%{opacity:.25}}
.clock .jl{color:#B71C1C;font-weight:800;text-decoration:underline;text-underline-offset:2px}

/* one screen, no scroll (Thea, Dec 10): everything tightened on phones; side by side on wide screens */
.stage{padding:10px 10px 0}
.top{margin-bottom:8px;gap:6px 8px}
.brand{font-size:12.5px}.brand img{width:26px;height:26px}
.top .rp{padding:5px 10px 5px 8px;font-size:10px}
.wbar{padding:6px 10px;font-size:11px}
.strip{padding:8px 0}
.track{gap:8px;animation-name:run8}
.track img{width:150px;height:84px;border-radius:6px}
@keyframes run8{to{transform:translateX(calc(-50% - 4px))}}
.pip{width:96px;right:8px;bottom:6px}
.cap{display:none}
main{margin:6px 10px calc(6px + env(safe-area-inset-bottom));padding:12px 14px 10px}
.ey{font-size:10px}
h1{font-size:30px;margin:3px 0 2px}
.lead{font-size:14px;margin-bottom:8px}
.clock{margin-bottom:8px;padding:6px 10px 5px}
.clock .cw{margin-top:4px;font-size:11.5px}
.inside{gap:4px;margin-bottom:10px}
.inside li{font-size:13px;gap:8px}
.inside li::before{width:15px;height:15px;background-size:10px}
form{padding:10px 10px 9px}
.tk{display:none}
.field{margin-bottom:7px}
.field input{height:44px;font-size:16px}
.send{min-height:50px;margin-top:2px}
.send .pl{width:64px;height:36px}
.note{margin-top:7px;font-size:11px}
.more{margin-top:8px;gap:6px}
.more a,.more span{padding:5px 4px 4px}
.more b{font-size:17px;margin-top:1px}
.more small{font-size:9.5px;margin-top:2px}
@media (max-height:700px){.inside{display:none}.lead{display:none}}
@media (min-width:520px){main{margin:10px auto 16px;padding:18px 20px 16px}}
@media (min-width:900px){
  body{display:grid;grid-template-columns:minmax(0,1fr) 420px;gap:32px;align-items:center;max-width:1200px;margin:0 auto;min-height:100vh;padding:24px 32px;box-sizing:border-box}
  .stage{padding:0;background:none}
  .top{justify-content:flex-start;margin-bottom:12px}
  .track img{width:320px;height:180px}
  .pip{width:210px;right:14px;bottom:12px}
  .cap{display:block;padding:10px 0 0;font-size:15px}
  main{margin:0;max-width:none}
  h1{font-size:38px}
}

/* the replay itself: the day's title slide with Ana's Zoom tile, a big play button and a scrubber */
.player{position:relative;display:block;aspect-ratio:16/9;background:#F3ECE0;overflow:hidden;cursor:pointer}
.player img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .6s var(--ease,ease)}
.player:hover img{transform:scale(1.02)}
.player::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(26,20,18,0) 55%,rgba(26,20,18,.35))}
.player .badge{position:absolute;z-index:2;right:10px;top:10px;display:inline-flex;align-items:center;gap:5px;padding:4px 8px 4px 6px;border-radius:6px;background:rgba(26,20,18,.82);color:#fff;font:800 10px/1 var(--sans);letter-spacing:.12em}
.player .badge u{width:6px;height:6px;border-radius:50%;background:#E5322D;animation:blink 1.2s ease-in-out infinite}
.player .big{position:absolute;z-index:2;left:50%;top:50%;display:grid;place-items:center;width:62px;height:62px;margin:-31px 0 0 -31px;border-radius:50%;background:var(--sun);box-shadow:0 0 0 6px rgba(255,212,0,.35),0 10px 24px -8px rgba(26,20,18,.6);animation:breathe 2.2s ease-in-out infinite}
.player .big svg{width:32px;height:32px;fill:var(--ink)}
.player .bar{position:absolute;z-index:2;left:10px;right:10px;bottom:9px;height:4px;border-radius:2px;background:rgba(255,255,255,.45)}
.player .bar i{position:absolute;left:0;top:0;bottom:0;width:22%;border-radius:2px;background:#E5322D}
.player .bar i::after{content:"";position:absolute;right:-5px;top:-3px;width:10px;height:10px;border-radius:50%;background:#fff;box-shadow:0 0 0 2px #E5322D}
@keyframes breathe{50%{box-shadow:0 0 0 12px rgba(255,212,0,0),0 10px 24px -8px rgba(26,20,18,.6)}}
@media (prefers-reduced-motion:reduce){.player .big,.player .badge u{animation:none}}
.win .strip{padding:6px 0;border-top:1px solid rgba(26,20,18,.08)}
.win .track img{width:84px;height:47px;border-radius:4px}
.win .track{gap:6px;animation:run6 40s linear infinite}
@keyframes run6{to{transform:translateX(calc(-50% - 3px))}}
.stage .win{max-width:340px}
.win .track img{width:72px;height:40px}
@media (max-height:800px){.inside{display:none}}
@media (max-height:680px){.more{display:none}.ey{display:none}.win .strip{display:none}}
h1{font-size:28px}
.lead{display:none}
@media (min-width:900px){.stage .win{max-width:none}.win .track img{width:132px;height:74px}.player .big{width:84px;height:84px;margin:-42px 0 0 -42px}.player .big svg{width:42px;height:42px}h1{font-size:38px}.lead{display:block}}

/* phones: the form is the star, the player a smaller preview above it (Thea, Dec 10) */
@media (max-width:899px){
  .stage .win{max-width:250px;border-radius:12px}
  .win .strip{display:none}
  .player .big{width:46px;height:46px;margin:-23px 0 0 -23px}.player .big svg{width:26px;height:26px}
  .player .badge{top:6px;right:6px;padding:3px 6px 3px 5px;font-size:8.5px}
  .player .bar{left:7px;right:7px;bottom:6px;height:3px}
  main{padding:14px 14px 12px}
  h1{font-size:30px}
  form{padding:12px 12px 11px}
  .field{margin-bottom:9px}
  .field input{height:54px;font-size:17px;padding:0 16px}
  .send{min-height:62px;font-size:20px}
  .send .pl{width:72px;height:41px}
  .send .bt small{font-size:12px}
  .send #b1{white-space:nowrap;font-size:19px}
  @media (max-width:380px){.send #b1{font-size:17.5px}}
  .note{font-size:11.5px}
  /* more breathing room (Thea, Dec 10) */
  .stage{padding-top:14px}
  .top{margin-bottom:14px}
  main{margin-top:14px;padding:20px 18px 16px}
  h1{margin:6px 0 12px}
  .clock{margin-bottom:16px}
  .inside{gap:7px;margin-bottom:14px}
  form{padding:16px 16px 14px}
  .field{margin-bottom:12px}
  .send{margin-top:4px}
  .note{margin-top:12px}
  .more{margin-top:14px;gap:8px}
}
/* short phones: keep the room but drop extras so it still fits */
@media (max-width:899px) and (max-height:700px){
  .stage{padding-top:10px}.top{margin-bottom:10px}
  main{margin-top:10px;padding:16px 16px 14px}
  h1{margin:4px 0 10px}.clock{margin-bottom:12px}
  form{padding:12px 12px 11px}.field{margin-bottom:10px}.note{margin-top:9px}
}
/* tapping the video: the empty blanks pulse red and a pill says what to do (Thea, Dec 10) */
.hint{position:absolute;z-index:3;left:50%;top:0;transform:translate(-50%,-55%) scale(.9);margin:0;padding:6px 12px;border-radius:999px;background:#E53935;color:#fff;font:800 12px/1 var(--sans);letter-spacing:.02em;white-space:nowrap;box-shadow:0 6px 16px -6px rgba(229,57,53,.8);opacity:0;pointer-events:none;transition:opacity .2s,transform .2s}
.hint::after{content:"";position:absolute;left:50%;bottom:-5px;margin-left:-5px;border:5px solid transparent;border-bottom:0;border-top-color:#E53935}
form.nudge .hint{opacity:1;transform:translate(-50%,-55%) scale(1)}
form.nudge{animation:shake .5s ease-in-out}
form.nudge .want input{border-color:#E53935;background:#FFF3F2;animation:ring .8s ease-in-out 5}
form.nudge .want input::placeholder{color:#B71C1C}
@keyframes ring{0%,100%{box-shadow:0 0 0 0 rgba(229,57,53,.0)}50%{box-shadow:0 0 0 7px rgba(229,57,53,.38)}}
@keyframes shake{15%,55%{transform:translateX(-7px)}35%,75%{transform:translateX(7px)}}
@media (prefers-reduced-motion:reduce){form.nudge{animation:none}}
@media (max-width:380px){.field input::placeholder{font-size:15px}}
</style>
</head>
<body class="d{{THUMB}}">
<header class="stage">
  <p class="top"><span class="brand"><img src="/img/fav/header-96.png" alt="" width="96" height="96">The Exit Plan</span><span class="rp"><svg viewBox="0 0 10 10" aria-hidden="true"><path d="M2 1l7 4-7 4z"/></svg><span id="rpL">Replay</span></span></p>
  <div class="win">
    <a class="player" href="#jFirst" id="player" aria-label="Watch the replay: sign up below"><img id="poster" src="/img/replay/card-day{{THUMB}}.webp?v=f4" alt="" width="960" height="540" fetchpriority="high"><span class="badge"><u></u>REPLAY</span><span class="big" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 5V1L7 6l5 5V7c3.31 0 6 2.69 6 6s-2.69 6-6 6-6-2.69-6-6H4c0 4.42 3.58 8 8 8s8-3.58 8-8-3.58-8-8-8z"/><path d="M10.4 10.3v5.4l4.2-2.7z"/></svg></span><span class="bar" aria-hidden="true"><i></i></span></a>
    <div class="strip"><div class="track" id="track">{{IMGS}}<span aria-hidden="true" style="display:contents">{{DUP}}</span></div></div>
  </div>
  <p class="cap" id="cap">A look inside the slides</p>
</header>

<main>
  <p class="ey" id="ey">Free 3-day workshop</p>
  <h1 id="h1">{{INITIAL_TITLE}}</h1>
  <p class="lead" id="lead"></p>
  <div class="clock" id="clock" hidden><div class="row"><p class="cl"><i aria-hidden="true"></i><span id="clockL">Ends in</span></p><div class="cd" id="cdBox" role="timer" aria-live="off"><span class="u"><b id="cH">00</b><small>h</small></span><span class="sep">:</span><span class="u"><b id="cM">00</b><small>m</small></span><span class="sep">:</span><span class="u"><b id="cS">00</b><small>s</small></span></div></div><p class="cw" id="clockT"></p></div>
  <ul class="inside" id="inside" hidden></ul>

  <form id="join" novalidate>
    <p class="hint" id="hint" aria-live="polite">Add your name and email to watch</p>
    <p class="tk" id="tk">Your free ticket</p>
    <div class="field"><label class="sr" for="jFirst">First name</label><input type="text" id="jFirst" name="first_name" placeholder="First name" autocomplete="given-name" autocapitalize="words" enterkeyhint="next" required><span class="err">Add your first name</span></div>
    <div class="field"><label class="sr" for="jEmail">Email</label><input type="email" id="jEmail" name="email_address" placeholder="Your main email (replays go here)" autocomplete="email" inputmode="email" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="go" required><span class="err">Check that email once more.</span></div>
    <input type="text" name="ep_check" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
    <input type="hidden" name="fields[ref]" value="substack">
    <input type="hidden" name="fields[utm_source]" value="substack">
    <input type="hidden" name="fields[utm_medium]" value="replays">
    <button class="send" type="submit"><span class="pl" aria-hidden="true"><img id="bthumb" src="/img/replay/thumb-day{{THUMB}}.webp?v=f4" alt="" width="320" height="180"><svg viewBox="0 0 24 24"><path d="M12 5V1L7 6l5 5V7c3.31 0 6 2.69 6 6s-2.69 6-6 6-6-2.69-6-6H4c0 4.42 3.58 8 8 8s8-3.58 8-8-3.58-8-8-8z"/><path d="M10.4 10.3v5.4l4.2-2.7z"/></svg></span><span class="bt"><span id="b1">Watch the replay</span><small id="b2">Instant access · watch now</small></span><svg class="ar" viewBox="0 0 24 24" fill="none" stroke="#1A1412" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg></button>
    <p class="note">Free. Straight to the replay. You’ll get emails from me, including the replays. Unsubscribe anytime.</p>
  </form>

  <ul class="more" id="more" aria-label="All three replays"></ul>
</main>

<script src="/assets/replay-settings.js?v=d3w1"></script>
<script src="/assets/busy.js"></script>
<script>
(function(){
  var PAGE = {{DAY}}, X = {{DATA}};
  /* each free replay is open from its unlock for freeHours (assets/replay-settings.js), the same window the replay pages use */
  var R = window.REPLAY || {}, D = R.days || {}, H = (R.freeHours || 48) * 36e5, now = Date.now();
  var ny = function (t) { var s = new Date(t).toLocaleString('en-US', {timeZone: 'America/New_York', weekday: 'short', hour: 'numeric', minute: '2-digit'}); return s.replace(',', '').replace(' AM', ' am').replace(' PM', ' pm') };
  var st = {}, end = {}, open = [];
  [1, 2, 3].forEach(function (n) { var u = Date.parse((D[n] || {}).unlock || '');
    end[n] = u + H; st[n] = !u || now < u ? 'soon' : now < end[n] ? 'open' : 'gone'; if (st[n] === 'open') open.push(n) });
  /* a day not replayed yet but still to come live (or live now): send them to /zoom/ to join (Thea, Dec 10) */
  var JOIN = '/zoom/', LM = (R.liveMinutes || 90) * 6e4, lt = {};
  [1, 2, 3].forEach(function (n) { var l = Date.parse((D[n] || {}).live || ''); lt[n] = st[n] !== 'soon' || !l ? '' : now < l ? 'next' : now < l + LM ? 'now' : '' });
  var hm = function (t) { return new Date(t).toLocaleString('en-US', {timeZone: 'America/New_York', hour: 'numeric', minute: '2-digit'}).replace(':00', '').replace(' AM', ' am').replace(' PM', ' pm') };
  var dk = function (t) { return new Date(t).toLocaleDateString('en-US', {timeZone: 'America/New_York'}) };
  var day = PAGE || open[open.length - 1] || 3, dest = st[day] === 'open' ? day : (open[open.length - 1] || day);
  var $ = function (id) { return document.getElementById(id) };

  /* /replays/ shows the day it picked: swap the strip to that day's slides */
  if (!PAGE && day !== 2) $('track').innerHTML = (function () { var a = X.slides[day].map(function (f) { return '<img src="/img/slides/' + f + '.webp" alt="" width="800" height="450">' }).join(''); return a + '<span aria-hidden="true" style="display:contents">' + a + '</span>' })();
  document.body.className = 'd' + day; var tc = document.querySelector('meta[name=theme-color]'); if (tc) tc.content = {1: '#EEF4FB', 2: '#FFF6F9', 3: '#FFF1B8'}[day];
  $('rpL').textContent = 'Day ' + day + ' replay';
  $('cap').textContent = 'A look inside the Day ' + day + ' slides';
  $('poster').src = '/img/replay/card-day' + day + '.webp?v=f4';
  var nt; function nudge(e) { if (e) e.preventDefault(); var f = $('join'), fs = [$('jFirst'), $('jEmail')], first = null;
    fs.forEach(function (i) { var w = !i.value.trim(); i.parentNode.classList.toggle('want', w); if (w && !first) first = i });
    if (!first) fs.forEach(function (i) { i.parentNode.classList.add('want') });
    f.classList.remove('nudge'); void f.offsetWidth; f.classList.add('nudge');
    f.scrollIntoView({behavior: 'smooth', block: 'center'}); (first || $('jFirst')).focus({preventScroll: true});
    clearTimeout(nt); nt = setTimeout(function () { f.classList.remove('nudge') }, 4200) }
  $('player').addEventListener('click', nudge); document.querySelector('.strip').addEventListener('click', nudge);
  [$('jFirst'), $('jEmail')].forEach(function (i) { i.addEventListener('input', function () { if (i.value.trim()) i.parentNode.classList.remove('want') }) });
  $('ey').textContent = 'Free 3-day workshop · Day ' + day + ' of 3';
  $('lead').textContent = X.title[day];
  var c = $('clock'), ct = $('clockT'), p2 = function (n) { return (n < 10 ? '0' : '') + n };
  function tick() { var left = end[day] - Date.now();
    if (st[day] === 'open' && left > 0) { var t = Math.floor(left / 1e3);
      $('cH').textContent = p2(Math.floor(t / 3600)); $('cM').textContent = p2(Math.floor(t / 60) % 60); $('cS').textContent = p2(t % 60);
      ct.innerHTML = 'Then you lose access. <b>' + ny(end[day]) + ' NY</b>'; c.hidden = false }
    else if (st[day] === 'open') { location.reload() }
    else if (lt[day]) { var L = Date.parse(D[day].live); $('cdBox').hidden = true; c.className = 'clock'; c.hidden = false;
      $('clockL').textContent = lt[day] === 'now' ? 'Live now' : 'Live ' + (dk(L) === dk(Date.now()) ? 'today' : ny(L).split(' ')[0]) + ', ' + hm(L) + ' NY';
      ct.innerHTML = '<a class="jl" href="' + JOIN + '">Join Day ' + day + ' live, free →</a> Replay after, free for ' + (R.freeHours || 48) + ' hours.' }
    else { $('cdBox').hidden = true; c.className = 'clock gone'; c.hidden = false;
      $('clockL').textContent = st[day] === 'soon' ? (D[day] && Date.parse(D[day].live) < Date.now() ? 'Replay soon' : 'Coming soon') : 'Ended';
      ct.textContent = st[day] === 'soon' ? 'Up after the live session, free for ' + (R.freeHours || 48) + ' hours.' : 'Free access to this replay has ended.' } }
  tick(); setInterval(tick, 1000);
  if (st[day] === 'open') { $('h1').innerHTML = 'Watch the Day ' + day + ' <em>replay</em>.'; $('b1').textContent = 'Watch Day ' + day + ' replay' }
  else if (st[day] === 'soon') { $('h1').innerHTML = lt[day] === 'now' ? 'Day ' + day + ' is <em>live now</em>.' : lt[day] && dk(Date.parse(D[day].live)) === dk(now) ? 'Day ' + day + ' is <em>live today</em>.' : D[day] && Date.parse(D[day].live) < now ? 'Day ' + day + ' replay is <em>on its way</em>.' : 'Day ' + day + ' is <em>almost here</em>.'; $('b1').textContent = dest !== day ? 'Watch Day ' + dest + ' replay' : 'Send me the replay'; if (dest === day) $('b2').textContent = 'I’ll email it to you' }
  else { $('h1').innerHTML = 'Day ' + day + ' has <em>ended</em>.'; $('b1').textContent = dest !== day ? 'Watch Day ' + dest + ' replay' : 'Send me the next one'; if (dest === day) $('b2').textContent = 'I’ll email it to you' }
  var ins = X.inside[day] || [];
  if (ins.length) { $('inside').innerHTML = ins.map(function (t) { return '<li></li>' }).join(''); [].forEach.call($('inside').children, function (li, i) { li.textContent = ins[i] }); $('inside').hidden = false }
  $('more').innerHTML = [1, 2, 3].map(function (n) {
    var lab = st[n] === 'open' ? 'Until ' + ny(end[n]) : lt[n] === 'now' ? 'Live now · join' : lt[n] ? 'Join live ' + hm(Date.parse(D[n].live)) : st[n] === 'soon' ? 'Replay soon' : 'Ended', cls = (n === day ? 'on' : st[n] === 'gone' ? 'off' : '') + (lt[n] ? ' lv' : '');
    var inner = 'DAY ' + n + '<b>Dec ' + (7 + n) + '</b><small>' + lab + '</small>';
    return '<li>' + (lt[n] ? '<a class="' + cls + '" href="' + JOIN + '">' + inner + '</a>' : n === day || st[n] === 'gone' ? '<span class="' + cls + '">' + inner + '</span>' : '<a href="/replays/day-' + n + '/">' + inner + '</a>') + '</li>' }).join('');
  var DEST = '/replay-' + dest + '-free/';
  $('bthumb').src = '/img/replay/thumb-day' + dest + '.webp?v=f4';

  var REG_URL = '/api/ana-register';
  var form = $('join'), fn = $('jFirst'), em = $('jEmail');
  try { var prev = JSON.parse(sessionStorage.getItem('ana_reg') || localStorage.getItem('ana_reg') || '{}'); if (prev.first_name && !fn.value) fn.value = prev.first_name; if (prev.email && !em.value) em.value = prev.email } catch (x) {}
  var btn = form.querySelector('.send'), emErr = em.parentNode.querySelector('.err'), emErr0 = emErr.textContent;
  [fn, em].forEach(function(i){ i.addEventListener('input', function(){ i.parentNode.classList.remove('bad'); if (i === em) emErr.textContent = emErr0 }) });
  var gone = false, cap; function go(){ if (gone) return; gone = true; clearTimeout(cap); location.href = DEST }
  function idle(){ clearTimeout(cap); if (window.AnaBusy) AnaBusy.off(btn); btn.disabled = false }
  form.addEventListener('submit', function(e){
    e.preventDefault();
    if (btn.disabled) return;
    var ok = true;
    if (!fn.value.trim()) { fn.parentNode.classList.add('bad'); ok = false }
    var mail = em.value.trim().toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail)) { em.parentNode.classList.add('bad'); ok = false }
    if (!ok) { form.querySelector('.bad input').focus(); return }
    em.value = mail;
    if (window.AnaBusy) AnaBusy.on(btn, 'Opening the replay', 'Almost there'); else btn.disabled = true;
    try { var j = JSON.stringify({first_name: fn.value.trim(), email: mail, ref: 'substack'}); sessionStorage.setItem('ana_reg', j); localStorage.setItem('ana_reg', j) } catch (x) {}
    var data = new URLSearchParams(new FormData(form)); data.set('referrer', location.href);
    data.set('tz', (Intl.DateTimeFormat().resolvedOptions().timeZone || ''));
    cap = setTimeout(go, 2500); /* never more than 2.5 s here: the sign-up finishes on its own (keepalive) */
    fetch(REG_URL, {method: 'POST', body: data, headers: {'Accept': 'application/json'}, keepalive: true})
      .then(function(r){
        if (r.status === 400) return r.json().then(function(j){
          if (!gone && j && (j.error === 'email' || j.error === 'email_domain')) {
            emErr.textContent = j.error === 'email' ? 'That doesn’t look like a full email yet.' : 'That email can’t receive mail. Check the part after the @.';
            em.parentNode.classList.add('bad'); idle(); em.focus(); return;
          }
          go();
        }, go);
        go(); /* signed up, or Kit had a problem: either way they still get the replay */
      }, go);
  });
})();
</script>
<script src="/assets/ep-count.js?v=EPV"></script>
</body>
</html>
'''

if __name__ == '__main__':
    for d in (0, 1, 2, 3):
        path = 'replays/index.html' if d == 0 else 'replays/day-%d/index.html' % d
        os.makedirs(os.path.dirname(path), exist_ok=True)
        epv = __import__('hashlib').sha256(open('assets/ep-count.js', 'rb').read()).hexdigest()[:10]
        open(path, 'w', encoding='utf-8').write(page(d).replace('?v=EPV', '?v=' + epv))
        print('wrote', path)
