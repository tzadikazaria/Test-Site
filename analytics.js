/* Tzadik Azaria — analytics (Google Analytics 4 + Microsoft Clarity).
   - Loaded only on published pages (draft pages do not include this file).
   - Nothing loads, and no cookies are set, until the visitor accepts.
   - Fill in the two IDs below. While both are empty this file does nothing and shows no notice. */
(()=>{
const CONFIG={
  ga4:'',      // e.g. 'G-XXXXXXXXXX'
  clarity:''   // e.g. 'abcdefghij'
};
if(!CONFIG.ga4&&!CONFIG.clarity)return;
const d=document,KEY='tz-consent-v1';
const dnt=navigator.doNotTrack==='1'||navigator.globalPrivacyControl===true;
if(dnt)return;                                  // respect Do Not Track / Global Privacy Control
let stored=null;try{stored=localStorage.getItem(KEY)}catch(e){}

/* ---------- loaders ---------- */
let loaded=false;
function load(){
  if(loaded)return;loaded=true;
  if(CONFIG.ga4){
    window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
    gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});
    gtag('js',new Date());gtag('config',CONFIG.ga4,{anonymize_ip:true,allow_google_signals:false,allow_ad_personalization_signals:false});
    const s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(CONFIG.ga4);d.head.appendChild(s);
  }
  if(CONFIG.clarity){
    (function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src='https://www.clarity.ms/tag/'+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)})(window,d,'clarity','script',CONFIG.clarity);
  }
  start();
}

/* ---------- events (each sent once per intended action) ---------- */
const sent=new Set();
function send(name,params,once){
  const k=once?name+JSON.stringify(params||{}):null;if(k){if(sent.has(k))return;sent.add(k)}
  try{if(window.gtag&&CONFIG.ga4)gtag('event',name,params||{})}catch(e){}
  try{if(window.clarity&&CONFIG.clarity)clarity('event',name)}catch(e){}
}
const slug=()=>(location.pathname.split('/').pop()||'index.html').replace('.html','')||'index';
function start(){
  const page=slug();
  // case study views: once per page load on the four project pages
  if(['campaign','marketplace','hatachana','sambusak','vinoguard'].includes(page))send('case_study_view',{project:page},true);

  d.addEventListener('click',e=>{
    const a=e.target.closest&&e.target.closest('a,button');if(!a)return;
    const href=a.getAttribute('href')||'';
    if(a.closest('.pj')&&a.tagName==='A'){send('project_card_click',{project:href.replace('.html','').split('#')[0],page});return}
    if(a.hasAttribute('download')||/\.pdf(\?|$)/i.test(href)){send('cv_download',{link_location:page});return}
    if(a.classList.contains('fullview')){send('full_image_open',{project:page,image:href.replace('assets/','').replace('.webp','')});return}
    if(href.startsWith('mailto:')){send('contact_click',{method:'email',link_location:page});return}
    if(/linkedin\.com/i.test(href)){send('linkedin_click',{link_location:page});return}
  },true);
  d.addEventListener('tz:zoom',e=>send('full_image_open',{project:page,image:e.detail&&e.detail.image}));
  d.addEventListener('tz:copy',e=>{if(e.detail&&e.detail.ok)send('contact_click',{method:'copy_email',link_location:page})});
  d.addEventListener('tz:hero',e=>send('hero_interaction',{action:e.detail.action},e.detail.action==='adjust'));

  // scroll depth: 25, 50, 75, 90 percent, each once per page load
  const marks=[25,50,75,90];let ticking=false;
  const check=()=>{ticking=false;const h=d.documentElement.scrollHeight-innerHeight;if(h<=0)return;const p=Math.round(scrollY/h*100);marks.forEach(m=>{if(p>=m&&!sent.has('sd'+m)){sent.add('sd'+m);send('scroll_depth',{percent:m,page})}})};
  addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(check)}},{passive:true});
}

/* ---------- consent notice ---------- */
function notice(){
  const n=d.createElement('div');n.className='analytics-note';n.setAttribute('role','region');n.setAttribute('aria-label','Analytics');
  n.innerHTML='<p>I use Google Analytics and Microsoft Clarity to see how the site is used. They only run if you accept.</p><div><button type="button" data-a="yes">Accept</button><button type="button" data-a="no">Decline</button></div>';
  n.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const yes=b.dataset.a==='yes';try{localStorage.setItem(KEY,yes?'granted':'denied')}catch(x){}n.remove();if(yes)load()});
  d.body.appendChild(n);
}
if(stored==='granted')load();
else if(stored!=='denied'){if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',notice);else notice()}
})();
