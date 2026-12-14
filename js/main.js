const nav=document.getElementById('nav'),b=document.querySelector('.burger');
b.onclick=()=>b.setAttribute('aria-expanded',nav.classList.toggle('open'));
const p=document.body.dataset.page;
document.querySelectorAll('nav a[data-p]').forEach(a=>{if(a.dataset.p===p)a.classList.add('on')});
document.querySelectorAll('[data-works]').forEach(c=>{
  const n=+c.dataset.works||WORKS.length;
  WORKS.slice(0,n).forEach((id,i)=>{
    const t=document.createElement('button');t.type='button';t.className='yt';
    t.setAttribute('aria-label','Play video '+(i+1));
    t.style.backgroundImage='url(https://i.ytimg.com/vi/'+id+'/hqdefault.jpg)';
    t.onclick=()=>{t.classList.add('on');t.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; fullscreen" allowfullscreen title="Video '+(i+1)+'"></iframe>'};
    c.appendChild(t);
  });
});
