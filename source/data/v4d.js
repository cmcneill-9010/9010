/* ---------- V4d: paste a table, flags, awards ---------- */
// 1. Paste a table into the writer's figures
function pnum(x){const v=parseFloat(String(x).replace(/[^\d.\-]/g,""));return isFinite(v)?v:null}
function cleanName(t){return String(t).replace(/^\s*(?:#?\d{1,3}[.)\]:]?|[-–•*·])\s+/,"").replace(/^[\s\-–:|,·]+|[\s\-–:|,·(=]+$/g,"").replace(/\s{2,}/g," ").trim()}
const SKIPN=/^(total|sum|all|overall|rank|name|country|pos(ition)?|#|other answers?)$/i;
function parseTable(txt){const lines=String(txt||"").replace(/\r/g,"").replace(/\u00a0/g," ").split("\n").map(l=>l.replace(/\[[^\]]{0,12}\]/g,"").trim()).filter(Boolean);
const out=[];let pend=null;const isNum=c=>/^[~≈<>]?\s*-?\d[\d,]*(\.\d+)?\s*%?$/.test(c);
for(const l of lines){let name="",val=null,pct=false;const letters=/[A-Za-z\u00C0-\u024F]/.test(l);
const cells=l.includes("\t")?l.split("\t").map(x=>x.trim()).filter(Boolean):null;
if(cells&&cells.length>1){const nc=cells.find(c=>/[A-Za-z\u00C0-\u024F]/.test(c)&&!isNum(c));const pc=cells.filter(c=>/\d\s*%/.test(c));const pick=pc.length?pc[pc.length-1]:[...cells].reverse().find(c=>isNum(c));if(nc&&pick){name=nc;val=pnum(pick);pct=/%/.test(pick)}else if(nc&&!pick){pend=cleanName(nc);continue}}
else if(!letters){const m=l.match(/-?\d[\d,]*(?:\.\d+)?/g);if(m&&pend){name=pend;val=pnum(m[m.length-1]);pct=/%/.test(l);pend=null}else continue}
else{const pm=l.match(/-?\d[\d,]*(?:\.\d+)?\s*%/g),nm=l.match(/-?\d[\d,]*(?:\.\d+)?/g);if(!nm){pend=cleanName(l);continue}
const raw=pm?pm[pm.length-1]:nm[nm.length-1];val=pnum(raw);pct=!!pm;const at=l.lastIndexOf(raw);let before=l.slice(0,at),after=l.slice(at+raw.length);name=/[A-Za-z\u00C0-\u024F]/.test(before)?before:after;name=name.replace(/(\s+-?\d[\d,]*(\.\d+)?\s*%?)+\s*$/,"")}
name=cleanName(name);pend=null;if(!name||val==null||val<0||SKIPN.test(name))continue;out.push({n:name.slice(0,60),v:val,pct})}
const seen=new Set();return out.filter(x=>{const k=x.n.toLowerCase();if(seen.has(k))return false;seen.add(k);return true})}
A.wpaste=()=>{const w=S.cur&&S.cur.w;if(!w)return;let rows=parseTable(UI.wpaste);if(!rows.length){UI.wpmsg="";UI.err="I couldn’t find names with figures in that. Copy whole rows of the table, names and numbers together.";render();return}
let note="";const anyPct=rows.some(x=>x.pct),max=Math.max(...rows.map(x=>x.v));
const tot0=rows.reduce((a,x)=>a+x.v,0);if(!anyPct&&(max>100||(w.type==="full"&&(tot0<90||tot0>110)))){const tot=tot0;rows=rows.map(x=>({n:x.n,v:Math.round(x.v/tot*1000)/10}));note=` Those looked like raw numbers, so I turned them into shares of their total (${Math.round(tot).toLocaleString("en-GB")}).`}
rows.sort((a,b)=>b.v-a.v);const extra=rows.length>30;rows=rows.slice(0,30);
w.rows=rows.map(x=>({n:x.n,p:String(Math.round(x.v*100)/100)}));while(w.rows.length<7)w.rows.push({n:"",p:""});
const sum=rows.reduce((a,x)=>a+x.v,0);
UI.wpmsg=`Filled in ${rows.length} answer${rows.length===1?"":"s"}${extra?" (the top 30)":""}.${note}${rows.length<7?" Add a few more: 7 or more works best.":""}${w.type==="full"&&(sum<90||sum>110)?` They add up to ${Math.round(sum*10)/10}%, so check nothing’s missing.`:""} Check them over before you lock.`;
UI.wpaste="";UI.wpopen=false;UI.err="";save();render()};
A.wpopen=()=>{UI.wpopen=!UI.wpopen;render()};
function pasteHtml(){return`<div class="card" style="margin:10px 0 4px;padding:12px"><button class="ghost sm" data-act="wpopen" style="width:100%">📋 Paste a table${UI.wpopen?" ▲":" ▼"}</button>${UI.wpopen?`<p class="mute" style="font-size:13px;margin:8px 0 6px">On the source page, select the table rows (names and figures), copy, and paste here. Percentages or raw numbers both work.</p><textarea data-f="wpaste" rows="5" placeholder="Paste the table here" style="width:100%">${esc(UI.wpaste||"")}</textarea><button class="go" data-act="wpaste" style="margin-top:8px">Fill in my answers</button>`:""}</div>${UI.wpmsg?`<div class="card" style="border-color:var(--gold);font-size:14px;margin:6px 0">✅ ${esc(UI.wpmsg)}</div>`:""}`}

// 3. Flag a question from the answers screen
const FREAS={wrong:"Figures look wrong",old:"Out of date",obscure:"Too obscure",dull:"Boring",wording:"Confusing wording"};
let FLG={};try{FLG=JSON.parse(localStorage.getItem(K+"-flags"))||{}}catch(e){}
function saveFLG(){try{localStorage.setItem(K+"-flags",JSON.stringify(FLG))}catch(e){}}
function flagListen(db){try{db.collection("flags").onSnapshot(s=>{s.docs.forEach(d=>{const v=d.data();if(v&&v.q)FLG[d.id]=v});saveFLG();if(S.screen==="review")render()},()=>{})}catch(e){}}
function openFlags(){return Object.values(FLG).filter(x=>x&&x.st==="open").length}
A.flag=()=>{UI.fr=[];UI.fnote="";UI.sheet="flag";render()};
A.fr=el=>{const k=el.dataset.k;UI.fr=UI.fr||[];UI.fr=UI.fr.includes(k)?UI.fr.filter(x=>x!==k):UI.fr.concat(k);render()};
function flagSheet(){const c=S.cur;return`<div class="sheet" data-act="closesheet"><div class="p"><div class="lab">🚩 Flag this question</div><div style="font-size:15px;margin:0 0 10px">${esc((c&&c.q)||"")}</div><div class="row" style="flex-wrap:wrap;gap:6px">${Object.entries(FREAS).map(([k,v])=>`<button class="ghost sm ${(UI.fr||[]).includes(k)?"hot":""}" data-act="fr" data-k="${k}">${v}</button>`).join("")}</div><textarea data-f="fnote" rows="2" placeholder="Anything to add? (optional)" maxlength="300" style="width:100%;margin-top:10px">${esc(UI.fnote||"")}</textarea><button class="go" data-act="fsend" style="margin-top:10px" ${(UI.fr||[]).length||(UI.fnote||"").trim()?"":"disabled"}>Send to the review list</button><button class="ghost" data-act="closesheet" style="text-align:center">Cancel</button></div></div>`}
A.fsend=async()=>{const c=S.cur;if(!c||!c.q)return;const id=qid(c.q),cur=FLG[id]||{q:c.q,cat:c.cat||"",did:c.did||"",reasons:{},notes:[],n:0};const doc=Object.assign({},cur,{st:"open",at:Date.now(),n:(cur.n||0)+1,reasons:Object.assign({},cur.reasons||{})});(UI.fr||[]).forEach(k=>{doc.reasons[k]=(doc.reasons[k]||0)+1});const note=(UI.fnote||"").trim();if(note)doc.notes=(cur.notes||[]).concat(note.slice(0,300)).slice(-10);
FLG[id]=doc;saveFLG();c.flagged=1;save();UI.sheet="";UI.fr=[];UI.fnote="";render();toast("🚩 Flagged. It’s in the review list.");if(VDB){try{await VDB.doc("flags/"+id).set(doc)}catch(e){}}};
A.fset=async el=>{const id=el.dataset.id,k=el.dataset.k,x=FLG[id];if(!x)return;if(k==="bin"){try{shareBin(x.q,x.cat)}catch(e){}}x.st=k==="bin"?"binned":k==="ok"?"kept":"open";x.at2=Date.now();saveFLG();render();toast(k==="bin"?"Binned. It won’t come up again.":k==="ok"?"Kept. Flag cleared.":"Back in the list.");if(VDB){try{await VDB.doc("flags/"+id).set(x)}catch(e){}}};
function flagBtn(c){return c.flagged?`<div class="mute" style="text-align:center;font-size:14px;margin:4px 0 10px">🚩 Flagged for review</div>`:`<button class="ghost sm" data-act="flag" style="width:100%;margin:0 0 10px">🚩 Flag this question</button>`}
function flagList(){const l=Object.entries(FLG).map(([id,v])=>Object.assign({id},v)).filter(x=>x.st==="open").sort((a,b)=>(b.n||0)-(a.n||0)||(b.at||0)-(a.at||0));
if(!l.length)return`<p class="mute">No flagged questions.</p>`;
return l.map(x=>`<div class="card"><div style="font-size:16px"><b>${esc(x.q)}</b></div><div class="mute" style="font-size:13px;margin:4px 0">${esc(x.cat||"")} · flagged ${x.n||1}×${x.at?" · last "+new Date(x.at).toLocaleDateString("en-GB"):""}</div><div style="font-size:14px;margin:6px 0">${Object.entries(x.reasons||{}).sort((a,b)=>b[1]-a[1]).map(([k,n])=>`${esc(FREAS[k]||k)}${n>1?" ×"+n:""}`).join(" · ")||"No reason given"}</div>${(x.notes||[]).map(n=>`<div class="mute" style="font-size:14px;margin:2px 0">“${esc(n)}”</div>`).join("")}<div class="row" style="gap:6px;margin-top:10px;flex-wrap:wrap"><button class="ghost sm danger" data-act="fset" data-id="${esc(x.id)}" data-k="bin">🗑 Bin it</button><button class="ghost sm" data-act="fset" data-id="${esc(x.id)}" data-k="ok">✓ It’s fine</button></div></div>`).join("")}

// 7. End-of-game awards
function awards(){const P=S.players,R=S.rounds,out=[];if(R.length<3)return out;const per=P.map(()=>[]);
R.forEach(r=>(r.rows||[]).forEach((x,i)=>{if(x&&x.diff!=null&&!x.writer&&!x.dq&&per[i])per[i].push(x.diff)}));
const ok=P.map((n,i)=>({n,d:per[i]})).filter(p=>p.d.length>=3);
const pickBy=(arr,f,low)=>{if(!arr.length)return null;const vs=arr.map(f),b=low?Math.min(...vs):Math.max(...vs);return{names:arr.filter((_,i)=>vs[i]===b).map(p=>p.n),v:b}};
const join=a=>a.length>2?a.slice(0,-1).join(", ")+" & "+a[a.length-1]:a.join(" & ");
const t=totals().filter(p=>p.played);
const rk=pickBy(t.map(p=>({n:p.name,wins:p.wins})),p=>p.wins,false);if(rk&&rk.v>=2)out.push({e:"👑",t:"Round king",n:join(rk.names),w:`${rk.v} rounds won`});
const st=gameStats();const qn=x=>{const i=R.findIndex(r=>r.q===x.q);return i>=0?"Q"+(i+1):""};if(st.best)out.push({e:"🎯",t:"Best call",n:st.best.name,w:`${qn(st.best)}, ${fmt(st.best.diff)} off`});
const sd=d=>{const m=d.reduce((a,x)=>a+x,0)/d.length;return Math.sqrt(d.reduce((a,x)=>a+(x-m)*(x-m),0)/d.length)};
if(ok.length>=2){const c=pickBy(ok,p=>Math.round(sd(p.d)*10)/10,true);if(c)out.push({e:"🧊",t:"Steady Eddie",n:join(c.names),w:"least up and down"});
const rc=pickBy(ok,p=>Math.max(...p.d)-Math.min(...p.d),false);if(rc&&rc.v>=10)out.push({e:"🎢",t:"Rollercoaster",n:join(rc.names),w:`swung ${fmt(Math.round(rc.v*10)/10)} points`})}
if(R.length>=6&&t.length>=3){const half=Math.floor(R.length/2),sum=P.map(()=>0);R.slice(0,half).forEach(r=>(r.rows||[]).forEach((x,i)=>{if(x&&x.diff!=null)sum[i]+=x.diff+((r.adj&&r.adj[i])||0)}));
const mid=P.map((n,i)=>({n,s:sum[i]})).sort((a,b)=>a.s-b.s).map(x=>x.n);const climb=t.map((p,i)=>({n:p.name,c:mid.indexOf(p.name)-i}));const cb=pickBy(climb,p=>p.c,false);if(cb&&cb.v>=2)out.push({e:"🚀",t:"Comeback",n:join(cb.names),w:`up ${cb.v} places in the second half`})}
if(st.worst&&st.worst!==st.best)out.push({e:"🙈",t:"Biggest miss",n:st.worst.name,w:`${qn(st.worst)}, ${fmt(st.worst.diff)} off`});
const bl=Object.entries(st.bulls);if(bl.length)out.push({e:"🍺",t:"Big Juicy",n:join(bl.map(([n,k])=>n+(k>1?" ×"+k:""))),w:"exactly 10%"});
if(t.length>=3)out.push({e:"🥄",t:"Wooden spoon",n:t[t.length-1].name,w:`${fmt(t[t.length-1].total)} points off`});
return out}
function awardsHtml(){const a=awards();if(!a.length)return"";return`<h2>Awards</h2>${a.map(x=>`<div class="card res"><div style="display:flex;gap:12px;align-items:center"><div style="font-size:30px">${x.e}</div><div><div class="mute" style="font-size:13px;letter-spacing:.04em;text-transform:uppercase">${esc(x.t)}</div><b>${esc(x.n)}</b><div class="mute" style="font-size:14px">${esc(x.w)}</div></div></div></div>`).join("")}`}

// 8. Pint badge on the share card
let BIMG=null,BIMGK="";function badgeImg(){const svg=ROUND(220),k=svg.length+":"+BADGE.glass+BADGE.bg+PRES+PTON;if(BIMGK===k)return BIMG;BIMGK=k;const im=new Image();im.onload=()=>{BIMG=im;if(S.screen==="final")render()};im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(svg.replace("<svg ",'<svg xmlns="http://www.w3.org/2000/svg" '));return BIMG}

// 2. Score unknown answers from what the table leaves over
function leftB(q){if(!q||q.structure!=="partition"||!q.items||!q.items.length)return null;const s=q.items.reduce((a,i)=>a+(+i.p||0),0),rem=Math.max(0,100-s),small=Math.min(...q.items.map(i=>+i.p||0));return Math.round(Math.min(small,rem))}
function sugFill(q,c,e){const a=nz(e.a),used=new Set(c.entries.map(x=>x.tid).filter(Boolean)),sc=[];if(a.length>=2)for(const it of q.items){let best=99;for(const k of keysOf(it.n)){if(!k||k.length<4)continue;let d=lev(a,k);if(a.length>=3&&(k.startsWith(a)||a.startsWith(k)))d=Math.min(d,1);if(a.length>=3&&k.includes(a))d=Math.min(d,1.5);const tol=a.length<4?0:Math.max(1,Math.floor(a.length*.3));if(d<=tol)best=Math.min(best,d/Math.max(4,k.length))}if(best<99)sc.push([best,it.n])}sc.sort((x,y)=>x[0]-y[0]);const fz=[...new Set(sc.map(x=>x[1]))].filter(n=>!used.has(n)).slice(0,3);let pool=q.items.filter(i=>!used.has(i.n)&&!fz.includes(i.n));if(pool.filter(i=>+i.p>0).length>=3)pool=pool.filter(i=>+i.p>0);pool=pool.map(i=>i.n);const rnd=[];while(rnd.length<3&&pool.length)rnd.push(pool.splice(Math.floor(Math.random()*pool.length),1)[0]);e.sug=fz.concat(rnd);e.sugN=fz.length}
function leftScore(c){const q=DIX[c.did],lb=leftB(q);c.entries.forEach(e=>{if(!e.a.trim()||e.p!==""||e.dq||e.writer||e.tid)return;e.rp=1;e.lbv=lb!=null&&lb<10?lb:-1;e.note="Not in our data.";try{if(q&&q.items)sugFill(q,c,e)}catch(_){}})}
