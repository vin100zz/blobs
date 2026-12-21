// Run with Node and Playwright. The test page uses a private, in-memory copy
// of the game so the deterministic arena and inventory never ship to players.
const {chromium}=require('playwright');
const fs=require('node:fs');
const path=require('node:path');

async function main(){
 const browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL});
 try{
  const page=await browser.newPage({viewport:{width:1280,height:840}});
  await page.addInitScript(()=>{
   let seed=12345;
   Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
  });
  const errors=[];
  page.on('pageerror',e=>errors.push(e.stack));
  page.on('console',m=>{if(m.type()==='log')console.log(m.text())});
  const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')
   .replace(/^requestAnimationFrame\(frame\);/m, '')
   .replace('window.__blobs=', 'window.checkSpecials='+checkSpecials.toString()+';window.__blobs=');
  await page.route('**/*',r=>r.request().resourceType()==='document'
   ?r.fulfill({contentType:'text/html',body:html}):r.abort());
  await page.goto('http://blobs.test/');
  await page.waitForFunction(()=>!document.querySelector('#start').disabled,null,{timeout:15000});
  await page.evaluate(()=>window.checkSpecials());
  if(process.env.PREVIEW)await page.locator('#wpanel').screenshot({path:process.env.PREVIEW});
  if(errors.length)throw Error(errors.join('\n'));
 }finally{await browser.close()}
}
function checkSpecials(){
 function assert(ok,msg){if(!ok)throw Error(msg)}
 window.__blobs.setAll('human');
 Object.assign(opt,{per:2,time:0,mines:false,crates:false,sd:false,collapse:false,physics:false});
 topoKey='ile';themeKey='prairie';startGame();introLeft=0;countIn();
 assert(SPECIALS.length===12&&SPECIALS.every(w=>IMG[w.id].naturalWidth&&teams.every(t=>t.ammo[w.id]===0)),'Initial inventory or artwork');
 assert(crateContents(.29).kind==='health'&&!WBY[crateContents(.30).loot].special&&WBY[crateContents(.75).loot].special,'Crate odds');
 TOPO=TOPOS.caverne;
 for(let i=0;i<500;i++)assert(!['meteor','air'].includes(crateContents().loot),'Cave drop');
 TOPO=TOPOS.ile;
 function arena(id){
  objs=[];parts=[];mask.fill(0);mask.fill(1,800*W);
  waterY=water0=960;teamIdx=-1;teams[0].ui=-1;
  for(const [j,u] of units.entries())Object.assign(u,mkUnit(u.team,u.name),{x:[500,750,1280,1680][j],y:791,face:1,ground:true});
  if(id==='glove')units[1].x=545;
  if(id==='duck'){
   for(let y=800;y<H;y++)mask.fill(0,y*W+550,y*W+820);
   units[1].x=850
  }
  if(id==='magnet')spawn({type:'barrel',phys:1,x:640,y:790,vx:0,vy:0,rest:true});
  if(id==='banana')delete teams[0].ammo.banana; // Inventory from an older save
  nextTurn();paused=false;category=0;openWeapons();
  assert(!document.querySelector('.wt.rare'),'Special visible before pickup');
  spawn({type:'crate',kind:'weapon',loot:id,x:cur.x,y:cur.y});
  updUnit(cur);
  assert(hasAmmo(id)&&teams[1].ammo[id]===0,'Pickup '+id);
  document.querySelector('#cats button:last-child').click();
  document.querySelector('#wpanel .rare').click();
  assert(weapon===id,'Panel selection '+id)
 }
 for(const w of SPECIALS){
  const id=w.id;arena(id);const turn=turnNo;
  cur.aim=id==='glove'?0:.5;fuse=1;render();
  if(w.target)worldClick(750,775);
  else{keyAction(' ');if(w.charge){power=id==='duck'?.23:.24;keyUp(' ')}}
  assert(!hasAmmo(id)&&fired,'Consumption '+id);
  const seen=new Set();let swim=false,leap=false,furthest=0;
  for(let i=0;i<1000&&turnNo===turn;i++){
   if(i===65&&id==='sheep')keyAction(' ');
   update();
   for(const o of objs){
    if(!seen.has(o.type))drawObj(o);
    seen.add(o.type);swim||=!!o.swim;leap||=!!o.leap;
    if(o.type===id)furthest=Math.max(furthest,o.x)
   }
   if(i===18||i===72)render()
  }
  console.log(id,turnNo-turn,units[1].hp,Math.round(units[1].x),[...seen].join(','),Math.round(furthest));
  assert(turnNo===turn+1&&objs.every(o=>!objActive(o)),'Stuck turn '+id);
  assert(units.every(u=>Number.isFinite(u.x+u.y+u.vx+u.vy)),'Physics '+id);
  if(id==='duck')assert(swim&&leap,'Duck failed to swim or leap');
  if(id==='banana')assert(seen.has('miniBanana'),'Banana split');
  if(id==='hive')assert(seen.has('bee'),'Hive swarm');
  if(id==='volcano')assert(seen.has('lava'),'Volcanic rocks');
  if(id==='sheep')assert(furthest>600&&furthest<750,'Sheep detonation');
  if(['cow','glove','tornado'].includes(id))assert(Math.abs(units[1].x-(id==='glove'?545:750))>70,'Knockback '+id);
  if(id!=='tornado')assert(units[1].hp<100,'Damage '+id)
 }
 // Let the AI evaluate the whole stock, then exercise each of its plans.
 arena('magnet');teams[0].type='hard';
 for(const w of SPECIALS)teams[0].ammo[w.id]=1;
 units[3].x=545;
 aiPrep();while(ai.jobs.length)aiThink();
 const plans=ai.best;
 for(const w of SPECIALS){
  assert(plans[w.id],'Missing AI plan '+w.id);
  Object.assign(ai,{plan:plans[w.id],st:'act',t:0,cool:0});
  fired=locked=charging=false;phase='play';weapon='bazooka';objs=[];
  for(let i=0;i<350&&!fired;i++)aiUpdate();
  assert(fired&&!hasAmmo(w.id),'AI failed to use '+w.id)
 }
 console.log('12 AI plans fired');
 rule='lottery';
 assert(crateContents(.99).kind==='health','Lottery must only drop health');
 rule='fragile';
 assert(crateContents(.01).kind==='weapon'&&WBY[crateContents(.99).loot].special,'Fragile crates');
 rule='arsenal';
 for(kit of Object.keys(ARSENALS)){
  for(let i=0;i<50;i++){
   const {loot}=crateContents(.99);
   assert(TOOLS.includes(loot)||ARSENALS[kit].ammo[loot],'Crate outside arsenal '+kit)
  }
 }
 toMenu();opt.mode='lottery';opt.rounds=3;
 preset('Entraînement');topoKey='caverne';startGame();introLeft=0;countIn();nextTurn();
 assert(rule==='classic'&&opt.rounds===1,'Training should clear prior restrictions');
 assert(teams.every(t=>WEAPONS.every(w=>t.ammo[w.id]===Infinity)),'Unlimited training stock');
 category=0;openWeapons();
 const counters=[...document.querySelectorAll('#wpanel .wt em')];
 assert(counters.length===WEAPONS.length&&counters.every(el=>el.textContent==='∞'),'Training panel');
 document.querySelector('#wpanel [data-id="air"]').click();
 worldClick(W/2,600);
 const plane=objs.find(o=>o.type==='plane');
 assert(plane&&plane.drops.length===5,'Training air strike');
 while(plane.drops.length)updObj(plane);
 const bombs=objs.filter(o=>o.type==='bomb');
 assert(bombs.length===5&&bombs.every(o=>o.y>40&&!hitCircle(o.x,o.y,3)),'Bombs below cave ceiling');
 objs=[];nextTurn();openWeapons();
 document.querySelector('#wpanel [data-id="meteor"]').click();
 worldClick(W/2,600);
 const rock=objs.find(o=>o.type==='meteor');
 assert(rock&&rock.y>0&&!hitCircle(rock.x,rock.y,17),'Cave meteor');
 for(const w of WEAPONS){
  useAmmo(w.id);useAmmo(w.id);
  assert(teams[cur.team].ammo[w.id]===Infinity,'Training ammo depleted '+w.id)
 }
 toMenu();preset('Classique');opt.time=0;topoKey='caverne';startGame();
 assert(teams.every(t=>WEAPONS.every(w=>t.ammo[w.id]===(w.id==='air'?0:w.n))),'Training stock leaked into classic');
 console.log('Training inventory, cave air strike, meteor and return to classic passed');
 toMenu();preset('Entraînement');
 document.querySelector('.seg[data-o=rounds] [data-v="3"]').click();
 assert(!opt.training&&opt.rounds===3,'League kept unlimited training ammo');
 preset('Entraînement');
 document.querySelector('.seg[data-o=mode] [data-v="arsenal"]').click();
 assert(!opt.training&&opt.mode==='arsenal','Arsenal kept unlimited training ammo');
 toMenu();preset('Entraînement');startGame();introLeft=0;countIn();nextTurn();
 $('#banner').classList.remove('show');$('#hint').classList.remove('on');
 category=4;openWeapons();render()
}
main().catch(e=>{console.error(e);process.exitCode=1});
