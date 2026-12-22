import re
p='/home/claude/art4/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)
# ---- CSS
rep('</style>',r'''button.skbtn{position:absolute;top:2px;right:0;width:44px;height:44px;min-height:0;padding:0;border-radius:50%;background:var(--btn);border:1.5px solid var(--edge);font-size:20px;line-height:1;display:flex;align-items:center;justify-content:center;z-index:2}
.skgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin:6px 0 12px}
.skt{min-height:86px;border-radius:14px;border:1.5px solid var(--edge);color:#fff;text-align:left;padding:8px 10px;display:flex;flex-direction:column;justify-content:flex-end;gap:2px;font:600 14px/1.2 var(--fb);text-shadow:0 1px 3px rgba(0,0,0,.75);cursor:pointer}
.skt.on{outline:3px solid var(--gold2);outline-offset:2px}.skt.lk{filter:grayscale(.55) brightness(.55);cursor:default}.skt small{font-size:11px;font-weight:400;opacity:.95}
.skt.gl,body.sk-gold button.go,body.sk-gold .logo,body.sk-gold .ghost,body.sk-gold .paper,body.sk-gold .qp{background-size:300% 100%!important;animation:shine 3.2s linear infinite}
.skt.gl{background:linear-gradient(100deg,#8e9196 8%,#ffffff 20%,#c9ccd0 30%,#d4a017 45%,#fff3b0 52%,#b8860b 60%,#ffffff 74%,#a7abb0 88%)!important;color:#1b1406!important;text-shadow:0 1px 0 rgba(255,255,255,.6)!important}
@keyframes shine{from{background-position:150% 0}to{background-position:-150% 0}}
@keyframes sweep{0%{transform:translateX(-60%) rotate(8deg)}100%{transform:translateX(60%) rotate(8deg)}}
@keyframes twinkle{0%,100%{opacity:0;transform:scale(.2) rotate(0)}50%{opacity:1;transform:scale(1) rotate(90deg)}}
@keyframes glow{0%,100%{box-shadow:0 0 14px rgba(255,215,0,.45),inset 0 1px 0 #fff}50%{box-shadow:0 0 28px rgba(255,236,150,.85),inset 0 1px 0 #fff}}
body.sk-gold{background:repeating-linear-gradient(90deg,rgba(255,255,255,.045) 0 1px,transparent 1px 3px),radial-gradient(130% 60% at 50% -5%,#8a7a48,#2a2823 52%,#121110) fixed;--gold:#f5d36b;--gold2:#fff2b8;--btn:#2b2d31;--edge:rgba(230,232,236,.85);--line:rgba(255,230,150,.35);--ink:#fbf8ef;--mute:#d9d5c8}
body.sk-gold::before{content:"";position:fixed;inset:-40% -60%;background:linear-gradient(105deg,transparent 42%,rgba(255,255,255,.10) 47%,rgba(255,240,190,.28) 50%,rgba(255,255,255,.10) 53%,transparent 58%);animation:sweep 4.5s ease-in-out infinite alternate;pointer-events:none;z-index:0}
body.sk-gold .bar{background:linear-gradient(90deg,#a7abb0,#fff,#d4a017,#fff3b0,#c9ccd0)!important;box-shadow:0 0 10px rgba(255,220,120,.6)}body.sk-gold .bar b{background:#fff!important}
body.sk-gold #dock{background:linear-gradient(to top,#121110 62%,rgba(18,17,16,0))}
body.sk-gold .logo{background-image:linear-gradient(100deg,#9ea2a7 8%,#ffffff 20%,#d9dce0 30%,#d4a017 44%,#fff3b0 52%,#b8860b 60%,#ffffff 74%,#b3b7bc 88%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 10px rgba(255,225,130,.55)) drop-shadow(0 2px 0 rgba(0,0,0,.5))}
body.sk-gold .logo i{color:transparent}
body.sk-gold button.go{background-image:linear-gradient(100deg,#9a6c06 5%,#ffe58a 20%,#fffbe6 30%,#d4a017 45%,#fff3b0 58%,#b8860b 72%,#fffbe6 85%,#9a6c06 95%);color:#1b1406;border:2px solid #fff6d0;text-shadow:0 1px 0 rgba(255,255,255,.7);animation:shine 3.2s linear infinite,glow 2.2s ease-in-out infinite}
body.sk-gold .ghost{background-image:linear-gradient(100deg,#2b2d31 5%,#6d727a 22%,#c9ccd0 32%,#3a3d42 45%,#8a8f96 60%,#e6e8ea 70%,#3a3d42 82%,#2b2d31 95%);border:1.5px solid #e9d38a;text-shadow:0 1px 2px rgba(0,0,0,.85)}
body.sk-gold .paper,body.sk-gold .qp{background-image:linear-gradient(110deg,#f4f5f6 4%,#c7ccd1 16%,#ffffff 28%,#e9d79f 40%,#fff8dc 50%,#d0b25a 58%,#ffffff 70%,#bfc4c9 84%,#f4f5f6 96%);box-shadow:0 0 0 2px #e6c875,0 0 22px rgba(255,220,120,.35)}
body.sk-gold .card{background:linear-gradient(#1c1b18,#1c1b18) padding-box,linear-gradient(100deg,#c0c4c9,#ffffff,#d4a017,#fff3b0,#c0c4c9) border-box;border:2px solid transparent;box-shadow:0 0 16px rgba(255,215,120,.18)}
#skin .tw{position:absolute;animation:twinkle ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.skt.gl,body.sk-gold button.go,body.sk-gold .logo,body.sk-gold .ghost,body.sk-gold .paper,body.sk-gold .qp,#skin .tw{animation:none}body.sk-gold::before{display:none}}
.bdgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:6px 0 12px}
.bdt{display:flex;flex-direction:column;align-items:center;gap:4px;padding:8px 4px;border-radius:14px;border:1.5px solid var(--edge);background:var(--card);color:var(--ink);font:600 12px/1.2 var(--fb);text-align:center;min-height:0}
.bdt.on{outline:3px solid var(--gold2);outline-offset:2px}.bdt.lk{opacity:.5}.bdt.lk svg{filter:grayscale(1) brightness(.6)}.bdt small{font-size:10px;font-weight:400;opacity:.9}
.card.ach{display:flex;gap:10px;align-items:center;padding:10px 12px;margin-bottom:8px}.card.ach:not(.ok){opacity:.75}
a.lnk{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 14px;border-radius:14px;background:var(--btn);border:1.5px solid var(--edge);color:var(--ink);text-decoration:none;font-size:15px}
textarea.wq{min-height:84px;padding:10px 14px;font-size:17px;line-height:1.35}
#skin{position:fixed;inset:0;pointer-events:none;z-index:0;overflow:hidden}
#app{position:relative;z-index:1}
#skin .f{position:absolute;top:-40px;will-change:transform;animation:skfall linear infinite}
#skin .fly{position:absolute;will-change:transform;animation:skfly linear infinite}
@keyframes skfall{to{transform:translate3d(var(--dx,30px),112vh,0) rotate(var(--rot,200deg))}}
@keyframes skfly{0%{transform:translate3d(-60px,0,0)}50%{transform:translate3d(55vw,-30px,0)}100%{transform:translate3d(115vw,10px,0)}}
#skin .dec{position:absolute}
.skl{display:inline-block;font-size:13px;letter-spacing:.04em;padding:3px 10px;border-radius:999px;border:1px solid var(--edge);color:var(--gold2);margin-top:6px;background:rgba(0,0,0,.18)}
body.sk-xmas #dock{background:linear-gradient(to top,#0a1a10 62%,rgba(10,26,16,0))}body.sk-hall #dock{background:linear-gradient(to top,#110614 62%,rgba(17,6,20,0))}body.sk-east #dock{background:linear-gradient(to top,#18283b 62%,rgba(24,40,59,0))}
body.sk-racing{background:radial-gradient(120% 55% at 50% -4%,#1f5038,#08180f 62%) fixed;--gold:#d8b25a;--gold2:#efd48a;--btn:#123524;--edge:rgba(239,212,138,.5);--line:rgba(239,212,138,.2)}body.sk-racing #dock{background:linear-gradient(to top,#08180f 62%,rgba(8,24,15,0))}
body.sk-navy{background:radial-gradient(120% 55% at 50% -4%,#203c6b,#070f1f 62%) fixed;--gold:#d9b864;--gold2:#f1dc9c;--btn:#13284a;--edge:rgba(241,220,156,.5);--line:rgba(241,220,156,.2)}body.sk-navy #dock{background:linear-gradient(to top,#070f1f 62%,rgba(7,15,31,0))}
body.sk-tartan{background:repeating-linear-gradient(90deg,rgba(176,32,44,.16) 0 6px,transparent 6px 54px,rgba(255,255,255,.05) 54px 56px,transparent 56px 108px),repeating-linear-gradient(0deg,rgba(176,32,44,.16) 0 6px,transparent 6px 54px,rgba(255,255,255,.05) 54px 56px,transparent 56px 108px),linear-gradient(160deg,#173a2a,#0d1a33 70%) fixed;--gold:#e0b552;--gold2:#f4d98c;--btn:#1b2f4a;--edge:rgba(244,217,140,.55);--line:rgba(244,217,140,.22)}body.sk-tartan #dock{background:linear-gradient(to top,#0d1a33 62%,rgba(13,26,51,0))}
body.sk-plum{background:radial-gradient(120% 55% at 50% -4%,#5a2450,#17081a 62%) fixed;--gold:#e7b9a0;--gold2:#f6d7c4;--btn:#3a1636;--edge:rgba(246,215,196,.5);--line:rgba(246,215,196,.2)}body.sk-plum #dock{background:linear-gradient(to top,#17081a 62%,rgba(23,8,26,0))}
body.sk-ink{background:radial-gradient(120% 55% at 50% -4%,#34383f,#0d0f12 62%) fixed;--gold:#d48a52;--gold2:#eeb07e;--btn:#23262c;--edge:rgba(238,176,126,.5);--line:rgba(238,176,126,.2)}body.sk-ink #dock{background:linear-gradient(to top,#0d0f12 62%,rgba(13,15,18,0))}
body.sk-xmas{background:radial-gradient(120% 55% at 50% -4%,#1d4a2b,#0a1a10 62%) fixed;--gold:#e3b54e;--gold2:#f6dc8e;--btn:#541118;--edge:rgba(246,220,142,.5);--line:rgba(246,220,142,.22)}
body.sk-hall{background:radial-gradient(120% 55% at 50% -4%,#43195c,#110614 62%) fixed;--gold:#ff9a2e;--gold2:#ffbe6a;--btn:#2b0f36;--edge:rgba(255,154,46,.55);--line:rgba(255,154,46,.22);--ink:#f5e9da}
body.sk-east{background:radial-gradient(120% 55% at 50% -4%,#3f6488,#18283b 62%) fixed;--gold:#f4b8d2;--gold2:#ffe39a;--btn:#2a3f5c;--edge:rgba(255,227,154,.55);--line:rgba(255,227,154,.22)}
@media (prefers-reduced-motion:reduce){#skin .f,#skin .fly{animation:none;display:none}}
</style>''')
# ---- skin container
rep('<div class="hero">${ROUND(132)}','<div class="hero" style="position:relative"><button class="skbtn" data-act="skinsheet" aria-label="Customise"><svg width="20" height="20" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><circle cx="4" cy="10" r="2"/><circle cx="10" cy="10" r="2"/><circle cx="16" cy="10" r="2"/></svg></button>${ROUND(132)}')
rep('<div id="app">','<div id="skin" aria-hidden="true"></div><div id="app">')
# ---- mk / bestD / totals for writer
rep('function mk(c){return S.players.map((n,i)=>{const e=c.entries[i];','function MK0(c){return S.players.map((n,i)=>{const e=c.entries[i];if(e.writer)return{idx:i,name:n,a:"✍️ Wrote the question",p:null,diff:null,pen:false,noFig:false,vp:false,note:"",dq:false,writer:true};')
rep('function bestD(rows){const d=rows.filter(x=>x.diff!==null&&!x.pen)','function mk(c){const rows=MK0(c),w=rows.find(r=>r.writer);if(w){const d=rows.filter(r=>!r.writer&&r.diff!==null).map(r=>r.diff).sort((a,b)=>a-b);w.diff=d.length?Math.round((d.length%2?d[(d.length-1)/2]:(d[d.length/2-1]+d[d.length/2])/2)*10)/10:null;w.note="Wrote the question, so takes the middle score."}return rows}\nfunction bestD(rows){const d=rows.filter(x=>x.diff!==null&&!x.pen&&!x.writer)')
rep('if(!r.rows[i].pen&&d===bestD(r.rows))w++','if(!r.rows[i].pen&&!r.rows[i].writer&&d===bestD(r.rows))w++')
# ---- no challenge / no missing-figures for own rounds
rep('${!c.rv&&!c.chal&&S.players.length>2','${!c.w&&!c.rv&&!c.chal&&S.players.length>2')
rep('${!c.rv&&c.entries.some(e=>e.a.trim()&&!e.dq&&(e.p===""','${!c.w&&!c.rv&&c.entries.some(e=>e.a.trim()&&!e.dq&&(e.p===""')
# ---- answers view: writer row
rep('${o.map((pi,k)=>{const e=c.entries[pi];return`<div class="pl ${e.a.trim()?"done":""}">','${o.map((pi,k)=>{const e=c.entries[pi];if(e.writer)return`<div class="pl done"><span class="n">${k+1}</span><div style="flex:1"><div class="mute" style="font-size:13px">${esc(S.players[pi])}</div><div style="padding:10px 0">✍️ Wrote this one. Takes the middle score.</div></div></div>`;return`<div class="pl ${e.a.trim()?"done":""}">')
# ---- scoring
rep('async function scoreAll(c){let keep=null;','async function scoreAll(c){if(c.w&&c.w.stage==="locked"){ownTable(c);pickBest(c);return true}let keep=null;')
# ---- lock: review instead of learned
rep('saveLearn(c);const AJ=adjFor(c,rows);','markSeen(c.did);if(c.w)saveReview(c);else saveLearn(c);const AJ=adjFor(c,rows);')
# ---- isPlay
rep('function isPlay(c){if(!c||c.did)return false;','function isPlay(c){if(c&&(c.w||String(c.did||"").startsWith("rv-")))return true;if(!c||c.did)return false;')
# ---- unreviewed questions no longer go live
rep('function playQs(){','function playQs(){return[];')
# ---- pick view
old_det=s[s.find('<details id="own"'):s.find('</details>',s.find('<details id="own"'))+10]
rep(old_det,'${wyoHtml(c)}')
rep('function viewPick(c){const o=order(),who=S.players[o[0]],cand=UI.cand;','function viewPick(c){const o=order(),who=S.players[o[0]],cand=UI.cand;if(c.w&&c.w.stage!=="idea"&&c.w.stage!=="locked")return[`${head()}${stepBar("pick")}<div class="lab">Round ${S.rounds.length+1}${S.limit?" of "+S.limit:""}</div><h2 style="margin:0 0 4px">${esc(who)} writes one</h2>${wyoHtml(c)}`,""];')
# ---- inputs
rep('else if(k==="own"){UI.own=t.value}','else if(bankInput(k,i,t)){}else if(k==="wpaste"){UI.wpaste=t.value}else if(k==="fnote"){UI.fnote=t.value;const b=document.querySelector("[data-act=fsend]");if(b)b.disabled=!((UI.fr||[]).length||t.value.trim())}else if(k==="skc"){UI.skc=t.value}else if(k==="own"){UI.own=t.value}else if(k[0]==="w"&&S.cur&&S.cur.w){const w=S.cur.w;if(k==="wq")w.q=t.value;else if(k==="wpool")w.pool=t.value;else if(k==="wsrc")w.src=t.value;else if(k==="wurl")w.url=t.value;else if(k==="wyear")w.year=t.value;else if(k==="wn"){w.rows[+i].n=t.value;w.rows[+i].c=false}else if(k==="wp"){w.rows[+i].p=t.value;w.rows[+i].c=false}save();if(k==="wn"||k==="wp"){const el=$("wsum");if(el)el.innerHTML=wsumTxt(w)}}')
# ---- render switch + menu
rep('s==="league"?viewLeague():viewHome();','s==="league"?viewLeague():s==="review"?viewReview():viewHome();')
rep('<button class="ghost" data-act="vetscr">📋 Review the question bank</button>','<button class="ghost" data-act="skinsheet">🎨 Customise</button><button class="ghost" data-act="idscr">🔑 User ID</button><button class="ghost" data-act="qrtog">${QR?"⚡ Quick reveal: on":"🥁 Quick reveal: off"}</button>')
rep('if(s==="menu"){','if(s==="skin")return skinSheet();\nif(s==="flag")return flagSheet();\nif(s==="pk")return pkSheet();\nif(s==="pres")return presSheet();\nif(s==="about")return aboutSheet();\nif(s==="menu"){')
# ---- skin label in headers
# ---- db subscriptions
rep('VDB=db;','VDB=db;flagListen(db);db.collection("review").onSnapshot(s=>{s.docs.forEach(d=>{const v=d.data();if(v&&v.q)RVW[d.id]=v});try{localStorage.setItem(K+"-review",JSON.stringify(RVW))}catch(e){}addApproved();if(S.screen==="review")render()},()=>{});db.collection("approved").onSnapshot(s=>{s.docs.forEach(d=>{const v=d.data();if(v)APR[d.id]=v});try{localStorage.setItem(K+"-apr",JSON.stringify(APR))}catch(e){}addApproved();if(S.screen==="review"||S.screen==="round")render()},()=>{});')
rep('fetch("bank.json").then(r=>r.json()).then(d=>{DATA=d;DQ=d.questions;DQ.forEach(q=>DIX[q.id]=q);','fetch("bank.json").then(r=>r.json()).then(d=>{DATA=d;DQ=d.questions;DQ.forEach(q=>DIX[q.id]=q);addApproved();')

