(function(){
  const chips=[...document.querySelectorAll('.chip')];
  const tiles=[...document.querySelectorAll('.tile')];
  chips.forEach(c=>c.addEventListener('click',()=>{
    chips.forEach(x=>x.classList.remove('active'));
    c.classList.add('active');
    const f=c.dataset.filter;
    tiles.forEach(t=>{t.hidden = f!=='all' && t.dataset.group!==f;});
  }));
  const find=document.getElementById('find');
  const rows=[...document.querySelectorAll('#catalog li')];
  find.addEventListener('input',()=>{
    const q=find.value.trim().toLowerCase();
    rows.forEach(r=>{r.hidden=!!q && !r.textContent.toLowerCase().includes(q);});
  });
  const lb=document.getElementById('lightbox');
  const lbImg=document.getElementById('lb-img'),lbName=document.getElementById('lb-name'),lbPrice=document.getElementById('lb-price');
  function open(t){
    lbImg.src=t.dataset.img; lbImg.alt=t.dataset.name;
    lbName.textContent=t.dataset.name; lbPrice.textContent=t.dataset.price;
    lb.hidden=false;
  }
  function close(){lb.hidden=true;lbImg.src='';}
  tiles.forEach(t=>{
    t.addEventListener('click',()=>open(t));
    t.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(t);}});
  });
  document.getElementById('close').addEventListener('click',close);
  lb.addEventListener('click',e=>{if(e.target===lb)close();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')close();});
})();
