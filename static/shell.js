const sidebar=document.getElementById('sidebar');
const toggle=document.querySelector('.menu-toggle');
const closeMenu=document.querySelector('.sidebar-close');
const mobile=matchMedia('(max-width:760px)');
function setMenu(open){
    sidebar.classList.toggle('open',open);
    toggle.setAttribute('aria-expanded',String(open));
    sidebar.inert=mobile.matches&&!open;
}
toggle.addEventListener('click',()=>setMenu(!sidebar.classList.contains('open')));
closeMenu.addEventListener('click',()=>{setMenu(false);toggle.focus()});
document.addEventListener('keydown',event=>{
    if(event.key==='Escape'&&mobile.matches&&sidebar.classList.contains('open')){
        setMenu(false);toggle.focus();
    }
});
document.addEventListener('click',event=>{
    if(mobile.matches&&!sidebar.contains(event.target)&&!toggle.contains(event.target))setMenu(false);
});
mobile.addEventListener('change',()=>setMenu(false));
setMenu(false);