# ---- UK-themed filter
rep('if(DATA&&(isD||!cat||cat[0]==="#"))DQ.forEach(q=>{if(vetBin(q.id))return;if(cat==="@all"||!cat||cat==="@"+q.cat||cat==="#"+q.deck)','if(DATA&&(isD||!cat||cat[0]==="#"))DQ.forEach(q=>{if(vetBin(q.id))return;if(cat==="@all"||!cat||cat==="@"+q.cat||cat==="#"+q.deck||(cat==="@uk"&&isUK(q)))')
rep('<optgroup label="Articulate decks">','<option value="@uk" ${UI.cat==="@uk"?"selected":""}>🇬🇧 Anything UK (${DQ.filter(q=>isUK(q)&&!vetBin(q.id)).length})</option><optgroup label="Articulate decks">')


# ---- V4b: new picker, context, colour skins
a=s.find('function pick(cat,mode){'); e=s.find('function djOk(){'); s=s[:a]+s[e:]
rep('${esc(c.q)}</div></div>`}','${esc(c.q)}</div>${ctxOf(c).length?`<button class="ghost sm" data-act="ctx" style="margin-top:10px">ⓘ What’s this?</button>`:""}</div>`}')
rep('if(s==="menu"){','if(s==="ctx"){const c=(S.cur&&S.cur.q&&S.cur.step!=="pick")?S.cur:UI.cand;return`<div class="sheet" data-act="closesheet"><div class="p"><div class="lab">Context</div><div style="font-size:15px;margin:0 0 10px">${esc((c&&c.q)||"")}</div>${ctxOf(c).map(x=>`<p style="margin:0 0 10px;font-size:15px;line-height:1.4">${esc(x)}</p>`).join("")}<button class="ghost" data-act="closesheet" style="text-align:center">Got it</button></div></div>`}\nif(s==="menu"){')
JS2=open('/home/claude/data/v4b.js').read()
rep('/* ---------- actions ---------- */',JS2+'\n/* ---------- actions ---------- */')


