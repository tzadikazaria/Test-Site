/* Tzadik Azaria — V9.2. Menu, header, reveal, hero (stickers + vector path), lightbox, copy email. */
(()=>{const d=document,root=d.documentElement;root.classList.add('js');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---- mobile menu ---- */
const menuButton=d.querySelector('.menu-toggle'),nav=d.querySelector('.nav');
const setBtn=()=>{if(menuButton)menuButton.textContent=menuButton.getAttribute('aria-expanded')==='true'?'Close':'Menu'};
function closeMenu(){nav?.classList.remove('is-open');menuButton?.setAttribute('aria-expanded','false');setBtn();d.body.classList.remove('menu-open')}
menuButton?.addEventListener('click',()=>{const open=menuButton.getAttribute('aria-expanded')!=='true';menuButton.setAttribute('aria-expanded',String(open));setBtn();nav.classList.toggle('is-open',open);d.body.classList.toggle('menu-open',open)});
nav?.querySelectorAll('a').forEach(a=>a.addEventListener('click',closeMenu));
d.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav?.classList.contains('is-open')){closeMenu();menuButton.focus()}});

/* ---- scroll reveal (content is visible without JS) ---- */
const rv=d.querySelectorAll('.rv');
if('IntersectionObserver' in window&&!reduce){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});rv.forEach(el=>io.observe(el))}else rv.forEach(el=>el.classList.add('in'));

