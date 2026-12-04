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
.bg{background:#FFF1B8}.bg i{filter:blur(60px);animation-duration:9s!important;opacity:.9!important}
.bg i:nth-child(1){background:#FFDD45}.bg i:nth-child(2){background:#FFA3CB}.bg i:nth-child(3){background:#FFC978}.bg i:nth-child(4){width:480px;height:480px;background:#A9D3F8}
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
function pop(ctx,s,x,y){ctx.lineJoin="round";ctx.lineWidth=9;ctx.strokeStyle="#FFFDF7";ctx.strokeText(s,x,y);ctx.fillStyle=C.ink;ctx.fillText(s,x,y);}
// the place they picked, drawn behind its name (296 x 200, the label sits on the cream strip at the foot)
function scene(ctx,p,x,y,w,h){
  ctx.save();rr(ctx,x+2,y+2,w-4,h-4,22);ctx.clip();ctx.translate(x,y);ctx.lineJoin=ctx.lineCap="round";var L="rgba(60,48,42,.45)";
  function P(f,pts,close){ctx.beginPath();pts.forEach(function(q,i){i?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1])});if(close!==false)ctx.closePath();if(f){ctx.fillStyle=f;ctx.fill()}ctx.lineWidth=1.6;ctx.strokeStyle=L;ctx.stroke();}
  function O(f,a,b,r,r2){ctx.beginPath();ctx.ellipse(a,b,r,r2||r,0,0,7);if(f){ctx.fillStyle=f;ctx.fill()}ctx.lineWidth=1.6;ctx.strokeStyle=L;ctx.stroke();}
  function R(f,a,b,c,d){P(f,[[a,b],[a+c,b],[a+c,b+d],[a,b+d]])}
  function V(f,q){ctx.beginPath();ctx.moveTo(q[0],q[1]);for(var i=2;i<q.length;i+=4)ctx.quadraticCurveTo(q[i],q[i+1],q[i+2],q[i+3]);ctx.lineTo(w,h);ctx.lineTo(0,h);ctx.closePath();ctx.fillStyle=f;ctx.fill();ctx.lineWidth=1.6;ctx.strokeStyle=L;ctx.stroke();}
  function sky(a){ctx.fillStyle=a;ctx.fillRect(0,0,w,h)}
  if(p==="By the sea"){sky("#CFE8FB");O("#FFD400",70,112,32);V("#5FB0E8",[0,116,40,100,74,116,110,132,146,116,182,100,219,116,256,132,w,116]);V("#2F86CC",[0,140,36,126,73,140,110,154,146,140,182,126,219,140,256,154,w,140]);
    P("#fff",[[226,62],[226,112],[258,112]]);P(C.pink,[[222,72],[222,112],[196,112]]);P("#FFFDF7",[[190,116],[264,116],[250,134],[204,134]]);}
  else if(p==="Home"){sky("#DDF0FF");V("#8FD08A",[0,130,w/2,104,w,130]);P("#FFFDF7",[[108,100],[188,100],[188,158],[108,158]]);P(C.pink,[[96,104],[148,64+10],[200,104]]);R(C.coral,138,124,22,36);R("#FFD400",114,112,18,18);R("#FFD400",166,112,18,18);
    R("#8A5A3C",42,118,8,34);O("#4FAF5C",46,106,24);R("#8A5A3C",246,122,8,30);O("#4FAF5C",250,110,22);}
  else if(p==="Anywhere"){sky("#E2E6FF");O("#6FB8F0",w/2,146,66);ctx.save();ctx.beginPath();ctx.arc(w/2,146,64,0,7);ctx.clip();[[112,110,30,20],[176,128,32,24],[128,150,22,14]].forEach(function(k){O("#8FD08A",k[0],k[1],k[2],k[3])});ctx.restore();
    ctx.setLineDash([7,9]);ctx.beginPath();ctx.ellipse(w/2,138,118,44,-.12,3.3,6);ctx.stroke();ctx.setLineDash([]);plane(250,108,-.25,1);}
  else if(p==="A new country"){sky("#FFE3C2");O("#FFD400",46,98,20);V("#F6A8C8",[0,128,50,86,100,122,140,96,180,118,240,78,w,120]);V("#8FD08A",[0,140,w/2,116,w,140]);
    // an old town: a tower, domes and roofs, a plane over them
    R("#FFFDF7",34,118,34,42);P("#E9573F",[[28,118],[51,98],[74,118]]);R("#FFD9A0",74,126,40,34);P("#1B63A9",[[70,126],[94,108],[118,126]]);
    R("#FFFDF7",128,122,44,38);ctx.beginPath();ctx.arc(150,122,20,Math.PI,0);ctx.closePath();ctx.fillStyle="#2F86CC";ctx.fill();ctx.stroke();
    R("#FFC9DD",186,114,26,46);P("#E9573F",[[182,114],[199,100],[216,114]]);O("#FFFDF7",199,127,7);R("#FFE9A8",220,122,44,38);P("#E9573F",[[214,122],[242,104],[270,122]]);
    [[46,130],[86,136],[146,134],[232,134]].forEach(function(k){R("#1A1412",k[0],k[1],8,11)});plane(258,74,-.35,.8);}
  else{sky("#FFF0D0");R("#CFE8FB",34,78,56,50);P(null,[[62,78],[62,128]],false);P(null,[[34,103],[90,103]],false);R("#C98A55",0,134,w,66);
    P("#3A3F4B",[[112,94],[184,94],[184,134],[112,134]]);ctx.fillStyle="#BFE0FA";ctx.fillRect(118,100,60,28);P("#D9DCE3",[[100,134],[196,134],[204,144],[92,144]]);
    P("#FF6FB0",[[222,108],[254,108],[250,142],[226,142]]);ctx.beginPath();ctx.arc(256,122,10,-1.4,1.5);ctx.stroke();ctx.beginPath();ctx.moveTo(232,100);ctx.quadraticCurveTo(226,92,234,86);ctx.moveTo(244,100);ctx.quadraticCurveTo(238,92,246,86);ctx.stroke();}
  function plane(a,b,r,k){ctx.save();ctx.translate(a,b);ctx.rotate(r);ctx.scale(k,k);P("#FFFDF7",[[-30,-2],[-36,-16],[-28,-16],[-18,-5],[4,-5],[-8,-24],[2,-24],[18,-5],[28,-4],[33,0],[28,4],[18,5],[0,22],[-9,22],[2,5],[-24,5]]);ctx.restore();}
  ctx.fillStyle="rgba(255,253,247,.34)";ctx.fillRect(0,0,w,h);ctx.fillStyle="#FFFDF7";ctx.fillRect(0,156,w,50);
  ctx.restore();ctx.lineWidth=4;ctx.strokeStyle=C.ink;rr(ctx,x,y,w,h,24);ctx.stroke();
}
// a sticker number: white, ink outline, hard blue shadow
function big(ctx,s,x,y,sh){ctx.lineJoin="round";ctx.lineWidth=22;ctx.strokeStyle=C.ink;ctx.fillStyle=C.ink;
  ctx.save();ctx.translate(sh,sh);ctx.strokeText(s,x,y);ctx.restore();
  ctx.strokeText(s,x,y);var gr=ctx.createLinearGradient(0,y-190,0,y);gr.addColorStop(0,"#FFFFFF");gr.addColorStop(.55,"#FFFFFF");gr.addColorStop(1,"#FFE45C");ctx.fillStyle=gr;ctx.fillText(s,x,y);}