# ---- V4c: badges + achievements
rep('const ROUND=s=>`','const ROUND0=s=>`')
rep('s==="league"?viewLeague():s==="review"?viewReview():','s==="league"?viewLeague():s==="review"?viewReview():s==="ach"?viewAch():')
JS3=open('/home/claude/data/v4c.js').read()+'\n'+open('/home/claude/data/v4d.js').read()+'\n'+open('/home/claude/data/v4e.js').read()+'\n'+open('/home/claude/data/v4f.js').read()+'\n'+open('/home/claude/data/v4g.js').read()+'\n'+open('/home/claude/data/v4h.js').read()+'\n'+open('/home/claude/data/v4i.js').read()
rep('/* ---------- actions ---------- */',JS3+'\n/* ---------- actions ---------- */')

# ---- new code block
JS=open('/home/claude/data/v4.js').read()
rep('/* ---------- actions ---------- */',JS+'\n/* ---------- actions ---------- */')
rep('\nrender();\n</script>','\nconst _newG=A.new;A.new=function(...a){const r=_newG.apply(this,a);if(SKIN.pref==="rotate"){SKR++;try{localStorage.setItem(K+"-skr",SKR)}catch(e){}applySkin()}return r};\nconst _lockA=A.lock;A.lock=function(...a){const n=S.rounds.length,r=_lockA.apply(this,a);Promise.resolve(r).then(()=>{if(S.rounds.length>n)statTick()});return r};\napplySkin();render();\n</script>')
# ---- V4d hooks
rep('${esc(isPlay(c)?"":(c.cat||""))}','${esc(isPlay(c)?"":(c.cat||""))}${(()=>{const s=(DIX[c.did]||{}).sub;return s&&s!==c.cat&&!isPlay(c)?" · "+esc(s):""})()}')
rep('<optgroup label="Articulate decks">${["Object","Action","World","Nature","Person","Random"].map(k=>`<option value="#${k}" ${UI.cat==="#"+k?"selected":""}>${k} (${DQ.filter(q=>q.deck===k&&!vetBin(q.id)).length})</option>`).join("")}</optgroup>','${packOpts()}')
rep('if(m.it){e.p=String(m.it.p);','if(m.it){e.p=String(Math.round(m.it.p));',2)
rep('<button class="ghost" data-act="home">🏠 Home</button>','<button class="ghost" data-act="about">📖 Sources</button><button class="ghost" data-act="home">🏠 Home</button>')
rep('if(c.entries.some(e=>e.a.trim()&&e.p===""&&!e.dq)){ok=await calcRound(c)','if(c.entries.some(e=>e.a.trim()&&e.p===""&&!e.dq&&!e.rp&&!e.kept)){ok=await calcRound(c)')
rep('e.a.trim()&&!e.dq&&(e.p===""||isNaN(+e.p))','e.a.trim()&&!e.dq&&!e.rp&&!e.kept&&(e.p===""||isNaN(+e.p))',2)
rep('${!c.w&&!c.rv&&c.entries.some(','${!c.rv?repickHtml(c):""}${!c.w&&!c.rv&&c.entries.some(')
rep('`:`<span class="orig">📚 Our bank</span> `}','`:isFeud(c)?`<span class="orig">📋 Survey</span> `:`<span class="orig">📚 Our bank</span> `}')
rep('deck:q.deck||"",broad:!!q.broad,','deck:q.deck||"",broad:!!q.broad,feud:q.method==="protoqa",')
rep('s==="home"?viewHome()','s==="home"?viewHome2()')
rep('function statTick(){','function statTick(){const _b=lifeSnap();try{statTick0()}finally{lifeAdd(_b)}}\nfunction statTick0(){')
rep('<button class="ghost" data-act="bankv">📚 Question bank (${dd.length} binned)</button>','<button class="ghost" data-act="league">🏆 League table</button>')
rep('dock(D("undo","Undo last","ghost"),D("again","Play again"))','dock(D("undo","Undo last","ghost"),D("again","🔁 Rematch"))')
rep('<button class="ghost" data-act="league" style="width:100%;margin-bottom:6px">🏆 League table</button>','<button class="ghost" data-act="league" style="width:100%;margin-bottom:6px">🏆 League table</button><button class="ghost" data-act="new" style="width:100%;margin-bottom:6px">👥 New game with different players</button><p class="mute" style="font-size:13px;text-align:center;margin:0 0 6px">🔁 Rematch keeps the same players and number of rounds.</p>')
rep('function viewRev(c){','function viewRev(c){qrCheck(c);')
rep('s==="ach"?viewAch():','s==="ach"?viewAch():s==="bank"?viewBank():')
rep('if(k==="limit"){S.limit=+t.value;save()}','if(k==="pkfile"){if(t.files&&t.files[0])pkLoad(t.files[0]);t.value=""}else if(k==="limit"){S.limit=+t.value;save()}')
rep('if(DATA&&(isD||!cat||cat[0]==="#"))DQ.forEach(q=>{if(vetBin(q.id))return;if(cat==="@all"||!cat||cat==="@"+q.cat||cat==="#"+q.deck||(cat==="@uk"&&isUK(q)))','if(DATA&&(isD||!cat||cat[0]==="#"||cat[0]==="!"))DQ.forEach(q=>{if(vetBin(q.id)||HIDE.has(q.id))return;if(cat==="@all"||!cat||cat==="@"+q.cat||cat==="#"+q.deck||(cat==="@uk"&&isUK(q))||(cat&&cat[0]==="!"&&packMatch(cat,q)))')
rep('DQ.forEach(q=>DIX[q.id]=q);addApproved();','DQ.forEach(q=>DIX[q.id]=q);addApproved();bankHooks();')
rep('<button class="ghost" data-act="vetscr" style="width:100%;margin-top:6px">📋 Review the question bank</button>','<button class="ghost" data-act="bankscr" style="width:100%;margin-top:6px">📚 Question bank</button>')
rep('learnScore(c);let ok=true;','learnScore(c);if(keep)leftScore(c);let ok=true;')
rep('${c.chal?`<div class="card mute">⚔️','${done&&!c.w?flagBtn(c):""}${c.chal?`<div class="card mute">⚔️')
rep('${h.length?`<h2>Closest ever</h2>','${awardsHtml()}${h.length?`<h2>Closest ever</h2>')
rep('const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,"#2a0b10");gr.addColorStop(1,"#120407");g.fillStyle=gr;g.fillRect(0,0,W,H);','const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,"#2a0b10");gr.addColorStop(1,"#120407");g.fillStyle=gr;g.fillRect(0,0,W,H);try{const bi=badgeImg();if(bi&&bi.width)g.drawImage(bi,40,34,150,150*bi.height/bi.width)}catch(e){}')
rep('if(st.best)line("BEST CALL"','const PRI=["Best call","Biggest miss","Wooden spoon","Round king","Comeback","Big Juicy","Steady Eddie","Rollercoaster"],AW=awards().sort((a,b)=>PRI.indexOf(a.t)-PRI.indexOf(b.t));if(AW.length){AW.forEach(a=>{if(y>H-70)return;g.fillStyle="#c9b79c";g.font="600 26px "+fb;g.fillText(a.e+"  "+a.t.toUpperCase(),120,y);g.fillStyle="#ffffff";g.font="600 34px "+fb;g.fillText(fit(a.n+"  ·  "+a.w,W-240),120,y+40);y+=92})}else{if(st.best)line("BEST CALL"')
rep('g.fillText("🍺 Big Juicys: "+bl.map(([n,k])=>n+(k>1?" ×"+k:"")).join(", "),120,Math.min(y,H-70))}','g.fillText("🍺 Big Juicys: "+bl.map(([n,k])=>n+(k>1?" ×"+k:"")).join(", "),120,Math.min(y,H-70))}}')

