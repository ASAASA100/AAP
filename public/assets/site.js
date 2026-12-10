/* AAP site v1.11 — shared behaviour. No cookies. Anonymous usage counts only (AAP-WEB-R08). */
const AAP_CONFIG={
  email:'info@ascendingaipartners.com',
  bookingUrl:'/book', /* redirects to Cal.com (render.yaml) */
  crmUrl:'https://enkwzrurcvqhzsplvvnt.supabase.co/rest/v1/aap_enquiries',
  eventsUrl:'https://enkwzrurcvqhzsplvvnt.supabase.co/rest/v1/aap_site_events', /* insert-only counts; no identifiers */
  crmKey:'sb_publishable_9ghwyNPw5C9Mc3q7fUQoaQ_37mBbbpa' /* public, insert-only via RLS */
};
(()=>{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
// mobile menu
const t=$('.menu-toggle'),m=$('.menu');if(t){t.onclick=()=>{const o=m.classList.toggle('open');t.setAttribute('aria-expanded',o)}}
// booking links
$$('[data-booking]').forEach(a=>{if(AAP_CONFIG.bookingUrl){a.href=AAP_CONFIG.bookingUrl;a.target='_blank';a.rel='noopener';a.hidden=false}else a.hidden=true});
// year
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
// reveal on scroll
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});$$('.reveal').forEach(e=>io.observe(e))}else $$('.reveal').forEach(e=>e.classList.add('in'));
// AAP-WEB-R08 usage counts: no cookie, no storage, no visitor id. Honours Do Not Track and Global Privacy Control.
const clean=(s,n,re)=>{s=String(s||'').replace(re,'').trim().slice(0,n);return s||null};
const optedOut=navigator.doNotTrack==='1'||window.doNotTrack==='1'||navigator.globalPrivacyControl===true||navigator.webdriver===true;
const qs=new URLSearchParams(location.search);
let refHost=null;try{const h=new URL(document.referrer).hostname;if(h&&h!==location.hostname)refHost=clean(h,100,/[^A-Za-z0-9.-]/g)}catch(e){}
const track=(event,label)=>{if(optedOut||!AAP_CONFIG.eventsUrl)return;
 try{fetch(AAP_CONFIG.eventsUrl,{method:'POST',keepalive:true,credentials:'omit',headers:{'apikey':AAP_CONFIG.crmKey,'Content-Type':'application/json','Prefer':'return=minimal'},
  body:JSON.stringify({event,path:clean(location.pathname,120,/[^A-Za-z0-9._\/-]/g)||'/',label:clean(label,60,/[^A-Za-z0-9 ._\/-]/g),ref_host:refHost,
   utm_source:clean(qs.get('utm_source'),60,/[^A-Za-z0-9 ._-]/g),utm_medium:clean(qs.get('utm_medium'),60,/[^A-Za-z0-9 ._-]/g),utm_campaign:clean(qs.get('utm_campaign'),80,/[^A-Za-z0-9 ._-]/g)})}).catch(()=>{})}catch(e){}};
track('page_view');
document.addEventListener('click',e=>{const a=e.target.closest('a,button');if(!a)return;
 if(a.matches('[data-booking]'))track('booking_click',a.textContent);
 else if(a.matches('[data-email]'))track('email_click');
 else if(a.matches('[data-offer]'))track('tool_open',a.dataset.offer);
 else if(a.matches('a[href="/contact.html"]'))track('cta_click',a.textContent)},true);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

// AI-native journey
const stages=[
 {n:'Explore',t:'Experiments without a system',s:'Pockets of AI use, mostly individual and unmeasured.',risk:'Shadow AI, unmanaged data exposure, no inventory of use.',move:'Create an AI inventory, an acceptable-use policy and a short list of priority workflows.',ev:'Inventory coverage; policy in place; first use cases prioritised by value and risk.'},
 {n:'Assist',t:'AI helps people prepare the work',s:'Approved tools support drafting, search and summarising.',risk:'Plausible errors relied on without checking; inconsistent quality.',move:'Train teams in verification and information handling; set review standards for material outputs.',ev:'Adoption, time saved on preparation, error rate found in review.'},
 {n:'Augment',t:'AI improves decisions and judgement',s:'People compare options and evidence with AI support, then decide.',risk:'Unclear accountability for AI-influenced decisions.',move:'Name business, system and data owners; define approval points and escalation routes.',ev:'Decision turnaround, rework, override and exception rates.'},
 {n:'Automate',t:'Bounded work runs through agreed rules',s:'Repeatable steps execute automatically with exception routing.',risk:'Automating broken processes; actions outside intended authority.',move:'Redesign the workflow first, then automate with permitted actions, stop conditions and monitoring.',ev:'Net capacity released, first-pass quality, incidents and time to resolve.'},
 {n:'AI-native',t:'The operating model is built around AI',s:'Workflows, roles, data and governance are designed together and improve continuously.',risk:'Value and control drift as models, data and teams change.',move:'Run AI as an operating capability: portfolio governance, evaluation, benefits tracking and capability building.',ev:'Realised value by workflow, control performance, capability maturity.'}];