function paint(){
  var cv=document.createElement("canvas");cv.width=1080;cv.height=1350;var ctx=cv.getContext("2d");
  ctx.fillStyle="#FFDF52";ctx.fillRect(0,0,1080,1350);
  glow(ctx,1080,160,760,"#FF8BBF",1);glow(ctx,0,1350,760,"#FF9AC8",1);glow(ctx,1080,1060,640,"#94CAF7",1);glow(ctx,0,640,460,"#FFC060",.85);glow(ctx,540,520,560,"#FFFDF2",1);
  ctx.fillStyle="#FFFFFF";[[455,120,24],[950,330,30],[1010,700,22],[70,735,20],[430,250,22],[880,345,13],[150,500,13],[985,800,14],[60,1130,14]].forEach(function(k){sparkle(ctx,k[0],k[1],k[2])});
  // her sunflower, cut by the corner
  ctx.fillStyle="#FFF8EE";ctx.beginPath();ctx.arc(80,65,262,0,7);ctx.fill();ctx.lineWidth=4;ctx.strokeStyle=C.ink;ctx.stroke();
  if(head.naturalWidth){var hs=430;ctx.drawImage(head,-135,-150,hs,hs*head.naturalHeight/head.naturalWidth);}
  // whose year it is
  var name=g.name.trim(),top=(name?name+(/s$/i.test(name)?"’":"’s"):"My")+" 2027, wrapped early";
  fit(ctx,top,"800",F.body,32,560);var hw=ctx.measureText(top).width;
  box(ctx,1004-hw-64,70,hw+64,74,37,"#FFFDF7",6);
  ctx.fillStyle=C.ink;ctx.textAlign="right";ctx.fillText(top,1004-32,118);
  // the word
  ctx.font="800 42px "+F.body;var ww=ctx.measureText(g.word).width;ctx.font="italic 400 52px "+F.display;var lw=ctx.measureText("my word:").width,pw=ww+lw+80;
  ctx.save();ctx.translate(1010-pw/2,232);ctx.rotate(.05);ctx.fillStyle=C.pink;rr(ctx,-pw/2,-42,pw,84,12);ctx.fill();
  ctx.textAlign="left";ctx.fillStyle="#fff";ctx.fillText("my word:",-pw/2+30,14);ctx.font="800 42px "+F.body;ctx.fillText(g.word,-pw/2+30+lw+16,15);ctx.restore();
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
    var x=x0+i*(w+gap),m=x+w/2;box(ctx,x,y,w,h,24,fills[i],8);if(i===2)scene(ctx,it[0],x,y,w,h);ctx.fillStyle=C.ink;ctx.textAlign="center";
    if(i<2){ctx.fillStyle=i?C.pink:C.coral;ctx.font="800 112px "+F.body;ctx.fillText(it[0],m,y+122);ctx.fillStyle=C.ink;}
    else{var ls=splitTwo(it[0]);if(ls.length===1){fit(ctx,ls[0],"800",F.body,46,w-40);pop(ctx,ls[0],m,y+58);}
      else{var s=Math.min(fit(ctx,ls[0],"800",F.body,38,w-40),fit(ctx,ls[1],"800",F.body,38,w-40));ctx.font="800 "+s+"px "+F.body;pop(ctx,ls[0],m,y+46);pop(ctx,ls[1],m,y+46+s*1.05);}}
    ctx.font="800 27px "+F.body;ctx.fillText(it[1],m,i===2?y+185:y+168);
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