rep('<div class="acts">${(e.sug||[]).map((s,j)=>`<button class="ghost sm" data-act="sug" data-i="${x.idx}"','<div class="acts">${x.a&&!x.dq?`<a class="ghost sm wsl" href="${esc(webQ(c,x.a))}" target="_blank" rel="noopener">🔎 Check</a>`:""}${(e.sug||[]).map((s,j)=>`<button class="ghost sm" data-act="sug" data-i="${x.idx}"')
s=s.replace('</style>','.wsl{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;border-radius:999px}</style>',1)

rep('<button class="ghost" data-act="qrtog">${QR?"⚡ Quick reveal: on":"🥁 Quick reveal: off"}</button><button class="ghost" data-act="league">🏆 League table</button><button class="ghost" data-act="about">📖 Sources</button><button class="ghost" data-act="home">🏠 Home</button>','<button class="ghost" data-act="gamesheet">⚙️ Gameplay</button><button class="ghost" data-act="about">📖 Sources</button>')
rep('if(s==="bank"){const dd=','if(s==="game")return gameSheet();\nif(s==="bank"){const dd=')

rep('function viewLeague(){','function viewLeague(){return viewHandicap()}\nfunction viewLeagueOld(){')

rep('maxlength="20" autocomplete="off" enterkeyhint="${i<n-1?"next":"done"}"></div>`).join("")}\n<h2>Length</h2>','maxlength="20" autocomplete="off" enterkeyhint="${i<n-1?"next":"done"}"></div>`).join("")}${regularsRow()}\n<h2>Length</h2>')
rep('<details style="margin-top:16px"><summary>Play on separate phones</summary><div class="in"><p class="mute">Everyone opens this link signed in to Claude, with Contributor access or higher.</p>${UI.err?`<div class="err">${esc(UI.err)}</div>`:""}<button class="ghost" data-act="host">Host an online game</button><button class="ghost" data-act="joinscr">Join with a code</button></div></details>','${window.claude?`<details style="margin-top:16px"><summary>Play on separate phones</summary><div class="in"><p class="mute">Everyone opens this link signed in to Claude, with Contributor access or higher.</p>${UI.err?`<div class="err">${esc(UI.err)}</div>`:""}<button class="ghost" data-act="host">Host an online game</button><button class="ghost" data-act="joinscr">Join with a code</button></div></details>`:""}')