const jr=$('#journey');if(jr){jr.innerHTML=stages.map((s,i)=>`<button class="stage" role="tab" aria-selected="${i===0}" data-i="${i}"><span class="sn">STAGE 0${i+1}</span><b>${s.n}</b><small>${s.s}</small></button>`).join('');
 const show=i=>{const s=stages[i];$$('#journey .stage').forEach(b=>b.setAttribute('aria-selected',+b.dataset.i===i));$('#stage-detail').innerHTML=`<div><div class="eyebrow">Stage 0${i+1} · ${s.n}</div><h3>${s.t}</h3><p>${s.s}</p></div><dl><dt>Typical risk</dt><dd>${s.risk}</dd><dt>The next move</dt><dd>${s.move}</dd><dt>Evidence of progress</dt><dd>${s.ev}</dd></dl>`};
 jr.onclick=e=>{const b=e.target.closest('.stage');if(b)show(+b.dataset.i)};show(0)}

// AIOS layers
const layers=[['Context','Your business, priorities, vocabulary and boundaries.','Company memory, role context and approved working instructions give the model your organisation’s frame of reference.'],['Data','Approved information, connected to the work.','Permission-aware retrieval, source records and data-quality checks, so answers trace back to evidence.'],['Intelligence','Evidence turned into useful analysis.','Source-linked briefs, options and drafts prepared for human judgement, not in place of it.'],['Automation','Bounded work moved through agreed steps.','Rules, approvals, exception routes and execution records for repeatable tasks.'],['Workspace','Tools composed around each role.','Role-specific workspaces and reusable capabilities your people actually use day to day.']];
const st=$('#stack');if(st){st.innerHTML=layers.map((l,i)=>`<button class="layer" data-l="${i}" aria-pressed="false"><b>${l[0]}</b><small>Layer 0${5-i}</small></button>`).reverse().join('')+`<button class="layer base" data-l="-1" aria-pressed="false">FOUNDATION MODEL(S) · swappable</button>`;
 const show=i=>{$$('#stack .layer').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.l===i));$('#layer-info').innerHTML=i<0?'<div class="eyebrow">The base</div><h3>Foundation models</h3><p>Language, reasoning and generation. Capable, but they can produce plausible errors and know nothing about your business. Choose the model on merit and keep it replaceable.</p>':`<div class="eyebrow">Layer 0${i+1}</div><h3>${layers[i][0]}</h3><p><b>${layers[i][1]}</b></p><p>${layers[i][2]}</p>`};
 st.onclick=e=>{const b=e.target.closest('.layer');if(b)show(+b.dataset.l)};show(0)}

// workflow tabs
const outcomes=[
 {id:'capacity',name:'People & productivity',title:'Release capacity for higher-value work.',today:'Teams spend too much time searching, preparing, chasing and repeating the same administration.',steps:['Assist: gather relevant information and prepare a first draft.','Automate: route repeatable work through agreed rules.','Augment: give people the evidence and time to apply judgement.'],artifact:'Team capacity & work-redesign brief',issue:'Repeated preparation absorbs time intended for analysis.',evidence:'Work samples · effort baseline · handoff map',decision:'Team leader agrees the redesigned process and where capacity goes.',human:'The team validates quality and owns the new way of working.',measure:'Net capacity released · rework · adoption'},
 {id:'service',name:'Customer experience',title:'Make service more informed and more dependable.',today:'People reconstruct customer context and chase documents before they can resolve an issue.',steps:['Assist: assemble the case history and relevant knowledge.','Automate: identify missing information and route the case.','Augment: prepare a response and evidence for the service owner.'],artifact:'Customer resolution & service brief',issue:'The customer has repeated information across two teams.',evidence:'Case record · correspondence · approved service policy',decision:'Service owner confirms the resolution and customer response.',human:'Sensitive and exceptional decisions follow the agreed escalation path.',measure:'Resolution time · repeat contacts · service quality'},
 {id:'operations',name:'Operations',title:'Keep work moving across teams and partners.',today:'Incomplete requests and scattered status updates create delays, avoidable handoffs and repeated checking.',steps:['Assist: assemble order, supplier and operational evidence.','Automate: check completeness and surface exceptions.','Augment: help process owners resolve blockers and coordinate action.'],artifact:'Operational exception & handoff view',issue:'A supplier confirmation is missing before the next handoff.',evidence:'Order status · supplier update · agreed service milestones',decision:'Operations owner confirms the recovery action and accountable team.',human:'Changes to commitments require authorised review.',measure:'Cycle time · exception age · handoff quality'},
 {id:'finance',name:'Finance',title:'Give Finance more room to think.',today:'Finance teams chase information, reconcile records and rebuild reporting packs before they can explain performance.',steps:['Assist: collect source records and prepare an evidence pack.','Automate: apply agreed checks and route mismatches.','Augment: support analysis, exception resolution and business partnering.'],artifact:'Finance exception & decision brief',issue:'Manual preparation delays a management review.',evidence:'Approved actuals · reconciliations · driver analysis',decision:'Finance owner validates the evidence and approves the narrative.',human:'Financial approvals and accounting judgements remain explicit.',measure:'Preparation time · rework · decision turnaround'},
 {id:'leadership',name:'Leadership & change',title:'Move from fragmented updates to clear decisions.',today:'Leaders receive reports from many sources while decisions, dependencies and benefits remain disconnected.',steps:['Assist: consolidate progress, risks and decision evidence.','Automate: identify overdue actions and missing ownership.','Augment: prepare options and implications for leadership review.'],artifact:'Executive decision & delivery brief',issue:'A milestone depends on an unresolved cross-team decision.',evidence:'Delivery plan · decision register · benefit baseline',decision:'Executive sponsor chooses an option and confirms accountability.',human:'Leaders own priorities and trade-offs.',measure:'Decision lead time · action closure · realised benefits'}];
