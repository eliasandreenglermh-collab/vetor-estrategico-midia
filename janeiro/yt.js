window.sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.BASE='https://raw.githubusercontent.com/eliasandreenglermh-collab/vetor-estrategico-midia/main/janeiro/';
window.getP=async()=>await fetch(BASE+'posts_janeiro.json?'+Date.now()).then(r=>r.json());
window.FULL=async function(K){
 const P=await getP(); const p=P[K];
 for(let i=0;i<30&&!document.querySelector('input[type=file]');i++) await sleep(500);
 const blob=await fetch(BASE+'cartoon/'+K+'_vivo.mp4?'+Date.now()).then(r=>r.blob());
 if(blob.size<1e6) return 'blob pequeno '+blob.size;
 const inp=document.querySelector('input[type=file]'); const dt=new DataTransfer(); dt.items.add(new File([blob],K+'_vivo.mp4',{type:'video/mp4'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
 for(let i=0;i<60;i++){ if(document.querySelectorAll('#textbox').length>=2) break; await sleep(500);} await sleep(2500);
 const tb=document.querySelectorAll('#textbox'); const setT=(el,t)=>{el.focus(); document.execCommand('selectAll'); document.execCommand('insertText',false,t);};
 setT(tb[0],p.yt_t); await sleep(400); setT(tb[1],p.yt_d); await sleep(600);
 document.querySelector('[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]')?.click(); await sleep(400);
 document.querySelector('#toggle-button')?.click(); await sleep(1200);
 document.querySelector('[name=VIDEO_HAS_ALTERED_CONTENT_YES]')?.click(); await sleep(500);
 const chk={t:tb[0].innerText===p.yt_t, kids:document.querySelector('[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]')?.getAttribute('aria-checked'), alt:document.querySelector('[name=VIDEO_HAS_ALTERED_CONTENT_YES]')?.getAttribute('aria-checked')};
 if(!chk.t||chk.kids!=='true'||chk.alt!=='true') return {erro:chk};
 for(let i=0;i<3;i++){document.querySelector('#next-button')?.click(); await sleep(1500);}
 return {K,ok:'A'};
};
window.B=async function(K){
 const P=await getP(); const p=P[K]; const hora=p.hora, day=parseInt(p.dia,10);
 document.querySelector('#second-container-expand-button')?.click(); await sleep(1200);
 document.querySelector('#datepicker-trigger')?.click(); await sleep(1500);
 let lab; for(let i=0;i<20;i++){ lab=[...document.querySelectorAll('.calendar-month-label')].find(e=>e.innerText.startsWith('JAN')); if(lab) break; await sleep(400);}
 if(!lab) return 'sem JAN';
 const d=[...lab.parentElement.querySelectorAll('.calendar-day')].find(e=>e.innerText.trim()==String(day)&&!e.className.includes('disabled'));
 d.click(); await sleep(800);
 const ti=document.querySelector('#time-of-day-container input'); ti.click(); await sleep(900);
 const opt=[...document.querySelectorAll('tp-yt-paper-item')].find(e=>e.innerText.trim()===hora); if(opt){opt.scrollIntoView(); opt.click();} await sleep(800);
 if(ti.value!==hora) return {erro:'hora '+ti.value};
 const dd=document.querySelector('#datepicker-trigger')?.innerText; if(!dd.startsWith(day+' de jan')) return {erro:'data '+dd};
 document.querySelector('#done-button')?.click(); return {K, agendando:dd+' '+hora};
};
window.DONE=async function(){ let out='x';
 for(let i=0;i<70;i++){ await sleep(500);
  const t=document.body.innerText.match(/(vai se tornar|ficará) público em[^\n]*/);
  if(t){ out={m:t[0],link:[...document.querySelectorAll('a')].map(a=>a.href).find(h=>/youtube\.com\/shorts\/|youtu\.be\//.test(h))}; break;}
  const okb=[...document.querySelectorAll('ytcp-button,button,tp-yt-paper-button')].filter(b=>b.offsetParent&&/^Ok$/i.test(b.innerText.trim()));
  if(okb.length) okb[0].click(); if(i%12==11) document.querySelector('#done-button')?.click();
 } return out;};
'carregado';