rep('<button class="go" data-act="wnext" ${bad?"disabled":""} style="flex:1">Next: find the figures</button></div></div>`}','<button class="go" data-act="wnext" ${bad?"disabled":""} style="flex:1">Next: find the figures</button></div><button class="go" data-act="wquick" ${bad?"disabled":""} style="width:100%;margin-top:8px">⚡ Everyone guesses, then check</button><div class="mute" style="font-size:13px;margin-top:4px;text-align:center">No table needed. One person checks each guess after.</div></div>`}')
rep('<input class="sm" style="width:96px;min-height:44px;font-size:16px" inputmode="decimal" data-f="fig:${i}"','<a class="ghost sm wsl" href="${esc(webQ(c,e.a))}" target="_blank" rel="noopener" style="min-width:0;padding:0 12px;margin-right:6px" aria-label="Look up">🔎</a><input class="sm" style="width:96px;min-height:44px;font-size:16px" inputmode="decimal" data-f="fig:${i}"')
rep('if(!ok&&!UI.err&&c.entries.some(e=>e.a&&e.p===""))UI.err=','if(!ok&&!UI.err&&!c.open&&c.entries.some(e=>e.a&&e.p===""))UI.err=')
rep('<b>Type the missing figures</b><div class="mute" style="font-size:14px;margin:2px 0 8px">Agree each one as a group, then reveal.','<b>${c.open?"Check the guesses":"Type the missing figures"}</b><div class="mute" style="font-size:14px;margin:2px 0 8px">${c.open?"The scorer taps 🔎 to look each one up and types the %, then reveal.":"Agree each one as a group, then reveal."}')

rep(''':"✏️ Rewrite it"}</button>''',''':"✏️ Rewrite it"}</button><button class="go sm" data-act="wask" style="width:100%;margin-top:6px">⚡ Ask it as it is: everyone guesses, then check</button>''')

rep('<button class="ghost" data-act="skinsheet">🎨 Customise</button><button class="ghost" data-act="idscr">','${S.screen!=="home"?`<button class="ghost" data-act="home">🏠 Home</button>`:""}<button class="ghost" data-act="skinsheet">🎨 Customise</button><button class="ghost" data-act="idscr">')

rep('<select data-f="cat" aria-label="Category">${catOpts()}</select><div style="height:12px"></div>','<select data-f="cat" aria-label="Category">${catOpts()}</select>${themePick()}<div style="height:12px"></div>')