/* ---- hero: bézier path. The large middle anchor sets weight (up/down) and width (left/right) of "point of view." ---- */
const hero=d.getElementById('hero'),svg=hero?.querySelector('.vec');
if(hero&&svg){
 const NS='http://www.w3.org/2000/svg',path=svg.querySelector('.vp'),hl=svg.querySelector('.vh'),g=svg.querySelector('.vpts');
 const P={a0:[.02,.48],c0:[.17,1],c1a:[.34,1.02],a1:[.5,.76],c1b:[.66,.5],c2:[.83,.44],a2:[.98,.78]};
 const kind={a0:'a',a1:'a',a2:'a'},follow={a0:['c0'],a1:['c1a','c1b'],a2:['c2']};
 const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
 let W=0,H=0;const px=k=>[P[k][0]*W,P[k][1]*H];const els={},hits={};
 const selEl=hero.querySelector('.sel'),dimEl=hero.querySelector('.dim');
 const label=()=>{const wt=Math.round(900-600*clamp((P.a1[1]-.1)/.9,0,1)),st=Math.round(78+24*clamp((P.a1[0]-.25)/.5,0,1));return[wt,st]};
 function type(){if(!selEl)return;const[wt,st]=label();selEl.style.fontWeight=wt;selEl.style.fontStretch=st+'%';
  if(dimEl)dimEl.textContent=`Saira · wght ${wt} · wdth ${st}`;
  const key=hits.a1;if(key){key.setAttribute('aria-valuenow',wt);key.setAttribute('aria-valuetext',`weight ${wt}, width ${st}`)}}
 const ev=action=>d.dispatchEvent(new CustomEvent('tz:hero',{detail:{action}}));
 const P0=JSON.parse(JSON.stringify(P)),rst=d.createElement('button');rst.type='button';rst.className='hero-reset';rst.textContent='Reset';rst.hidden=true;rst.setAttribute('aria-label','Reset headline type to its original weight and width');
 const hint=hero.querySelector('.hint');if(hint)hint.appendChild(rst);
 rst.addEventListener('click',()=>{Object.keys(P0).forEach(k=>{P[k]=[...P0[k]]});draw();rst.hidden=true;ev('reset')});
 function move(k,nx,ny){rst.hidden=false;const dx=nx-P[k][0],dy=ny-P[k][1];P[k]=[nx,ny];(follow[k]||[]).forEach(h=>{P[h]=[P[h][0]+dx,P[h][1]+dy]});draw()}
 Object.keys(P).forEach(k=>{const isA=kind[k]==='a';
  const shape=d.createElementNS(NS,isA?'rect':'circle');shape.setAttribute('class',isA?'a':'c');
  if(isA){const z=k==='a1'?13:10;shape.setAttribute('width',z);shape.setAttribute('height',z);shape.setAttribute('rx',1.5);if(k==='a1')shape.classList.add('key')}else shape.setAttribute('r',4.5);
  const hit=d.createElementNS(NS,'circle');hit.setAttribute('class','hit');hit.setAttribute('r',22);
  g.appendChild(shape);g.appendChild(hit);els[k]=shape;hits[k]=hit;
  let id=null;
  hit.addEventListener('pointerdown',e=>{id=e.pointerId;ev('start');hit.setPointerCapture(id);hit.classList.add('on');e.preventDefault()});
  hit.addEventListener('pointermove',e=>{if(e.pointerId!==id)return;const r=svg.getBoundingClientRect();move(k,clamp((e.clientX-r.left)/W,-.04,1.04),clamp((e.clientY-r.top)/H,-.5,1.5))});
  const end=e=>{if(e.pointerId!==id)return;id=null;hit.classList.remove('on');ev('adjust')};hit.addEventListener('pointerup',end);hit.addEventListener('pointercancel',end);
  if(k==='a1'){ // keyboard: arrows adjust weight (up/down) and width (left/right)
   hit.setAttribute('tabindex','0');hit.setAttribute('role','slider');hit.setAttribute('aria-label','Headline weight and width. Arrow keys adjust it.');
   hit.setAttribute('aria-valuemin','300');hit.setAttribute('aria-valuemax','900');
   hit.addEventListener('focus',()=>shape.classList.add('kf'));hit.addEventListener('blur',()=>shape.classList.remove('kf'));
   hit.addEventListener('keydown',e=>{const st=.05;let[x,y]=P.a1;
    if(e.key==='ArrowUp')y-=st;else if(e.key==='ArrowDown')y+=st;else if(e.key==='ArrowLeft')x-=st;else if(e.key==='ArrowRight')x+=st;else return;
    e.preventDefault();move('a1',clamp(x,.25,.75),clamp(y,.1,1));ev('adjust')})
  }else{hit.setAttribute('aria-hidden','true')}
 });
 function draw(){type();
  const f=k=>px(k).map(v=>v.toFixed(1)).join(' ');
  path.setAttribute('d',`M${f('a0')} C${f('c0')} ${f('c1a')} ${f('a1')} C${f('c1b')} ${f('c2')} ${f('a2')}`);
  hl.setAttribute('d',`M${f('a0')} L${f('c0')} M${f('a1')} L${f('c1a')} M${f('a1')} L${f('c1b')} M${f('a2')} L${f('c2')}`);
  Object.keys(P).forEach(k=>{const[x,y]=px(k),c=els[k],h=hits[k];h.setAttribute('cx',x.toFixed(1));h.setAttribute('cy',y.toFixed(1));
   if(kind[k]==='a'){const z=k==='a1'?6.5:5;c.setAttribute('x',(x-z).toFixed(1));c.setAttribute('y',(y-z).toFixed(1))}else{c.setAttribute('cx',x.toFixed(1));c.setAttribute('cy',y.toFixed(1))}});}
 function layout(){const r=svg.getBoundingClientRect();W=r.width;H=r.height;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);draw()}
 layout();addEventListener('resize',layout);if(d.fonts?.ready)d.fonts.ready.then(layout);
}

/* ---- header state ---- */
const h=d.getElementById('siteheader');if(h){const on=()=>h.classList.toggle('s',scrollY>20);on();addEventListener('scroll',on,{passive:true})}

/* ---- copy email ---- */
d.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{
 const t=b.dataset.copy,o=b.textContent;let ok=false;
 try{await navigator.clipboard.writeText(t);ok=true}catch(e){
  try{const ta=d.createElement('textarea');ta.value=t;ta.setAttribute('readonly','');ta.style.cssText='position:fixed;opacity:0;top:0;left:0';d.body.appendChild(ta);ta.select();ok=d.execCommand('copy');ta.remove();b.focus()}catch(x){ok=false}}
 if(ok){b.textContent='Copied';b.classList.add('done')}
 else{const r=d.createRange();const l=b.parentElement.querySelector('a');r.selectNodeContents(l);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Press Ctrl/Cmd+C'}
 d.dispatchEvent(new CustomEvent('tz:copy',{detail:{ok}}));
 setTimeout(()=>{b.textContent=o;b.classList.remove('done')},ok?1800:3000)}));
})();

