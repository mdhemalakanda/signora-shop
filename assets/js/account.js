

/* Real auth via the local Strapi backend. JWT is stored as sg_token.
   The old demo login (any email + 4-char password) no longer works. */
function realLogin(e){
  e.preventDefault();
  var em=document.getElementById('lEmail').value.trim(), pw=document.getElementById('lPass').value;
  if(!em.includes('@')||pw.length<6){ toast('সঠিক ইমেইল ও কমপক্ষে ৬ অক্ষরের পাসওয়ার্ড দিন'); return; }
  if(!window.SG_API){ toast('সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।'); return; }
  SG_API.login(em, pw).then(function(res){
    SG.token=res.jwt; SG.user=res.user;
    toast('স্বাগতম! লগইন সম্পন্ন হয়েছে');
    location.href='index.html';
  }).catch(function(err){ toast(err && err.message ? err.message : 'লগইন হয়নি — ইমেইল ও পাসওয়ার্ড যাচাই করুন'); });
}
function realRegister(e){
  e.preventDefault();
  var nm=document.getElementById('rName').value.trim(), em=document.getElementById('rEmail').value.trim(), pw=document.getElementById('rPass').value;
  if(nm.length<3||!em.includes('@')||pw.length<6){ toast('সব ঘর সঠিকভাবে পূরণ করুন — পাসওয়ার্ড কমপক্ষে ৬ অক্ষরের হতে হবে'); return; }
  if(!window.SG_API){ toast('সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।'); return; }
  SG_API.register(em, em, pw).then(function(res){
    SG.token=res.jwt; SG.user=res.user;
    toast('অ্যাকাউন্ট তৈরি হয়েছে — স্বাগতম!');
    location.href='index.html';
  }).catch(function(err){ toast(err && err.message ? err.message : 'অ্যাকাউন্ট তৈরি হয়নি — আবার চেষ্টা করুন'); });
}
window.renderMyOrders=function(){
  var boxes=[document.getElementById('myOrders'), document.getElementById('myOrdersBox')].filter(Boolean);
  if(!boxes.length) return;
  if(!SG.token || !SG.user){
    boxes.forEach(function(b){
      if(b.id==='myOrdersBox'){ b.style.display='none'; }
      else { b.innerHTML='<div class="filter-box"><p class="mb-2">লগইন করলে আপনার আগের অর্ডারগুলো এখানে দেখা যাবে।</p><a class="btn btn-outline btn-sm" href="login.html">লগইন করুন</a></div>'; }
    });
    return;
  }
  boxes.forEach(function(b){ if(b.id==='myOrdersBox') b.style.display='block'; });
  if(!window.SG_API) return;
  SG_API.myOrders().then(function(res){
    var list=(res && res.data) || [];
    var html='<div class="filter-box"><div class="d-flex justify-content-between align-items-center"><h3 style="font-size:1.15rem">আমার অর্ডার</h3><button class="btn btn-outline btn-sm" onclick="SG_logout()">লগআউট</button></div>';
    if(!list.length){ html+='<p style="color:var(--muted)">এখনো কোনো অর্ডার নেই।</p>'; }
    else {
      html+=list.map(function(o){
        return '<div class="d-flex justify-content-between flex-wrap gap-2 py-2 border-bottom"><span><strong>'+o.orderNumber+'</strong><br><small style="color:var(--muted)">'+orderStatusBn(o.status)+' • '+fmt(o.total)+'</small></span><a class="btn btn-outline btn-sm" href="track-order.html?id='+encodeURIComponent(o.orderNumber)+'">বিস্তারিত</a></div>';
      }).join('');
    }
    html+='</div>';
    boxes.forEach(function(b){ b.innerHTML=html; });
  }).catch(function(){
    boxes.forEach(function(b){ b.innerHTML='<div class="filter-box"><p style="color:var(--muted)">অর্ডারের তালিকা লোড করা যায়নি — সার্ভারের সাথে সংযোগ যাচাই করুন।</p></div>'; });
  });
};
document.addEventListener('DOMContentLoaded', function(){
  renderMyOrders();
  var li=document.getElementById('loggedInBox');
  if(li && SG.user){
    li.style.display='block';
    var em=document.getElementById('liEmail'); if(em) em.textContent=SG.user.email||SG.user.username||'';
    var fb=document.getElementById('loginFormBox'); if(fb) fb.style.display='none';
  }
});