rep('<h2 style="margin-top:6px">Players</h2>','<div class="row" style="justify-content:space-between;align-items:center;margin-top:6px"><h2 style="margin:0">${S.teams?"Teams":"Players"}</h2><button class="ghost sm" data-act="teamtog" style="flex:0 0 auto;width:auto">👥 Teams: ${S.teams?"on":"off"}</button></div>')
rep('placeholder="Player ${i+1}" maxlength="20"','placeholder="${S.teams?"Team":"Player"} ${i+1}" maxlength="20"')
rep('enterkeyhint="${i<n-1?"next":"done"}"></div>`).join("")}${regularsRow()}','enterkeyhint="${i<n-1?"next":"done"}"></div>${S.teams?`<input data-f="mem:${i}" value="${esc((S.mem||[])[i]||"")}" placeholder="Who’s in it? e.g. Cam, Lily" maxlength="100" autocomplete="off" style="display:block;margin:-2px 0 12px 44px;width:calc(100% - 44px);box-sizing:border-box">`:""}`).join("")}${regularsRow()}')

rep('let r=null;try{r=await claude.use("room")}catch(e){}','let r=await getRoom();',2)
rep('const ONERR=" Everyone needs to open the shared link signed in to Claude, with Contributor access or higher.";','const ONERR=window.claude?" Everyone needs to open the shared link signed in to Claude, with Contributor access or higher.":" Check your internet connection and try again.";')
rep('c.endsAt=Date.now()+SECS*1000;RM.emit("round",{id:c.id,q:c.q,cat:c.cat,pool:c.pool,endsAt:c.endsAt})','c.endsAt=0;RM.emit("round",{id:c.id,q:c.q,cat:c.cat,pool:c.pool,endsAt:0,order:order().map(i=>S.players[i]),ans:order().map(i=>({name:S.players[i],a:""}))})')
rep('if(!c||d.id!==c.id||c.step!=="ans"||Date.now()>c.endsAt+2000)return;','if(!c||d.id!==c.id||c.step!=="ans")return;')
rep('const i=S.players.indexOf(d.name);if(i<0)return;c.entries[i].a=String(d.a||"").slice(0,80);','const i=S.players.indexOf(d.name);if(i<0)return;const na=String(d.a||"").slice(0,80);if(na&&c.entries.some((e,j)=>j!==i&&e.a&&nz(e.a)===nz(na))){roomState();return}c.entries[i].a=na;')
rep('c.entries.filter(e=>e.a.trim()).length;save()});\nRM.onPeers','c.entries.filter(e=>e.a.trim()).length;save();roomState()});\nRM.onPeers')
rep('A.psend=()=>{const p=PS;if(!p||Date.now()>p.endsAt)return;','A.psend=()=>{const p=PS;if(!p||(p.endsAt&&Date.now()>p.endsAt))return;if(p.order){const v=String(p.a||"").trim();if(!v){p.err="Type your answer first.";render();return}if((p.ans||[]).some(x=>x.name!==ME&&x.a&&nz(x.a)===nz(v))){p.err="Someone’s already said that. Pick another.";render();return}}')
rep('RM.on("result",m=>{PS={phase:"r",res:m.data};S.screen="player";render()});','RM.on("result",m=>{PS={phase:"r",res:m.data};S.screen="player";render()});RM.on("state",m=>{const d=m.data||{};if(PS&&PS.phase==="q"&&d.id===PS.id){PS.ans=d.ans||[];const mine=PS.ans.find(x=>x.name===ME);if(PS.sent&&mine&&!mine.a)PS.sent=false;render()}});')
rep('function viewPlayer(){const p=PS||{phase:"wait"};','function viewPlayer(){const p=PS||{phase:"wait"};if(p.phase==="q"&&p.order)return viewPlayerTurn(p);')
rep('${window.claude?`<details style="margin-top:16px"><summary>Play on separate phones</summary>','${window.claude||accCfg()?`<details style="margin-top:16px"><summary>Play on separate phones</summary>')

rep('<button class="ghost" data-act="league" style="width:100%;margin-bottom:6px">🏆 League table</button>','<button class="ghost" data-act="league" style="width:100%;margin-bottom:6px">🧠 Mental handicaps</button>')
rep('${awardsHtml()}${h.length?`<h2>Closest ever</h2>','${awardsHtml()}${fbCard()}${h.length?`<h2>Closest ever</h2>')

rep('<button class="ghost" data-act="skinsheet">🎨 Customise</button><button class="ghost" data-act="idscr">','<button class="ghost" data-act="statscr">📊 Your stats</button><button class="ghost" data-act="league">🧠 Mental handicaps</button><button class="ghost" data-act="bankscr">📚 Question bank</button><button class="ghost" data-act="idscr">',1)
rep('s==="ach"?viewAch','s==="stats"?viewStats():s==="ach"?viewAch',1)
rep('SKIN.pref=localStorage.getItem(K+"-skin")||"off"','SKIN.pref=localStorage.getItem(K+"-skin")||"off";if(SKIN.pref==="auto"||SKIN.pref==="rotate"){SKIN.pref="off";localStorage.setItem(K+"-skin","off")}SKIN.seasOff=localStorage.getItem(K+"-seasoff")||""',1)
rep('const P="M46 18H154C158 58 141 92 143 124C147 176 151 232 141 270Q139 282 127 282H73Q61 282 59 270C49 232 53 176 57 124C59 92 42 58 46 18Z";','const P="M33.4 26.0Q19.0 90.7 40.6 146.7Q58.6 189.8 53.2 241.5Q49.6 276.0 76.6 276.0H123.4Q150.4 276.0 146.8 241.5Q141.4 189.8 159.4 146.7Q181.0 90.7 166.6 26.0Z";',1)
rep('<path class="sh" d="M70 80C66 140 68 200 76 256"','<path class="sh" d="M58 70Q48 120 68 160Q80 190 74 236"',1)
rep('<rect x="30" y="0" width="140" height="300"','<rect x="10" y="0" width="180" height="300"',1)
rep('<rect class="liq" x="30" y="56" width="140"','<rect class="liq" x="10" y="64" width="180"',1)
rep('<rect class="hd" x="30" y="10" width="140"','<rect class="hd" x="10" y="18" width="180"',1)
rep('<rect class="hd" x="30" y="52" width="140"','<rect class="hd" x="10" y="60" width="180"',1)
rep('<div class="mute">${esc(x.a||"No answer")}${x.p===null?" (no figure)"','<div class="mute">${fE(c,(e&&e.tid)||x.a)}${esc(x.a||"No answer")}${x.p===null?" (no figure)"',1)
rep('${s.near?"🎯 ":""}${esc(s.n)}','${s.near?"🎯 ":""}${fE(c,s.n)}${esc(s.n)}',1)
rep('dock(D("undo","Undo last","ghost"),D("again","🔁 Rematch"))]}','dock(D("endm","End match","ghost"),D("again","🔁 Rematch"))]}',1)
rep('<div class="row" style="margin-top:10px"><button class="ghost" data-act="copy">Copy results</button>','<div class="row" style="margin-top:10px"><button class="ghost" data-act="undo">↩ Undo last round</button><button class="ghost" data-act="copy">Copy results</button>',1)
# Round summary: winner, standings, highs & lows only
rep('const rk=pickBy(t.map(p=>({n:p.name,wins:p.wins})),p=>p.wins,false);if(rk&&rk.v>=2)out.push','const rk=null;if(rk)out.push',1)
rep('if(ok.length>=2){const c=pickBy(','if(0){const c=pickBy(',1)
rep('if(R.length>=6&&t.length>=3){const half','if(0){const half',1)
rep('if(t.length>=3)out.push({e:"🥄"','if(0)out.push({e:"🥄"',1)
rep('out=[];if(R.length<3)return out;','out=[];if(R.length<1)return out;',1)
_o=open('/home/claude/data/fin_old1.txt').read().rstrip('\n');_n=open('/home/claude/data/fin_new1.txt').read().rstrip('\n');rep(_o,_n,1)
_o=open('/home/claude/data/fin_old2.txt').read().rstrip('\n');_n=open('/home/claude/data/fin_new2.txt').read().rstrip('\n');rep(_o,_n,1)

