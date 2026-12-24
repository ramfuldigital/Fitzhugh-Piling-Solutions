'use strict';
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)];
const nav=$('nav'),menu=$('.menu'),drop=$('.drop');
function toggle(open=false){
  nav.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
  if(!open)drop.open=false;
}
menu.onclick=()=>toggle(!nav.classList.contains('open'));
document.addEventListener('click',e=>{
  if(!e.target.closest('nav,.menu'))toggle();
  if(!e.target.closest('.model'))hideNote();
});
const note=$('#note'),pins=all('.pin');
function hideNote(){
  if(note)note.hidden=true;
  pins.forEach(pin=>pin.setAttribute('aria-expanded','false'));
}
pins.forEach((pin,i)=>pin.onclick=()=>{
  const shown=pin.getAttribute('aria-expanded')==='true';
  hideNote();if(shown)return;
  pin.setAttribute('aria-expanded','true');
  note.querySelector('b').textContent=pin.getAttribute('aria-label');
  note.querySelector('p').textContent=pin.dataset.info;
  note.classList.toggle('high',i>0);
  note.hidden=false;
  note.querySelector('button').onclick=()=>{hideNote();pin.focus()};
  note.querySelector('button').focus({preventScroll:true});
});
const photo=$('#photo'),tiles=all('.tile');
let current=0;
function showPhoto(i){
  current=(i+tiles.length)%tiles.length;
  const t=tiles[current],im=t.querySelector('img');
  $('#photo img').src=im.src;$('#photo img').alt=im.alt;
  $('#photo span').textContent=(current+1)+' / '+tiles.length+'  ·  '+t.dataset.title;
  if(!photo.open)photo.showModal();
}
tiles.forEach((el,i)=>el.onclick=()=>showPhoto(i));
all('#photo div button').forEach((btn,i)=>btn.onclick=()=>showPhoto(current+(i?1:-1)));
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){if(note&&!note.hidden)note.querySelector('button').click();if(nav.classList.contains('open'))menu.focus();toggle()}
  if(photo.open&&['ArrowRight','ArrowLeft'].includes(e.key))showPhoto(current+(e.key==='ArrowRight'?1:-1));
});
all('dialog').forEach(d=>{
  d.querySelector('.close').onclick=()=>d.close();
  d.onclick=e=>{
    if(e.target!==d)return;
    const r=d.getBoundingClientRect();
    if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close();
  };
});
const modal=$('#quote'),form=$('#brief'),body=$('.qbody'),next=$('#next');
const types=['House extension','Restricted access','New build','Underpinning','Garage or conservatory','Builder enquiry','Commercial tender','Area enquiry','Other / unsure'];
const fields={type:'Project',place:'Site location',access:'Access',route:'Route details',deadline:'Return date',notes:'Details',name:'Name',phone:'Phone'};
const {email:mail,whatsapp}=form.dataset;
let step=0,data={},message='';
const select=(name,label,items)=>'<label>'+label+'<select name="'+name+'">'+items.map(s=>'<option>'+s+'</option>').join('')+'</select></label>';
function draw(){
  $('#steps').textContent='Step '+(step+1)+' of 3';
  $('#back').hidden=step===0;
  next.hidden=step===2;
  next.textContent=step===0?'Continue →':'Review enquiry →';
  const tender=['Commercial tender','Builder enquiry'].includes(data.type);
  const title=['What are you planning?',tender?'Tell us about the job.':'Tell us about the site.','Review your enquiry.'][step];
  body.innerHTML='<h2 tabindex="-1" id="qtitle">'+title+'</h2>'+[
    select('type','Project type',types)+'<label>Site postcode or town<input name="place" required maxlength="72" autocomplete="postal-code" placeholder="e.g. Derby or DE72"></label><p>We cover the East Midlands from our base in Ockbrook. We’ll confirm availability for your address.</p>',
    (tender?'<label>Quote needed by (optional)<input type="date" name="deadline"></label>':select('access','How can we get to the work area?',['Not sure yet',...(data.route?['Restricted route (see details)']:[]),'Driveway or open plot','Narrow side entrance','Through the house','Shared or limited access']))+
    '<label>Project notes (optional)<textarea name="notes" maxlength="500" placeholder="'+(tender?'Scope, site programme or drawing references':'What are you building? Do you have drawings?')+'"></textarea></label><label>Your name<input name="name" required maxlength="72" autocomplete="name"></label><label>Phone (optional)<input type="tel" maxlength="25" name="phone" autocomplete="tel"></label><p>Choose WhatsApp or email on the next screen.</p>',
    `<pre></pre>
     <p>Choose how to send your enquiry. Add any photos or drawings in the app, then press send.</p>
     <div class="send-options">
       <a class="btn wa" target="_blank" rel="noopener noreferrer" id="send-wa">
         <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3.8 16.8A9.6 9.6 0 1 1 7 20.3L2 22z"/><path d="M8 7.2q-2.3 2.3 2.3 6.7t6.6 1.9l.3-1.3-3.2-1.4-1 1q-2-1-3.2-3.1l1.1-1.2L9.4 7z" fill="currentColor" stroke-width=".7"/></svg>
         Open WhatsApp</a>
       <a class="btn black" id="send-mail">
         <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m3 6 9 7 9-7"/></svg>
         Open email app</a>
     </div>
     <details class="fallback"><summary>Prefer to copy the message?</summary>
       <p>Email <a href="mailto:${mail}">${mail}</a> or WhatsApp <a href="${whatsapp}" target="_blank" rel="noopener noreferrer">${$('.tel').textContent.trim()}</a>.</p>
       <button class="copy" type="button">Copy brief</button>
     </details>`
  ][step];
  for(const el of form.elements)if(el.name&&data[el.name])el.value=data[el.name];
  if(step===2){
    message='Hello Fitzhugh & Sons,\n\nPlease could you '+(data.type==='Area enquiry'?'confirm whether you cover my location?':tender?'review this job for a quotation?':'contact me about a free site survey and quote?')+'\n\n'+Object.entries(fields).filter(([key])=>data[key]).map(([key,label])=>label+': '+data[key]).join('\n');
    $('pre').textContent=message;
    const encoded=encodeURIComponent(message);
    $('#send-wa').href=whatsapp+'?text='+encoded;
    $('#send-mail').href='mailto:'+mail+'?subject='+encodeURIComponent(data.type+' enquiry – '+data.place)+'&body='+encoded;
    $('.copy').onclick=async()=>{
      try{await navigator.clipboard.writeText(message);$('.copy').textContent='Copied'}
      catch{const r=document.createRange();r.selectNodeContents($('pre'));getSelection().removeAllRanges();getSelection().addRange(r);$('.copy').textContent='Text selected — copy to continue'}
    };
  }
  modal.scrollTop=0;$('#qtitle').focus({preventScroll:true});
}
function save(){for(const [k,v] of new FormData(form))data[k]=v.trim()}
$('#back').onclick=()=>{save();step--;draw()};
form.oninput=e=>e.target.setCustomValidity('');
form.onsubmit=e=>{
  e.preventDefault();
  if(step===2)return;
  for(const el of all('#brief [required]'))if(!el.value.trim()){el.setCustomValidity('Please complete this field.');el.reportValidity();return}
  const old=data.type;save();
  if(old!==data.type){delete data.deadline;delete data.access;delete data.route}
  step++;draw();
};
all('[data-quote]').forEach(a=>a.onclick=e=>{
  if(e.ctrlKey||e.metaKey)return;
  e.preventDefault();
  step=0;data={type:a.dataset.quote||$('main').dataset.project||types[0]};
  if(data.type==='Restricted access'&&$('.measure')){
    if(!$('#width').reportValidity())return;
    data.route=routeDetails();
    if(data.route)data.access='Restricted route (see details)';
  }
  modal.showModal();draw();
});

function routeDetails(){
  const width=$('#width').value;
  return [width?width+' cm clear width':'',...all('.measure input:checked').map(el=>el.value)].filter(Boolean).join(', ');
}
if($('.measure')){
  const advice=$('#advice'),original=advice.textContent;
  $('.measure').oninput=()=>{
    const chosen=all('.measure input:checked').map(el=>el.value);
    const tips=['Show the level change from the side.','Include a view from both sides of the bend.','Include any available height measurement in your notes.','Tell us who else needs access.'];
    advice.textContent=all('.measure input[type=checkbox]').map((el,i)=>chosen.includes(el.value)?tips[i]:'').filter(Boolean).join(' ')||original;
  };
}
