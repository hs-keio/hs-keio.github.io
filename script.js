(()=>{
const btn=document.querySelector('.menu-btn'),nav=document.getElementById('menu');
btn.addEventListener('click',()=>{const o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Open menu')});
nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');btn.setAttribute('aria-expanded',false)}));
// publications
const pubs=[...document.querySelectorAll('.pub')],more=document.getElementById('pub-more');let year='all',expanded=false;
function render(){pubs.forEach(p=>{const match=year==='all'||p.dataset.year===year;p.hidden=!match||(year==='all'&&!expanded&&p.classList.contains('is-extra'))});
more.parentElement.hidden=year!=='all';more.textContent=expanded?'Show fewer':'Show all '+pubs.length+' papers';more.setAttribute('aria-expanded',expanded)}
document.querySelectorAll('[data-filter]').forEach(c=>c.addEventListener('click',()=>{year=c.dataset.filter;document.querySelectorAll('[data-filter]').forEach(x=>{x.classList.toggle('is-active',x===c);x.setAttribute('aria-pressed',x===c)});render()}));
more.addEventListener('click',()=>{expanded=!expanded;render();if(!expanded)document.getElementById('publications').scrollIntoView()});
render();
// appointments
const appts=[...document.querySelectorAll('#appt-list .tl-item')];
document.querySelectorAll('[data-appt]').forEach(c=>c.addEventListener('click',()=>{const g=c.dataset.appt;appts.forEach(a=>a.hidden=g!=='all'&&a.dataset.group!==g);document.querySelectorAll('[data-appt]').forEach(x=>{x.classList.toggle('is-active',x===c);x.setAttribute('aria-pressed',x===c)})}));
})();