# ---- V4i: quick start, join from home, juicy card, preload
rep('return[hero+custBanner()+live+shareCard()+how+ownerLine(),has?dock(D("cont","Continue game"),D("new","New game","ghost")):D("new","New game")]}','return[hero+custBanner()+live+joinBtn()+shareCard()+how+ownerLine(),has?dock(D("cont","Continue game"),D("new","New game","ghost")):D("new","New game")]}',1)
rep('A.joinscr=()=>{UI.err="";S.screen="join";render()};','A.joinscr=()=>{UI.err="";UI.jfrom=S.screen;S.screen="join";render();window.scrollTo(0,0)};',1)
rep('A.jback=()=>{UI.err="";S.screen="setup";render()};','A.jback=()=>{UI.err="";S.screen=UI.jfrom==="home"?"home":"setup";render()};',1)
rep('const t=totals();g.font="600 36px "+fb;g.fillStyle="#c9b79c";g.fillText("WINNER"','const t=totals(),JM=juicyList();g.font="600 36px "+fb;g.fillStyle="#c9b79c";g.fillText("WINNER"',1)
rep('t.slice(0,7).forEach((p,i)=>{g.fillStyle=i===0?','t.slice(0,JM.length?5:7).forEach((p,i)=>{g.fillStyle=i===0?',1)
rep('AW=awards().sort(','AW=awards().filter(a=>!(JM.length&&a.t==="Big Juicy")).sort(',1)
rep('AW.forEach(a=>{if(y>H-70)return;','AW.forEach(a=>{if(y>(JM.length?H-330:H-70))return;',1)
rep('return cv}\nlet RECAP="";','juicyPanel(g,W,H,fb,ft,JM);return cv}\nlet RECAP="";',1)
rep('viewport-fit=cover">','viewport-fit=cover"><link rel="preload" href="bank.json" as="fetch" crossorigin="anonymous">',1)
rep('@media (prefers-reduced-motion:reduce){#skin .f,#skin .fly{animation:none;display:none}}',r'''body.sk-burns{background:repeating-linear-gradient(90deg,rgba(138,91,176,.12) 0 5px,transparent 5px 50px,rgba(255,255,255,.04) 50px 52px,transparent 52px 100px),repeating-linear-gradient(0deg,rgba(138,91,176,.12) 0 5px,transparent 5px 50px,rgba(255,255,255,.04) 50px 52px,transparent 52px 100px),radial-gradient(120% 55% at 50% -4%,#1b3160,#060d1c 62%) fixed;--gold:#e0b552;--gold2:#f4d98c;--btn:#16274a;--edge:rgba(244,217,140,.55);--line:rgba(244,217,140,.22)}body.sk-burns #dock{background:linear-gradient(to top,#060d1c 62%,rgba(6,13,28,0))}
body.sk-val{background:radial-gradient(120% 55% at 50% -4%,#6b1430,#1c050c 62%) fixed;--gold:#f4a6be;--gold2:#ffd1dc;--btn:#4a0c20;--edge:rgba(255,209,220,.5);--line:rgba(255,209,220,.2)}body.sk-val #dock{background:linear-gradient(to top,#1c050c 62%,rgba(28,5,12,0))}
body.sk-paddy{background:radial-gradient(120% 55% at 50% -4%,#1d6b3a,#06190d 62%) fixed;--gold:#e8c35a;--gold2:#f6dc8e;--btn:#124226;--edge:rgba(246,220,142,.5);--line:rgba(246,220,142,.22)}body.sk-paddy #dock{background:linear-gradient(to top,#06190d 62%,rgba(6,25,13,0))}
body.sk-bonfire{background:radial-gradient(120% 55% at 50% 110%,#5a2410,#1a1530 45%,#05040c 85%) fixed;--gold:#ff9d3b;--gold2:#ffc27a;--btn:#2a2140;--edge:rgba(255,194,122,.55);--line:rgba(255,194,122,.22)}body.sk-bonfire #dock{background:linear-gradient(to top,#05040c 62%,rgba(5,4,12,0))}
@media (prefers-reduced-motion:reduce){#dmd svg{animation:none}}
body.sk-nye{background:radial-gradient(120% 55% at 50% -4%,#2a2a2a,#050505 62%) fixed;--gold:#e8c674;--gold2:#f6e3a8;--btn:#222;--edge:rgba(246,227,168,.55);--line:rgba(246,227,168,.22)}body.sk-nye #dock{background:linear-gradient(to top,#050505 62%,rgba(5,5,5,0))}
@media (prefers-reduced-motion:reduce){#skin .f,#skin .fly{animation:none;display:none}}''',1)
_a=s.index('function catOpts(){');_b=s.index('\n',_a)
s=s[:_a]+open('/home/claude/data/catopts.js').read().strip()+s[_b:]

