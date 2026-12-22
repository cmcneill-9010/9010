/* ---------- V4: shuffle bag + rhythm ---------- */
let SEEN={};try{SEEN=JSON.parse(localStorage.getItem(K+"-seen"))||{}}catch(e){}
function markSeen(id){if(!id||String(id).startsWith("own-"))return;SEEN[id]=1;try{if(DIX[id])noteStyle(DIX[id].q)}catch(e){}try{localStorage.setItem(K+"-seen",JSON.stringify(SEEN))}catch(e){}}
function tplOf(q){return String(q||"").toLowerCase().replace(/[’']s\b/g,"").split(/\s+/).slice(0,3).join(" ")}
function rInfo(r){const d=r.did&&DIX[r.did];return{q:r.q||"",cat:r.cat||"",fam:r.fam||famT(r.theme||r.q),tpl:tplOf(r.q),pool:String((d&&d.pool)||r.pool||"").toLowerCase()}}
function pick(cat,mode){const all0=pool(cat),np=(S.players&&S.players.length)||0,fit=all0.filter(x=>!x.did||(x.n||0)>=Math.max(6,np)),all=fit.length?fit:all0;if(!all.length)return null;S.seen=S.seen||{};
let l=all.filter(x=>!(x.did&&SEEN[x.did])&&!S.seen[x.q]);l=feudFilter(l,cat);if(S.rounds.length>=2&&S.rounds.slice(-2).every(r=>r.level&&r.level.k==="hard")){const e=l.filter(x=>!x.hard&&!((DIX[x.did]||{}).diff==="hard"));if(e.length)l=e}
if(!l.length){all.forEach(x=>{if(x.did)delete SEEN[x.did]});try{localStorage.setItem(K+"-seen",JSON.stringify(SEEN))}catch(e){}l=all.filter(x=>!S.seen[x.q]);if(!l.length)l=all}
if(mode==="hard"){const h=l.filter(x=>x.hard);if(h.length)l=h;else{const h2=l.filter(x=>!x.broad&&x.did);if(h2.length)l=h2}}

const hist=S.rounds.slice(-8).map(rInfo);if(S.cur&&S.cur.q&&S.cur.step!=="pick")hist.push(rInfo(S.cur));
const sty=hist.map(h=>styleOf(h.q||"")),fam=hist.map(h=>h.fam),L1=hist[hist.length-1],RT=recentStyles(),nC=hist.filter(h=>styleOf(h.q||"")==="country").length,cap=Math.max(1,Math.ceil((S.rounds.length+1)/5));
const wt=x=>{const st=styleOf(x.q),fm=famOf(x);let w=x.broad?1.4:1;if(L1&&st===styleOf(L1.q||""))w*=.01;const i=sty.lastIndexOf(st);if(i>=0){const back=sty.length-i;w*=back<=3?.04:.3}if(fam.includes(fm))w*=.25;if(L1&&x.cat===L1.cat)w*=.6;if(L1&&String(x.pool||"").toLowerCase()===L1.pool)w*=.5;if(st==="country"&&nC>=cap)w*=.04;const r=RT.indexOf(st);if(r>=0)w*=.5+.5*(r/RT.length);return w};
const ws=l.map(wt),tot=ws.reduce((a,b)=>a+b,0);let r=Math.random()*tot;for(let i=0;i<l.length;i++){r-=ws[i];if(r<=0)return l[i]}return l[l.length-1]}
function styleOf(q){const s=String(q||"").toLowerCase().replace(/[‘’']/g,"’");let m=s.match(/’s? share of (?:a|an) (?:european |african |asian |american |)(?:country|us state)’s (.+?)(?: in the americas)?$/);if(m)return"poll:"+m[1];if(/^a country’s share of/.test(s))return"country";m=s.match(/^an? ([a-z -]+?)’s? share of (.+)$/);if(m){const t=m[2].replace(/^(?:the |all |all the )?[^’]*’s? /,"").replace(/,? \d{4}.*$/,"");return"of:"+t.split(" ").slice(0,3).join(" ")}return tplOf(q)}
function recentStyles(){try{return JSON.parse(localStorage.getItem(K+"-rsty"))||[]}catch(e){return[]}}
function noteStyle(q){try{const L=recentStyles().filter(x=>x!==styleOf(q));L.push(styleOf(q));localStorage.setItem(K+"-rsty",JSON.stringify(L.slice(-40)))}catch(e){}}
/* ---------- V4: context ---------- */
const TERMS=[
[/French Open|Roland[- ]Garros/i,"French Open: the Grand Slam tennis tournament played on clay in Paris each May–June."],
[/Wimbledon/i,"Wimbledon: the oldest Grand Slam tennis tournament, played on grass in London each summer."],
[/US Open/i,"US Open: the Grand Slam tennis tournament held in New York each August–September."],
[/Australian Open/i,"Australian Open: the Grand Slam tennis tournament held in Melbourne each January."],
[/Grand Slam/i,"Grand Slam (tennis): the four biggest tournaments — Australian Open, French Open, Wimbledon and US Open."],
[/Open era/i,"Open era: since 1968, when professionals were first allowed to play the Grand Slams."],
[/Ballon d’Or/i,"Ballon d’Or: the award for the world’s best footballer of the year, run by France Football."],
[/Champions League|European Cup/i,"Champions League: Europe’s top club football competition (called the European Cup until 1992)."],
[/Europa League|UEFA Cup/i,"Europa League: Europe’s second-tier club competition, formerly the UEFA Cup."],
[/La Liga/i,"La Liga: Spain’s top football division."],[/Serie A/i,"Serie A: Italy’s top football division."],[/Bundesliga/i,"Bundesliga: Germany’s top football division."],[/Ligue 1/i,"Ligue 1: France’s top football division."],
[/Copa del Rey/i,"Copa del Rey: Spain’s main knockout cup, the equivalent of the FA Cup."],[/DFB-Pokal/i,"DFB-Pokal: Germany’s main knockout cup."],
[/League Cup/i,"League Cup: England’s second knockout cup, open to the 92 league clubs (currently the Carabao Cup)."],
[/Scottish Cup/i,"Scottish Cup: Scotland’s main knockout football cup, first played in 1873."],
[/top-flight|top flight/i,"Top flight: the highest division of a country’s league."],
[/top eight/i,"Top eight: only the eight clubs with the most points that season are counted."],
[/constructors/i,"Constructors: the teams in Formula 1 (Ferrari, McLaren and so on), scored separately from drivers."],
[/pole position/i,"Pole position: starting first on the grid, earned by the fastest qualifying lap."],
[/Tour de France/i,"Tour de France: the three-week cycling race around France each July."],
[/stage win/i,"Stage win: the Tour is split into daily stages; winning one is a prize in its own right."],
[/ultra-trail/i,"Ultra-trail: off-road running races longer than a marathon, often 100 km or more."],
[/London Marathon/i,"London Marathon: held each spring since 1981, with men’s, women’s and wheelchair races."],
[/Six Nations/i,"Six Nations: rugby union’s annual tournament between England, France, Ireland, Italy, Scotland and Wales."],
[/Super Bowl/i,"Super Bowl: the NFL’s championship game, famous for its expensive TV adverts."],
[/Hot 100/i,"Hot 100: Billboard’s weekly chart of the most popular songs in the US."],
[/No\. 1|number one/i,"No. 1: the top spot on the weekly singles chart."],
[/New York Times bestseller/i,"NYT bestseller list: the best-known weekly US book chart, running since 1931."],
[/Goodreads/i,"Goodreads: the book-rating website owned by Amazon; counts are numbers of reader ratings."],
[/Project Gutenberg/i,"Project Gutenberg: a free online library of out-of-copyright books."],
[/Booker/i,"Booker Prize: the UK’s best-known prize for a novel written in English."],
[/Nobel/i,"Nobel Prizes: awarded each year since 1901 in physics, chemistry, medicine, literature, peace and (since 1969) economics."],
[/Oscar|Academy Award/i,"Oscars: the Academy Awards, Hollywood’s main film prizes, handed out each spring."],
[/International Feature/i,"Best International Feature: the Oscar for a film made outside the US in a language other than English."],
[/BARB/i,"BARB: the body that measures UK TV audiences."],
[/most-watched TV broadcasts/i,"Most-watched broadcasts: each show’s single biggest audience that year, as measured by BARB."],
[/Netflix/i,"Netflix figures: from Netflix’s own twice-yearly ‘What We Watched’ reports."],
[/box office|takings/i,"Box office: money taken in cinema ticket sales, not adjusted for inflation."],
[/GDP|economy/i,"GDP: the total value of everything a country produces in a year; a measure of the size of its economy."],
[/Maddison/i,"Maddison: a long-running academic project estimating economies and populations back to the year 1."],
[/\bthe EU\b/i,"EU: the European Union, today 27 member countries."],[/eurozone/i,"Eurozone: the EU countries that use the euro."],
[/\bG7\b/i,"G7: Canada, France, Germany, Italy, Japan, the UK and the US."],[/\bG20\b/i,"G20: the 19 biggest economies plus the EU and African Union."],
[/BRICS/i,"BRICS: Brazil, Russia, India, China and South Africa, joined in 2024 by Egypt, Ethiopia, Iran, the UAE and Indonesia."],
[/ASEAN/i,"ASEAN: the 10-country Association of Southeast Asian Nations."],[/OPEC/i,"OPEC: the cartel of oil-exporting countries."],
[/Arab League/i,"Arab League: 22 Arabic-speaking countries in the Middle East and North Africa."],[/NATO/i,"NATO: the North Atlantic military alliance, now 32 members."],
[/Commonwealth/i,"Commonwealth: 56 countries, mostly former parts of the British Empire."],
[/former Soviet Union/i,"Former Soviet Union: the 15 countries that were part of the USSR until 1991."],
[/former Yugoslavia/i,"Former Yugoslavia: Slovenia, Croatia, Bosnia, Serbia, Montenegro, North Macedonia and Kosovo."],
[/Balkans/i,"The Balkans: south-east Europe, from Slovenia down to Greece."],
[/Sub-Saharan/i,"Sub-Saharan Africa: all of Africa south of the Sahara desert."],
[/world region|region’s share/i,"World regions: the World Bank’s seven regions of the world."],
[/primary energy|energy the UK used/i,"Primary energy: all energy used (transport, heating, industry), not just electricity."],
[/Bioenergy|biofuel/i,"Bioenergy: power from burning wood, crops and other organic matter."],
[/CO₂/i,"CO₂ emissions: carbon dioxide from burning fossil fuels and industry such as cement."],
[/biomass|by mass/i,"Biomass: the combined weight of living things, measured in carbon."],
[/Big Garden Birdwatch/i,"Big Garden Birdwatch: the RSPB’s yearly count, when people tally the birds in their garden over one hour in January."],
[/refugees/i,"Refugees: people forced to flee their country, as counted by UNHCR."],
[/Erasmus/i,"Erasmus+: the EU programme that pays for students and staff to study or train abroad."],
[/SIPRI|military spending/i,"Military spending: SIPRI’s yearly estimates of what each country spends on defence."],
[/nuclear warheads|nuclear explosions/i,"Nuclear figures: estimates from SIPRI and the Federation of American Scientists."],
[/Ipsos|worries/i,"Ipsos What Worries the World: a monthly survey across around 30 countries."],
[/Kantar|supermarket/i,"Supermarket share: Kantar’s measure of how much UK grocery spending goes to each chain."],
[/SMMT|new cars|car brand/i,"New cars: SMMT figures for new car registrations in the UK."],
[/Deloitte Money League/i,"Deloitte Money League: the yearly ranking of football clubs by revenue."],
[/Forbes/i,"Forbes: the business magazine that ranks the richest people and most valuable teams."],
[/YouGov/i,"YouGov: the UK polling company; figures are from its surveys of adults."],
[/staple foods/i,"Staple foods: 11 basics (meats, fish, eggs, dairy, wheat, rice, soy and nuts), measured in kilos eaten per person."],
[/Olympic/i,"Olympic medals: counted per event, so a team gold counts once."],
[/Winter Olympic/i,"Winter Olympics: held every four years, two years apart from the Summer Games."],
[/Eurovision/i,"Eurovision: Europe’s yearly song contest, running since 1956."],
[/Formula 1|F1/i,"Formula 1: the top level of single-seater motor racing; points are given for finishing positions."],
[/F1 season/i,"F1 season: points from the drivers’ championship standings at the end of that year."],
[/large airports/i,"Large airports: airports with big scheduled passenger services, as classed by OurAirports."],
[/flags put together|on .* flags/i,"Flag colours: measured pixel by pixel, with every flag counted at the same size."],
[/Roman emperors/i,"Roman emperors: from Augustus (27 BC) to Theodosius (395), when the empire split."],
[/rocket launches/i,"Orbital launches: rockets aiming to put something into orbit, failures included."],
[/Spotify/i,"Spotify: the music-streaming service."],[/YouTube/i,"YouTube: Google’s video site; figures are subscriber or view counts."],
[/Premier League/i,"Premier League: England’s top football division since 1992."],
[/FA Cup/i,"FA Cup: English football’s oldest knockout competition, first played in 1871–72."]];
function ctxOf(c){if(!c||!c.q)return[];const out=[],t=c.q;TERMS.forEach(([re,x])=>{if(re.test(t)&&!out.includes(x))out.push(x)});return out.slice(0,4)}
A.ctx=()=>{UI.sheet="ctx";render()};
