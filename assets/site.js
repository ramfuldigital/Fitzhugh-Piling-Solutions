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
const mail='enquiries@fitzhughpilingsolutions.com';
let step=0,data={},message='';
const select=(name,label,items)=>'<label>'+label+'<select name="'+name+'">'+items.map(s=>'<option>'+s+'</option>').join('')+'</select></label>';
function draw(){
  $('#steps').textContent='Step '+(step+1)+' of 3';
  $('#back').hidden=step===0;
  next.textContent=['Continue →','Review enquiry →','Open email app ↗'][step];
  const tender=['Commercial tender','Builder enquiry'].includes(data.type);
  const title=['What are you planning?',tender?'Tell us about the job.':'Tell us about the site.','Your enquiry is ready.'][step];
  body.innerHTML='<h2 tabindex="-1" id="qtitle">'+title+'</h2>'+[
    select('type','Project type',types)+'<label>Site postcode or town<input name="place" required maxlength="72" autocomplete="postal-code" placeholder="e.g. Derby or DE72"></label><p>We cover the East Midlands from our base in Ockbrook. We’ll confirm availability for your address.</p>',
    (tender?'<label>Quote needed by (optional)<input type="date" name="deadline"></label>':select('access','How can we get to the work area?',['Not sure yet',...(data.route?['Restricted route (see details)']:[]),'Driveway or open plot','Narrow side entrance','Through the house','Shared or limited access']))+
    '<label>Project notes (optional)<textarea name="notes" maxlength="500" placeholder="'+(tender?'Scope, site programme or drawing references':'What are you building? Do you have drawings?')+'"></textarea></label><label>Your name<input name="name" required maxlength="72" autocomplete="name"></label><label>Phone (optional)<input type="tel" maxlength="25" name="phone" autocomplete="tel"></label><p>We can reply to the email you send from.</p>',
    '<p>Open your email app, attach any plans or photos and press send. Nothing has been sent yet.</p><pre></pre><p>No email app? Copy your brief and email it to <a href="mailto:'+mail+'">'+mail+'</a>.</p><button class="copy" type="button">Copy brief</button>'
  ][step];
  for(const el of form.elements)if(el.name&&data[el.name])el.value=data[el.name];
  if(step===2){
    message='Hello Fitzhugh & Sons,\n\nPlease could you '+(data.type==='Area enquiry'?'confirm whether you cover my location?':tender?'review this job for a quotation?':'contact me about a free site survey and quote?')+'\n\n'+Object.entries(fields).filter(([key])=>data[key]).map(([key,label])=>label+': '+data[key]).join('\n');
    $('pre').textContent=message;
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
  if(step===2){
    location.href='mailto:'+mail+'?subject='+encodeURIComponent(data.type+' enquiry – '+data.place)+'&body='+encodeURIComponent(message);return;
  }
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