/* ---- V9.24 custom cursor: a small grainy ink dot that stretches into a short tapered, dusty brush trail while the pointer moves and settles back to a dot when it stops. Canvas, fine pointers only, never on touch or reduced motion. ---- */
(()=>{const d=document,root=d.documentElement;
if(!matchMedia('(hover:hover) and (pointer:fine)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
const cv=d.createElement('canvas');cv.className='tbrush';cv.setAttribute('aria-hidden','true');
const lab=d.createElement('span');lab.className='tbrush-l';lab.setAttribute('aria-hidden','true');
d.body.appendChild(cv);d.body.appendChild(lab);root.classList.add('has-cursor');
const ctx=cv.getContext('2d');
const LIFE=340,R0=5,INK=[20,20,21],PAPER=[242,242,240],ACC=[242,194,48];
let W=0,H=0,dpr=1,pts=[],on=false,raf=0,first=true,st=0,last=null,lt=0;
let tx=0,ty=0,hx=0,hy=0,spd=0,sc=1,tsc=1,col=INK.slice(),tcol=INK,label='',down=false,seed=Math.random()*9;
const resize=()=>{dpr=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);cv.style.width=W+'px';cv.style.height=H+'px';ctx.setTransform(dpr,0,0,dpr,0,0)};
resize();addEventListener('resize',resize,{passive:true});
const g=()=>Math.random()+Math.random()+Math.random()-1.5;
const bgOf=t=>{let e=t,n=0;while(e&&e!==root&&n<9){const m=getComputedStyle(e).backgroundColor.match(/[\d.]+/g);if(m&&(m.length<4||+m[3]>.5))return m.map(Number);e=e.parentElement;n++}return [245,245,240]};
const grain=(x,y,r,k)=>{for(let i=0;i<k;i++){const a=Math.random()*6.2832,dd=r*(.7+Math.abs(g())*.55);const s=.8+Math.random()*.9;ctx.fillRect(x+Math.cos(a)*dd,y+Math.sin(a)*dd,s,s)}};
const paint=now=>{
 ctx.clearRect(0,0,W,H);if(!on)return;
 ctx.fillStyle=`rgb(${col[0]|0},${col[1]|0},${col[2]|0})`;
 const Rh=R0*sc,Rt=R0*Math.min(sc,1.2);
 // smooth tail: solid circles along the recent path, tapering to nothing
 const path=pts.concat([{x:hx,y:hy,t:now}]);
 for(let i=path.length-1;i>0;i--){const p=path[i],q=path[i-1],dx=p.x-q.x,dy=p.y-q.y,dist=Math.hypot(dx,dy);if(dist<.05)continue;
  const n=Math.max(1,Math.ceil(dist/1.2));
  for(let s=0;s<n;s++){const f=s/n,x=p.x-dx*f,y=p.y-dy*f,a=(now-(p.t-(p.t-q.t)*f))/LIFE;if(a>=1)continue;
   const r=Rt*Math.pow(1-a,.85);if(r<.4)continue;
   ctx.beginPath();ctx.arc(x,y,r,0,6.2832);ctx.fill()}}
 // head: a perfect circle
 ctx.beginPath();ctx.arc(hx,hy,Rh,0,6.2832);ctx.fill();
 lab.style.transform=`translate3d(${(hx+Rh+10).toFixed(1)}px,${(hy+Rh+8).toFixed(1)}px,0)`};
const tick=now=>{
 const dt=Math.min(40,now-(lt||now));lt=now;
 const ox=hx,oy=hy,k=1-Math.pow(.6,dt/16.7);hx+=(tx-hx)*k;hy+=(ty-hy)*k;
 
 if(!last||Math.hypot(hx-last.x,hy-last.y)>.6){last={x:hx,y:hy,t:now};pts.push(last)}
 while(pts.length&&now-pts[0].t>LIFE)pts.shift();
 sc+=(tsc-sc)*.18;for(let i=0;i<3;i++)col[i]+=(tcol[i]-col[i])*.2;
 paint(now);
 const moving=Math.abs(tx-hx)>.12||Math.abs(ty-hy)>.12,alive=pts.length>0&&now-pts[pts.length-1].t<LIFE,settling=Math.abs(tsc-sc)>.01||tcol.some((c,i)=>Math.abs(c-col[i])>1);
 if(on&&(moving||alive||settling)){raf=requestAnimationFrame(tick)}else{raf=0;lt=0;pts.length=0;last=null;spd=0;paint(now)}};
const kick=()=>{if(!raf){lt=0;raf=requestAnimationFrame(tick)}};
const show=v=>{if(v===on)return;on=v;if(!v){pts.length=0;last=null;ctx.clearRect(0,0,W,H);lab.classList.remove('on')}else{hx=tx;hy=ty;pts.length=0;last=null}};
let lastT=null,yel=false,lum_=1;
const read=t=>{
 if(!(t instanceof Element)||d.querySelector('dialog[open]')||root.classList.contains('lb-open')||getComputedStyle(t).cursor!=='none'){show(false);lastT=null;return}
 show(true);
 const pj=!!t.closest('.pj'),zm=!pj&&!!t.closest('.zm'),lk=!pj&&!zm&&!!t.closest('a,button,summary,label,[role=button]');
 const l=pj?'View':zm?'Zoom':'';if(l!==label){label=l;lab.textContent=l;lab.classList.toggle('on',!!l)}
 const hov=pj||zm||lk;
 if(t!==lastT){lastT=t;const bg=bgOf(t);lum_=(.2126*bg[0]+.7152*bg[1]+.0722*bg[2])/255;yel=Math.abs(bg[0]-242)<34&&Math.abs(bg[1]-194)<34&&bg[2]<110}
 const inv=hov&&!yel;
 cv.style.mixBlendMode=inv?'difference':'normal';
 tcol=inv?PAPER:yel?INK:lum_<.42?PAPER:INK;
 tsc=hov?(yel?2.2:(pj||zm)?3.8:3.1):1;if(down)tsc*=.8;
 kick()};
addEventListener('pointermove',e=>{
 if(e.pointerType&&e.pointerType!=='mouse'){show(false);return}
 const was=on;tx=e.clientX;ty=e.clientY;read(e.target);
 if(on){if(first||!was){hx=tx;hy=ty;first=false}kick()}},{passive:true});
// wheel/trackpad scrolling fires no pointermove: re-read what is under the pointer once scrolling settles
addEventListener('scroll',()=>{clearTimeout(st);st=setTimeout(()=>{if(!first){lastT=null;read(d.elementFromPoint(tx,ty))}},90)},{passive:true});
addEventListener('pointerdown',()=>{down=true;tsc*=.8;kick()});
addEventListener('pointerup',()=>{down=false;tsc=tsc/.8;kick()});
root.addEventListener('mouseleave',()=>show(false));
d.addEventListener('visibilitychange',()=>show(false));
addEventListener('pagehide',()=>{cancelAnimationFrame(raf);raf=0;show(false)});
addEventListener('pageshow',e=>{if(e.persisted){first=true;show(false)}});
})();

/* ---- V9.24 page transitions: the next page rises from the bottom (native View Transitions where available, JS fallback elsewhere) and calm section reveals on case studies ---- */
(()=>{const d=document,root=d.documentElement;
if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
const native='CSSViewTransitionRule' in window;
addEventListener('pageshow',()=>root.classList.remove('pt-out'));
// back/forward stay instant, so scroll restoration behaves normally
const skip=e=>{try{const t=e.activation?e.activation.navigationType:(navigation.activation&&navigation.activation.navigationType);if(e.viewTransition&&t==='traverse')e.viewTransition.skipTransition()}catch(x){}};
addEventListener('pageswap',skip);addEventListener('pagereveal',skip);
if(!native)d.addEventListener('click',e=>{
 if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
 const a=e.target instanceof Element&&e.target.closest('a[href]');
 if(!a||a.target||a.hasAttribute('download'))return;
 let u;try{u=new URL(a.href,location.href)}catch(x){return}
 if(u.origin!==location.origin||!(/\.html$/.test(u.pathname)||/\/$/.test(u.pathname)))return;
 if(u.pathname===location.pathname&&u.search===location.search)return;
 e.preventDefault();root.classList.add('pt-out');try{sessionStorage.setItem('tz-pt','1')}catch(x){}setTimeout(()=>{location.href=u.href},250)});
// reveal: only text blocks and image groups that start below the fold, once, with opacity and a few pixels of movement
const els=[...d.querySelectorAll('.rz')];
if('IntersectionObserver' in window&&els.length){
 const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{rootMargin:'0px 0px -6% 0px'});
 els.forEach(el=>{if(el.getBoundingClientRect().top>innerHeight*.92){el.classList.add('rz-h');io.observe(el)}})}
})();

