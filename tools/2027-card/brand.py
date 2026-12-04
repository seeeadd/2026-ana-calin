#!/usr/bin/env python3
"""Brand pass of Ana's 2027 card: her words, questions, links and logic, in the Exit Plan look.
Reads 2027/index.html (Ana's file) and writes tools/2027-card/index.html (a preview, not linked anywhere)."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
t = (R / '2027/index.html').read_text()
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:60]); t = t.replace(a, b)
t = re.sub(r'<link rel="preconnect"[^\n]*\n<link href="https://fonts[^\n]*\n', '''<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#FFF8EE">
<link rel="icon" type="image/png" sizes="32x32" href="/img/fav/vip-favicon-32.png?v=dc986e96">
''', t)
CSS = '''<style>
@font-face{font-family:IS;src:url(/assets/fonts/g/instrument-serif-normal-c008db.woff2) format("woff2");font-display:swap}
@font-face{font-family:IS;font-style:italic;src:url(/assets/fonts/g/instrument-serif-italic-26082c.woff2) format("woff2");font-display:swap}
@font-face{font-family:MR;src:url(/assets/fonts/g/manrope-normal-b222d8.woff2) format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:HD;src:url(/assets/fonts/g/nothing-you-could-do-normal-ee8741.woff2) format("woff2");font-display:swap}
:root{--cream:#FFF8EE;--ink:#1A1412;--ink-soft:#5d4f47;--display:IS,Georgia,serif;--body:MR,system-ui,sans-serif;--hand:HD,"Segoe Print",cursive;--y:#FFD400;--ysoft:#FFF1B3;--blue:#1B63A9;--lblue:#E6EFF9;--pink:#F72585;--paper:#FFFDF7}
.bg{background:#FFE98A}.bg i{filter:blur(60px);animation-duration:9s!important;opacity:.95!important}
.bg i:nth-child(1){background:#FFD400}.bg i:nth-child(2){background:#FF8CC0}.bg i:nth-child(3){background:#FFB84D}.bg i:nth-child(4){width:480px;height:480px;background:#8FC4F5}
@keyframes drift{0%{transform:translate(0,0) scale(1)}33%{transform:translate(110px,90px) scale(1.25)}66%{transform:translate(-90px,130px) scale(.95)}100%{transform:translate(60px,-70px) scale(1.2)}}
.sp{position:absolute;width:var(--s);height:var(--s);background:#fff;clip-path:polygon(50% 0,57% 43%,100% 50%,57% 57%,50% 100%,43% 57%,0 50%,43% 43%);animation:tw var(--d) ease-in-out var(--w) infinite;pointer-events:none}
@keyframes tw{0%,100%{transform:scale(0) rotate(0);opacity:0}50%{transform:scale(1) rotate(45deg);opacity:1}}
.shotw{position:relative}.shotw .sp{z-index:1}
.bg::after{content:"";position:absolute;right:-90px;bottom:-90px;width:300px;height:300px;background:url(/partner/img/head.png?v=1) center/contain no-repeat;opacity:.9}
.brand{font:800 18px/1 MR;letter-spacing:-.02em;display:flex;align-items:center;gap:9px}
.brand::before{content:"";width:34px;height:34px;background:url(/partner/img/head.png?v=1) center/contain no-repeat}
.bars i{height:7px;background:#fff;border:1.5px solid var(--ink)}.bars i.on{background:var(--y)}
.card{min-height:480px;border-radius:22px;background:var(--paper);border:2px solid var(--ink);box-shadow:6px 6px 0 var(--ink);-webkit-backdrop-filter:none;backdrop-filter:none}
.deck{padding-bottom:22px;align-items:flex-start}
.nav{position:sticky;bottom:0;padding:12px 20px calc(14px + env(safe-area-inset-bottom));background:var(--paper);border-top:2px solid var(--ink);max-width:none;z-index:3}.nav.end{position:static;background:none;border:0}.nav button:disabled{opacity:1;color:#a99c93;border-color:#cfc4bb;background:#fff;box-shadow:none}
#next:disabled{display:none}
@media (max-width:1000px){.bg::after{display:none}}
.tag{background:var(--pink);color:#fff;border-radius:6px;padding:8px 11px;font-size:12px;line-height:1;letter-spacing:.12em;transform:rotate(-2deg)}
.hero{font-weight:400;line-height:.95;letter-spacing:-.01em}
.hero .g{background:none;color:var(--blue);-webkit-text-fill-color:currentColor;font-style:italic;padding-bottom:0}
.say{font-weight:400;font-size:32px;line-height:1.1;letter-spacing:-.01em}
.hand{font-weight:400;font-size:24px;line-height:1.3;color:var(--blue);background:linear-gradient(transparent 58%,var(--ysoft) 58%)}
.value{background:var(--lblue);border:2px solid var(--ink);border-radius:18px;box-shadow:none}
.value output{font-family:MR;font-weight:800;font-size:64px;letter-spacing:-.045em;background:none;color:var(--blue);-webkit-text-fill-color:currentColor}
.pm button{background:#fff;color:var(--ink);border:2px solid var(--ink);font:800 26px/1 MR}
.pm button:active,.nav button:active{transform:translate(2px,2px)}
.chips button{background:#fff;border:2px solid var(--ink);box-shadow:none;font-weight:800;padding:11px 17px}
.chips button[aria-pressed="true"]{background:var(--y);color:var(--ink);transform:none;box-shadow:3px 3px 0 var(--ink)}
.field input{background:#fff;border:2px solid var(--ink);border-radius:12px}
.field input:focus{outline:3px solid var(--y);outline-offset:1px}
.nav button,.btn{border:2px solid var(--ink);background:#fff;font:800 16px/1 MR}
.nav button.go,.btn.hot{background:var(--y);color:var(--ink);box-shadow:4px 4px 0 var(--ink)}
.btn{padding:13px 18px;font-size:15px}.row{gap:10px}
.shot{border-radius:14px;border:2px solid var(--ink);box-shadow:none}
.who{background:var(--lblue);border:1.5px solid var(--ink);border-radius:12px}
</style>
</head>'''
sub('</head>', '</head>')
t = t.replace('</head>', '</head>', 1)
# her styles sit in the body, so ours go last
sub('<script>\n/*ENGINE-START*/', CSS.replace('\n</head>', '') + '\n<script>\n/*ENGINE-START*/')
sub('<div class="brand">How We Grow</div>', '<div class="brand">The Exit Plan</div>')
t = t.replace('fitEl(el,46,22)', 'fitEl(el,64,30)').replace('fitEl($(id),46,22)', 'fitEl($(id),64,30)')
sub('fitEl(s,48,26)', 'fitEl(s,68,38)')
t = t.replace('"#fff3e3",ink:"#2b1b17",coral:"#ff6a55",sun:"#ffc73a",aqua:"#5fd3c6",pink:"#ff7fb0",peach:"#ffb48c"',
              '"#FFF8EE",ink:"#1A1412",coral:"#1B63A9",sun:"#FFD400",aqua:"#E6EFF9",pink:"#F72585",peach:"#FFF1B3"')
sub('''display:'"Unbounded","Arial Black",sans-serif',body:'"Plus Jakarta Sans",system-ui,sans-serif',hand:'"Caveat","Segoe Print",cursive\'''',
    '''display:'IS,Georgia,serif',body:'MR,system-ui,sans-serif',hand:'HD,"Segoe Print",cursive\'''')
PAINT = r'''var head=new Image();head.onload=function(){draw()};head.src="/partner/img/head.png?v=1";
function box(ctx,x,y,w,h,r,fill,sh){ctx.fillStyle=C.ink;rr(ctx,x+sh,y+sh,w,h,r);ctx.fill();ctx.fillStyle=fill;rr(ctx,x,y,w,h,r);ctx.fill();ctx.lineWidth=4;ctx.strokeStyle=C.ink;ctx.stroke();}
// a sticker number: white, ink outline, hard blue shadow
function big(ctx,s,x,y,sh){ctx.lineJoin="round";ctx.lineWidth=22;ctx.strokeStyle=C.ink;ctx.fillStyle=C.ink;
  ctx.save();ctx.translate(sh,sh);ctx.strokeText(s,x,y);ctx.restore();
  ctx.strokeText(s,x,y);var gr=ctx.createLinearGradient(0,y-190,0,y);gr.addColorStop(0,"#FFFFFF");gr.addColorStop(.55,"#FFFFFF");gr.addColorStop(1,"#FFE45C");ctx.fillStyle=gr;ctx.fillText(s,x,y);}
function paint(){
  var cv=document.createElement("canvas");cv.width=1080;cv.height=1350;var ctx=cv.getContext("2d");
  ctx.fillStyle=C.sun;ctx.fillRect(0,0,1080,1350);
  glow(ctx,1080,160,760,"#FF6FB0",1);glow(ctx,0,1350,760,"#FF86BD",1);glow(ctx,1080,1060,640,"#7DBBF5",1);glow(ctx,0,640,460,"#FFB84D",.7);glow(ctx,540,520,560,"#FFFBE6",.95);
  ctx.fillStyle="#fff";[[455,120,24],[950,330,30],[1010,700,22],[70,735,20],[430,250,22],[590,215,14],[880,345,13],[150,500,13],[985,800,14],[60,1130,14]].forEach(function(k){sparkle(ctx,k[0],k[1],k[2])});
  // her sunflower, cut by the corner
  ctx.fillStyle="#FFF8EE";ctx.beginPath();ctx.arc(80,65,262,0,7);ctx.fill();ctx.lineWidth=4;ctx.strokeStyle=C.ink;ctx.stroke();
  if(head.naturalWidth){var hs=430;ctx.drawImage(head,-135,-150,hs,hs*head.naturalHeight/head.naturalWidth);}
  // whose year it is
  var name=g.name.trim(),top=(name?name+(/s$/i.test(name)?"’":"’s"):"My")+" 2027, wrapped early";
  fit(ctx,top,"800",F.body,32,560);var hw=ctx.measureText(top).width;
  box(ctx,1004-hw-64,70,hw+64,74,37,"#FFFDF7",6);
  ctx.fillStyle=C.ink;ctx.textAlign="right";ctx.fillText(top,1004-32,118);
  // the word
  ctx.font="800 42px "+F.body;var ww=ctx.measureText(g.word).width;ctx.font="400 36px "+F.hand;var lw=ctx.measureText("my word:").width,pw=ww+lw+80;
  ctx.save();ctx.translate(1010-pw/2,232);ctx.rotate(.05);ctx.fillStyle=C.pink;rr(ctx,-pw/2,-42,pw,84,12);ctx.fill();
  ctx.textAlign="left";ctx.fillStyle="#fff";ctx.fillText("my word:",-pw/2+30,10);ctx.font="800 42px "+F.body;ctx.fillText(g.word,-pw/2+30+lw+20,15);ctx.restore();
  // the money
  ctx.textAlign="center";ctx.fillStyle=C.ink;ctx.font="700 44px "+F.body;ctx.fillText("In 2027, what I know paid me",540,350);
  var first=INCOME_STEPS[g.incomeIdx]===0,lab=incomeLabel(g.incomeIdx);
  if(first){fit(ctx,lab,"800",F.body,150,930);big(ctx,lab,540,590,9);}
  else{fit(ctx,lab,"800",F.body,268,950);big(ctx,lab,540,604,10);ctx.font="800 56px "+F.body;ctx.fillStyle=C.ink;ctx.fillText("a month",575,716);}
  // the reason
  var why="it paid for "+lower(g.purpose);fit(ctx,why,"400",F.hand,58,900);var tw=ctx.measureText(why).width;
  ctx.fillStyle="#FFFDF7";ctx.save();ctx.translate(540,802);ctx.rotate(-.015);rr(ctx,-tw/2-30,-40,tw+60,84,12);ctx.fill();
  ctx.fillStyle=C.coral;ctx.fillText(why,0,20);ctx.restore();
  // three tiles
  var w=292,h=200,gap=26,x0=(1080-(w*3+gap*2))/2,y=888,fills=["#FFFDF7","#E6EFF9","#FFE1EF"];
  [[String(g.hours),g.hours===1?"hour a day":"hours a day"],[String(g.weeksOff),g.weeksOff===1?"week fully off":"weeks fully off"],[g.place,"where I worked"]].forEach(function(it,i){
    var x=x0+i*(w+gap),m=x+w/2;box(ctx,x,y,w,h,24,fills[i],8);ctx.fillStyle=C.ink;ctx.textAlign="center";
    if(i<2){ctx.fillStyle=i?C.pink:C.coral;ctx.font="800 112px "+F.body;ctx.fillText(it[0],m,y+122);ctx.fillStyle=C.ink;}
    else{var ls=splitTwo(it[0]);if(ls.length===1){fit(ctx,ls[0],"800",F.body,58,w-40);ctx.fillText(ls[0],m,y+106);}
      else{var s=Math.min(fit(ctx,ls[0],"800",F.body,46,w-40),fit(ctx,ls[1],"800",F.body,46,w-40));ctx.font="800 "+s+"px "+F.body;ctx.fillText(ls[0],m,y+68);ctx.fillText(ls[1],m,y+68+s*1.1);}}
    ctx.font="800 27px "+F.body;ctx.fillText(it[1],m,y+168);
  });
  // the line at the foot
  var lines=footerLines(g,Date.now()),two=lines.length===2;
  ctx.fillStyle=C.ink;rr(ctx,56,two?1140:1176,968,two?154:96,28);ctx.fill();ctx.textAlign="center";
  if(two){ctx.fillStyle="#fff";fit(ctx,lines[0],"800",F.body,42,890);ctx.fillText(lines[0],540,1206);ctx.fillStyle=C.sun;fit(ctx,lines[1],"700",F.body,30,890);ctx.fillText(lines[1],540,1258);}
  else{ctx.fillStyle="#fff";ctx.font="800 34px "+F.body;ctx.fillText(lines[0],540,1236);}
  return cv;
}
function draw(){'''
a, b = t.index('function paint(){'), t.index('function draw(){')
t = t[:a] + PAINT + t[b + len('function draw(){'):]
t = re.sub(r"document\.fonts\.load\('800 100px \"Unbounded\"'\),.*?\]\)", "document.fonts.load('100px IS'),document.fonts.load('italic 100px IS'),document.fonts.load('60px HD'),document.fonts.load('800 30px MR')])", t)
sub('function draw(){\n  paint().toBlob(function(b){\n    if(!b)return;', 'var drawN=0;\nfunction draw(){\n  var n=++drawN;paint().toBlob(function(b){\n    if(!b||n!==drawN)return;')
sub('$("prev").disabled=current===0;', 'document.querySelector(".nav").classList.toggle("end",current===last);$("prev").disabled=current===0;')
sub('var c=cards[i];deck.scrollTo', 'var c=cards[i];window.scrollTo({top:0,behavior:"smooth"});deck.scrollTo')
sub('/* ---------- deck ---------- */', '''function sparks(box,n,a,b){for(var i=0;i<n;i++){var e=document.createElement("b");e.className="sp";e.style.cssText="left:"+(Math.random()*94+2)+"%;top:"+(Math.random()*94+2)+"%;--s:"+(a+Math.random()*(b-a))+"px;--d:"+(2+Math.random()*2.6)+"s;--w:-"+(Math.random()*4)+"s";box.appendChild(e);}}
if(!reduce){sparks(document.querySelector(".bg"),34,12,30);
  var im=$("img-card"),sw=document.createElement("div");sw.className="shotw";im.parentNode.insertBefore(sw,im);sw.appendChild(im);
  [[8,30,20],[91,28,24],[94,52,16],[6,55,15],[40,17,16],[54,14,12]].forEach(function(k,i){var e=document.createElement("b");e.className="sp";e.style.cssText="left:calc("+k[0]+"% - "+k[2]/2+"px);top:"+k[1]+"%;--s:"+k[2]+"px;--d:"+(1.8+i*.3)+"s;--w:-"+i*.5+"s";sw.appendChild(e);});}
/* ---------- deck ---------- */''')
(R / 'tools/2027-card/index.html').write_text(t)