const tb=$('#outcome-tabs');if(tb){tb.innerHTML=outcomes.map((w,i)=>`<button data-id="${w.id}" aria-pressed="${i===0}">${w.name}</button>`).join('');
 const show=id=>{const w=outcomes.find(x=>x.id===id);$$('#outcome-tabs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.id===id));$('#outcome-flow').innerHTML=`<div><div class="eyebrow">${w.name}</div><h3 style="font-size:28px">${w.title}</h3><p style="color:var(--muted)">${w.today}</p><ol>${w.steps.map(s=>`<li>${s}</li>`).join('')}</ol><p class="metric"><b>Measure:</b> ${w.measure}</p></div><div class="side"><div class="eyebrow" style="color:var(--muted)">Example work product</div><div class="sample"><h3>${w.artifact}</h3><dl><dt>What needs attention</dt><dd>${w.issue}</dd><dt>Evidence</dt><dd>${w.evidence}</dd><dt>Human decision</dt><dd>${w.decision}</dd></dl><div class="stamp">${w.human}</div></div></div>`};
 tb.onclick=e=>{const b=e.target.closest('button');if(b)show(b.dataset.id)};show('capacity')}

// capacity calculator
const cf=['people','hours','reduction','review'];if($('#people')){const nf=new Intl.NumberFormat('en-IE',{maximumFractionDigits:1});
 const calc=()=>{const els=cf.map(id=>document.getElementById(id));if(els.some(x=>x.value===''||!x.checkValidity())){$('#capacity').textContent='—';$('#formula').textContent='Enter valid values within the allowed ranges.';return}const [p,h,r,v]=els.map(x=>+x.value);$('#capacity').textContent=nf.format(p*h*r/100-v);$('#formula').textContent=`${nf.format(p*h)} baseline hours × ${nf.format(r)}% reduction − ${nf.format(v)} added review hours.`};
 cf.forEach(id=>document.getElementById(id).addEventListener('input',calc));calc()}

// contact form: save to CRM (Supabase, insert-only), then deliver by email (FormSubmit)
const f=$('#contact-form');if(f){f.addEventListener('focusin',()=>track('form_start'),{once:true});f.action='https://formsubmit.co/'+AAP_CONFIG.email;
 if(location.search.includes('sent=1'))$('#sent').hidden=false;
 const next=f.querySelector('[name=_next]');if(next)next.value=location.origin+location.pathname+'?sent=1#form';
 let sending=false;
 f.addEventListener('submit',async ev=>{if(sending)return;ev.preventDefault();
  const pr=[...f.querySelectorAll('[name=interest]:checked')].map(i=>i.value);f.querySelector('[name=Interests]').value=pr.join(', ')||'Not specified';
  if(f.querySelector('[name=_honey]').value){return}
  const v=n=>(f.querySelector('[name='+n+']')||{}).value?.trim()||null;
  const btn=f.querySelector('button[type=submit]');btn.disabled=true;btn.textContent='Sending…';
  try{const c=new AbortController();setTimeout(()=>c.abort(),4000);
   await fetch(AAP_CONFIG.crmUrl,{method:'POST',signal:c.signal,keepalive:true,headers:{'apikey':AAP_CONFIG.crmKey,'Content-Type':'application/json','Prefer':'return=minimal'},
    body:JSON.stringify({name:v('name'),email:v('email'),organisation:v('organisation'),role:v('role'),interests:pr.join(', ')||null,message:v('message')})})}catch(e){/* email delivery still proceeds */}
  track('enquiry_submit',pr[0]);
  sending=true;f.submit()})}
$$('[data-email]').forEach(a=>{a.href='mailto:'+AAP_CONFIG.email;if(!a.textContent.trim())a.textContent=AAP_CONFIG.email});
})();