# ---- 22 Dec: nonsense / blank / ruled-out answers score 20 or the round's worst real answer + 5, whichever is higher
_R=[('function MK0(c){return S.players.map(','function MK0(c){const R=S.players.map(',1),
('dq:!!e.dq}})}\nfunction adjFor','dq:!!e.dq}});const okd=R.filter(x=>!x.pen&&x.diff!==null).map(x=>x.diff);const pv=okd.length?Math.max(PEN,Math.max(...okd)+5):PEN;R.forEach(x=>{if(x.pen)x.diff=pv});return R}\nfunction adjFor',1),
('${x.dq?"Out +"+fmt(PEN+adj):x.pen?"+"+fmt(PEN+adj):','${x.dq?"Out +"+fmt(x.diff+adj):x.pen?"+"+fmt(x.diff+adj):',1),
('${x.dq?"Out +"+PEN:x.pen?"+"+PEN:','${x.dq?"Out +"+fmt(x.diff):x.pen?"+"+fmt(x.diff):',1),
('<div class="big">${x.pen?"+"+PEN:','<div class="big">${x.pen?"+"+fmt(x.diff):',1),
('Anything left blank scores +${PEN}.','Anything left blank scores 20, or the worst real answer +5 if that’s more.',1),
('Pick again, or keep it and take +${PEN}.','Pick again, or keep it and take 20 (or the worst real answer +5 if that’s more).',1),
('>Keep it: +${PEN}</button>','>Keep it: +20 or more</button>',1),
('so it scores +${PEN}.`','so it scores 20, or the worst real answer +5 if that’s more.`',1),
('Answers that aren’t in your table score +${PEN}.','Answers that aren’t in your table score 20, or the worst real answer +5 if that’s more.',1),
('so it scores +"+PEN+"."','so it scores 20, or the worst real answer +5 if that’s more."',1)]
for _a,_b,_c in _R:
    assert s.count(_a)==_c,('pen rule',_a[:60],s.count(_a)); s=s.replace(_a,_b)
# morning-fixes branch (22 Dec): room fixes, typo suggestions, downloads, teams names
import json as _j
for _A,_B in _j.load(open('/home/claude/data/morning_fixes_hunks.json')):
    assert s.count(_A)==1,('morning fix anchor',_A[:80]); s=s.replace(_A,_B)

# ---- 22 Dec: Supabase pinned, "Connecting…", guests see final standings
_R2=[('@supabase/supabase-js@2/dist','@supabase/supabase-js@2.45.4/dist',1),
('A.host=async()=>{if(RM){try{RM.leave()}catch(e){}RM=null}let r=await getRoom();','A.host=async()=>{if(RM){try{RM.leave()}catch(e){}RM=null}UI.err="";toast("Connecting…");let r=await getRoom();',1),
('if(!code||!nm){UI.err="Enter the room code and your name.";render();return}\nlet r=await getRoom();','if(!code||!nm){UI.err="Enter the room code and your name.";render();return}\nUI.err="";toast("Connecting…");let r=await getRoom();',1),
('S.screen="final";save();render();confetti();leagueRecord()','S.screen="final";save();render();confetti();leagueRecord();roomFinal()',1),
('A.final=()=>{UI.sheet="";S.screen="final";save();render();','A.final=()=>{UI.sheet="";S.screen="final";save();render();roomFinal();',1),
('RM.on("result",m=>{PS={phase:"r",res:m.data};S.screen="player";render()});','RM.on("result",m=>{PS={phase:"r",res:m.data};S.screen="player";render()});RM.on("final",m=>{PS={phase:"f",t:((m.data||{}).t)||[]};S.screen="player";render()});',1),
('else{const rows=p.res.rows,bb=bestD(rows)','else if(p.phase==="f"){const t=p.t||[];h+=`<h2 style="margin-top:0">Final standings</h2>${t.length?`<div class="card" style="text-align:center"><div class="lab">Winner</div><b style="font:700 26px var(--ft)">🏆 ${esc(t[0].name)}</b></div>`:""}`+t.map((x,i)=>`<div class="card res ${i===0?"win":""}"><div><b>${i+1}. ${esc(x.name)}</b><div class="mute">${x.wins||0} round${x.wins===1?"":"s"} won</div></div><div class="big">${fmt(x.total)}</div></div>`).join("")+`<p class="mute">Lowest total wins. Thanks for playing.</p>`}\nelse{const rows=p.res.rows,bb=bestD(rows)',1),
('function viewPlayer(){','function roomFinal(){try{if(RM&&IS_HOST)RM.emit("final",{t:totals().map(x=>({name:x.name,total:x.total,wins:x.wins}))}).catch(()=>{})}catch(e){}}\nfunction viewPlayer(){',1)]
for _a,_b,_c in _R2:
    assert s.count(_a)==_c,('supa',_a[:60],s.count(_a)); s=s.replace(_a,_b)

# ---- 22 Dec: game reports from the website go to Supabase (table game_reports) when no Apps Script link is set
_R3=[('function fbOn(){return!!window.claude||!!fbUrl()}','function fbOn(){return!!window.claude||!!fbUrl()||!!accCfg()}',1),
('const u=fbUrl();if(!u)return false;await fetch(u,{method:"POST",mode:"no-cors",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify(flat)});return true}','const u=fbUrl();if(u){await fetch(u,{method:"POST",mode:"no-cors",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify(flat)});return true}const c=accCfg();if(!c)return false;const row={};["at","version","bank","game","players","rounds","stars","note","binned","flagged","written","questions","scores"].forEach(k=>{row[k]=flat[k]===undefined||flat[k]===null?null:String(flat[k])});const r=await fetch(c.supabaseUrl+"/rest/v1/game_reports",{method:"POST",headers:{apikey:c.anonKey,Authorization:"Bearer "+c.anonKey,"Content-Type":"application/json",Prefer:"return=minimal"},body:JSON.stringify(row)});return r.ok}',1)]
for _a,_b,_c in _R3:
    assert s.count(_a)==_c,('fb',_a[:60],s.count(_a)); s=s.replace(_a,_b)
_R4=[('<div class="row" style="gap:6px;flex-wrap:wrap"><a class="lnk" href="https://www.google.com','<div class="lnkg"><a class="lnk" href="https://www.google.com',1),
('text-decoration:none;font-size:15px}','text-decoration:none;font-size:15px}.lnkg{display:grid;grid-template-columns:1fr 1fr;gap:6px}.lnkg .lnk,.lnkg button{padding:0 8px;font-size:14px;line-height:1.2;text-align:center;min-width:0}',1),]
for _a,_b,_c in _R4:
    _n=s.count(_a);assert _n==_c,(_a[:60],_n);s=s.replace(_a,_b)
_R5=[('enterkeyhint="${i<n-1?"next":"done"}"></div>${S.teams?','enterkeyhint="${i<n-1?"next":"done"}"></div>${S.teams?"":nameHintHtml(i)}${S.teams?',1),
('<p class="mute" style="font-size:13px">Names must match from game to game to count as the same player.</p>`,dock(D("home","Back","ghost"))]}','<p class="mute" style="font-size:13px">Names must match from game to game to count as the same player.</p>${mergeHtml()}`,dock(D("home","Back","ghost"))]}',1)]
for _a,_b,_c in _R5:
    _n=s.count(_a);assert _n==_c,(_a[:60],_n);s=s.replace(_a,_b)


open(p,'w').write(s); print('patched',len(s))