/* ---- V9.18 home scroll response: only the hero headline drifts and softens; nothing else moves on scroll. ---- */
(()=>{const d=document;if(!d.body.classList.contains('home')||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
const hero=d.querySelector('.hero2-in');if(!hero)return;let t=false,last=-1;const vh=innerHeight;
const run=()=>{t=false;const v=Math.min(1,scrollY/(vh*.8));if(Math.abs(v-last)<.004)return;last=v;hero.style.setProperty('--hp',v.toFixed(3))};
addEventListener('scroll',()=>{if(!t){t=true;requestAnimationFrame(run)}},{passive:true});run()})();

/* ---- V9.22 lightbox: a quiet, full-size viewer for case-study images (click, Esc, arrows). No hover zoom. ---- */
(()=>{const d=document;const btns=[...d.querySelectorAll('.zm')];if(!btns.length)return;
let box,im,cap,cnt,i=0,from=null;
const build=()=>{box=d.createElement('div');box.className='lb';box.hidden=true;box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-label','Image viewer');
box.innerHTML='<button type="button" class="lb-x" aria-label="Close image viewer">Close</button><div class="lb-st"><img alt=""></div><p class="lb-c"></p><button type="button" class="lb-n prev" aria-label="Previous image">←</button><button type="button" class="lb-n next" aria-label="Next image">→</button>';
d.body.appendChild(box);im=box.querySelector('img');cap=box.querySelector('.lb-c');
box.addEventListener('click',e=>{if(e.target.closest('.lb-x')||e.target===box||e.target.closest('.lb-st')&&e.target!==im)return close();if(e.target.closest('.prev'))return go(-1);if(e.target.closest('.next'))return go(1);if(e.target===im)close()})};
const show=n=>{i=(n+btns.length)%btns.length;const b=btns[i];const src=b.dataset.full;const a=b.querySelector('img');im.src=src;im.alt=a?a.alt:'';
const fc=b.parentElement.querySelector('figcaption');cap.textContent=(fc?fc.textContent+'  ·  ':'')+(i+1)+' / '+btns.length;
box.classList.toggle('single',btns.length<2)};
const go=s=>show(i+s);
const open=b=>{if(!box)build();from=b;show(btns.indexOf(b));box.hidden=false;d.documentElement.classList.add('lb-open');box.querySelector('.lb-x').focus();
d.dispatchEvent(new CustomEvent('tz:zoom',{detail:{image:b.dataset.full.replace('assets/','').replace('.webp','')}}))};
const close=()=>{if(!box||box.hidden)return;box.hidden=true;d.documentElement.classList.remove('lb-open');im.removeAttribute('src');if(from)from.focus()};
btns.forEach(b=>b.addEventListener('click',()=>open(b)));
d.addEventListener('keydown',e=>{if(!box||box.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft')go(-1);else if(e.key==='ArrowRight')go(1);
else if(e.key==='Tab'){const f=[...box.querySelectorAll('button')].filter(x=>x.offsetParent!==null);const k=f.indexOf(d.activeElement);e.preventDefault();f[(k+(e.shiftKey?-1:1)+f.length)%f.length].focus()}})})();

/* V9.34 hero: portrait, tags and badge drift with the pointer (fine pointers, not for reduced motion) */
(()=>{const st=document.querySelector('.stage'),hero=document.getElementById('hero');
if(!st||!hero||!matchMedia('(hover:hover) and (pointer:fine)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
let tx=0,ty=0,x=0,y=0,raf=0;
const tick=()=>{x+=(tx-x)*.08;y+=(ty-y)*.08;st.style.setProperty('--mx',x.toFixed(3));st.style.setProperty('--my',y.toFixed(3));
 raf=(Math.abs(tx-x)>.002||Math.abs(ty-y)>.002)?requestAnimationFrame(tick):0};
hero.addEventListener('pointermove',e=>{const r=hero.getBoundingClientRect();tx=((e.clientX-r.left)/r.width-.5)*2;ty=((e.clientY-r.top)/r.height-.5)*2;if(!raf)raf=requestAnimationFrame(tick)});
hero.addEventListener('pointerleave',()=>{tx=0;ty=0;if(!raf)raf=requestAnimationFrame(tick)});
})();
