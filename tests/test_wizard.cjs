const vm=require('vm'), fs=require('fs'), assert=require('assert');
const code=fs.readFileSync('dist/site.js','utf8');
const node=()=>({hidden:false,disabled:false,textContent:'',className:'',value:'',children:[],handlers:{},attrs:{},classList:{toggle(){},remove(){}},addEventListener(e,cb){this.handlers[e]=cb},click(){this.handlers.click?.()},setAttribute(k,v){this.attrs[k]=v},removeAttribute(k){delete this.attrs[k]},focus(){},scrollIntoView(){},querySelector(){return node()},replaceChildren(){this.children=[];this.value=''},appendChild(e){this.children.push(e)},getBoundingClientRect(){return {top:110}}});
function fixture(type='mogelsanering',failure=false){
 const st=node(), roll=node(), tip=node(), back=node(),next=node(),submit=node(),head=node(),label=node(),progress=[node(),node(),node(),node()],steps=[node(),node(),node(),node()],f=node(),detail=node(),detailLabel=node(),msg=node(),hint=node(),summary=node(),edit=node();
 let data={fastighet:'',tidsram:'',forsakring:'Vet ej'};
 let payload,calls=0;const urgentContact=node();
 head.querySelector=()=>label;head.querySelectorAll=()=>progress;
 const sel={'.fs':st,'#f-roll':roll,'#roll-tip':tip,'.back':back,'.next':next,'.submit':submit,'.wizard-head':head,'button[type=submit]':submit,'input[name="skadedjur"]:checked':{getAttribute:()=>type},'.done':node(),'#f-detail':detail,'#detail-label':detailLabel,'#f-msg':msg,'#detail-hint':hint,'#summary-data':summary,'.summary-edit':edit,'#urgent-contact':urgentContact};
 f.querySelector=x=>sel[x]||node();f.querySelectorAll=q=>q==='.form-step'?steps:[];
 const ctx={document:{referrer:'',getElementById:()=>f,querySelector:()=>null,createElement:()=>node()},location:{hostname:'saneranu.se',pathname:'/',search:''},sessionStorage:{getItem:()=>null,setItem(){}},window:{innerHeight:900},FormData:class{forEach(cb){Object.entries(data).forEach(([k,v])=>cb(v,k))}},fetch:async(url,opts)=>{calls++;payload=JSON.parse(opts.body);return {ok:!failure}},URL,console};
 vm.runInNewContext(code,ctx);
 return {data,st,back,next,submit,label,steps,f,detail,detailLabel,hint,summary,edit,urgentContact,get payload(){return payload},get calls(){return calls}};
}
async function run(){
 const x=fixture();let {data,st,next,back,label,steps,f,detail,hint,summary,edit}=x;
 assert(label.textContent.startsWith('Steg 1 av 4'));assert(steps.slice(1).every(s=>s.hidden));
 next.click();assert(st.textContent.includes('när'));data.tidsram='Inom två veckor';next.click();assert.equal(st.textContent,'Välj vad det gäller.');
 data.skadedjur='mogelsanering';next.click();assert(label.textContent.startsWith('Steg 2 av 4'));
 data.postnummer='99999';next.click();assert(st.textContent.includes('Stockholms'));data.postnummer='118 20';next.click();assert(st.textContent.includes('fastighet'));data.fastighet='Lägenhet';next.click();assert(st.textContent.includes('roll'));data.roll='Hyresgäst';next.click();assert(label.textContent.startsWith('Steg 3 av 4'));assert(detail.children.some(n=>n.value==='Vind eller tak'));assert(hint.textContent.includes('yt'));
 next.click();assert(st.textContent.includes('10 tecken'));data.meddelande='Mögel på vind cirka tre kvadratmeter';data.problemplats='Vind eller tak';next.click();assert(label.textContent.startsWith('Steg 4 av 4'));assert(summary.textContent.includes('118 20'));
 back.click();assert(label.textContent.startsWith('Steg 3 av 4'));next.click();edit.click();assert(label.textContent.startsWith('Steg 1 av 4'));next.click();next.click();next.click();
 data.namn='TEST';data.telefon='abc123';data.samtycke='ja';f.handlers.submit({preventDefault(){}});assert(st.textContent.includes('telefonnumret'));assert.equal(x.calls,0);data.telefon='070 123 45 67';data.epost='bad';f.handlers.submit({preventDefault(){}});assert(st.textContent.includes('e-postadressen'));data.epost='';data.samtycke='';f.handlers.submit({preventDefault(){}});assert(st.textContent.includes('godkänna'));data.samtycke='ja';data.webbplats='bot';f.handlers.submit({preventDefault(){}});assert.equal(x.calls,0);data.webbplats='';f.handlers.submit({preventDefault(){}});f.handlers.submit({preventDefault(){}});assert.equal(x.calls,1);
 assert.equal(x.payload.postnummer,'11820');assert.equal(x.payload.skadedjur,'mogelsanering');assert(x.payload.meddelande.includes('Typ av problem: Vind eller tak'));assert(x.payload.meddelande.includes('Får skickas till: ett företag'));assert.deepEqual(Object.keys(x.payload).sort(),['skadedjur','bransch','akut','fastighet','postnummer','ort','namn','telefon','epost','webbplats','meddelande','domain','sida','kalla'].sort());
 await new Promise(r=>setImmediate(r));assert(f.innerHTML.includes('Din förfrågan är mottagen'));
 for(const [type,expected] of [['asbestsanering','Eternit, fasad eller tak'],['luktsanering','Rök eller nikotin'],['fuktutredning','Källare eller krypgrund'],['ovrigt','Lokal eller fastighet']]){
  const y=fixture(type);Object.assign(y.data,{skadedjur:type,postnummer:'11820',fastighet:'Lägenhet',roll:'Äger huset',tidsram:'Inom två veckor'});y.next.click();y.next.click();assert(y.detail.children.some(n=>n.value===expected));}
 const z=fixture('mogelsanering',true);Object.assign(z.data,{skadedjur:'mogelsanering',postnummer:'11820',fastighet:'Lägenhet',roll:'Äger huset',tidsram:'Inom två veckor',meddelande:'Fukt och mögel på vinden',namn:'Test',epost:'test@example.com',samtycke:'ja'});z.next.click();z.next.click();z.next.click();z.f.handlers.submit({preventDefault(){}});await new Promise(r=>setImmediate(r));assert(z.st.textContent.includes('Något gick fel'));assert(!z.submit.disabled);
 for(const type of ['mogelsanering','asbestsanering','luktsanering','fuktutredning','ovrigt']){
  for(const time of ['Akut','Inom två veckor','Inom en månad','Planerar längre fram']){
   const a=fixture(type);Object.assign(a.data,{skadedjur:type,postnummer:'11820',fastighet:'Lägenhet',roll:'Äger huset',meddelande:'Fiktivt test av aktuellt ärende',namn:'Test',telefon:'0700000000',samtycke:'ja',tidsram:time});
   a.next.click();a.next.click();a.next.click();assert(a.label.textContent.startsWith('Steg 4'));assert(a.summary.textContent.includes(time));assert.equal(a.urgentContact.hidden,time!=='Akut');
   a.data.tidsram='Akut';a.f.handlers.change();assert(a.summary.textContent.includes('Akut'));assert(!a.urgentContact.hidden);
   a.data.tidsram=time;a.f.handlers.change();assert(a.summary.textContent.includes(time));assert.equal(a.urgentContact.hidden,time!=='Akut');
   a.f.handlers.submit({preventDefault(){}});assert.equal(a.payload.skadedjur,type);assert.equal(a.payload.akut,time);assert.equal(a.payload.meddelande.startsWith('AKUT ÄRENDE'),time==='Akut');
   await new Promise(r=>setImmediate(r));assert.equal(a.f.innerHTML.includes('markerat som akut'),time==='Akut');
  }
 }
 console.log('PASS: 20 service/time combinations, switching urgency at summary, validation, navigation, consent, honeypot, duplicate blocking, unchanged webhook schema and failure recovery. Mock only.');
}
run().catch(e=>{console.error(e);process.exit(1)});
