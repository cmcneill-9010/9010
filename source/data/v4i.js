/* ---------- V4i: quick start, join from home, Big Juicy share card ---------- */
function quickNames(){const n=S.names.map(x=>String(x||"").trim()),f=n.filter(Boolean);return{n,f,named:f.length>=2}}
function quickLine(){if(S.cur||S.rounds.length)return"";const{n,f,named}=quickNames(),len=S.limit?S.limit+" rounds":"play until you stop";
 const who=named?f.map(esc).join(", "):`${n.length} players (Player 1–${n.length})`;
 return`<p class="mute" style="text-align:center;font-size:14px;margin:12px 0 8px">⚡ Quick game: ${who} · ${len}.${named?"":" Tap Set up to add names."}</p>`}
function joinBtn(){return(window.claude||accCfg())?`<button class="ghost sm" data-act="joinscr" style="width:100%;margin:6px 0">🔗 Join a friend’s game</button>`:""}
A.quick=()=>{if(S.cur||S.rounds.length){if(A.cont)A.cont();return}while(S.names.length<2)S.names.push("");S.rounds=[];S.cur=null;S.players=[];UI.sheet="";A.start();save();window.scrollTo(0,0)};
function juicyList(){const out=[];S.rounds.forEach((r,ri)=>(r.rows||[]).forEach(x=>{if(x&&x.diff!==null&&x.diff!==undefined&&!x.pen&&!x.dq&&x.p!==null&&x.diff<0.05)out.push({name:x.name,a:x.a,q:r.q,n:ri+1})}));return out}
function juicyPanel(g,W,H,fb,ft,JM){if(!JM.length)return;const x=80,y=H-290,w=W-160,h=250,j=JM[0];
 const gr=g.createLinearGradient(0,y,0,y+h);gr.addColorStop(0,"#f0d68c");gr.addColorStop(1,"#c9a24a");g.fillStyle=gr;g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,28);else g.rect(x,y,w,h);g.fill();
 const fit=(t,mw)=>{t=String(t);if(g.measureText(t).width<=mw)return t;while(t.length>1&&g.measureText(t+"…").width>mw)t=t.slice(0,-1);return t.replace(/[\s,·]+$/,"")+"…"};
 g.textAlign="left";g.fillStyle="#5a1a10";g.font="700 30px "+fb;g.fillText("🍺  BIG JUICY · EXACTLY 10%",x+40,y+58);
 g.fillStyle="#2a0b10";g.font="700 58px "+ft;g.fillText(fit(j.name+": "+(j.a||""),w-80),x+40,y+130);
 g.fillStyle="#4a1f12";g.font="500 30px "+fb;g.fillText(fit("Q"+j.n+" · "+j.q,w-80),x+40,y+180);
 if(JM.length>1){g.font="600 28px "+fb;g.fillText("+ "+(JM.length-1)+" more Big Juicy"+(JM.length>2?"s":"")+" this game",x+40,y+222)}}
