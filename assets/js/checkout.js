
/* Checkout */
document.addEventListener('DOMContentLoaded', function(){
  var box=document.getElementById('orderItems'); if(!box) return;
  if(!SG.cart.length){ box.innerHTML='<p style="color:var(--muted)">কার্ট খালি — প্রথমে পণ্য যোগ করুন। <a href="shop.html">শপে যান</a></p>'; }
  else { box.innerHTML=SG.cart.map(function(c){ var p=getProduct(c.id); return p?'<div class="d-flex justify-content-between py-1"><span>'+p.name+' × '+bn(c.qty)+'</span><span>'+fmt(p.price*c.qty)+'</span></div>':''; }).join(''); }
  updateSummary();
  document.querySelectorAll('input[name="delivery"]').forEach(function(el){ el.addEventListener('change', updateSummary); });
  document.querySelectorAll('input[name="payment"]').forEach(function(el){ el.addEventListener('change', function(){ document.querySelectorAll('.pay-fields').forEach(function(f){ f.style.display='none'; }); var f=document.getElementById('pay-'+el.value); if(f) f.style.display='block'; }); });
});
function updateSummary(){
  var sub=cartSubtotal(); var cp=SG.coupon; var disc=0; if(cp){ var c=(SIGNORA_CONFIG.coupons||{})[cp]; if(c) disc=c.type==='percent'?Math.round(sub*c.value/100):Math.min(c.value,sub); }
  var area=document.querySelector('input[name="delivery"]:checked'); var ship=0; if(area){ ship=area.value==='inside'?SIGNORA_CONFIG.delivery.insideDhaka:SIGNORA_CONFIG.delivery.outsideDhaka; if(sub-disc>=SIGNORA_CONFIG.delivery.freeAbove) ship=0; }
  document.getElementById('coSub').textContent=fmt(sub); document.getElementById('coDisc').textContent='− '+fmt(disc); document.getElementById('coShip').textContent=fmt(ship); document.getElementById('coTotal').textContent=fmt(sub-disc+ship);
  window._coTotal=sub-disc+ship; window._coShip=ship; window._coDisc=disc;
}
function err(id,msg){ var e=document.getElementById(id); if(e){ e.textContent=msg; } }
window.submitOrder=function(e){
  e.preventDefault();
  if(!SG.cart.length){ toast('কার্ট খালি — প্রথমে পণ্য যোগ করুন'); return; }
  var name=document.getElementById('fName').value.trim(), mob=document.getElementById('fMobile').value.trim().replace(/[^0-9]/g,''), addr=document.getElementById('fAddress').value.trim(), div=document.getElementById('fDivision').value, dist=document.getElementById('fDistrict').value.trim(), thana=document.getElementById('fThana').value.trim();
  var ok=true;
  err('eName',''); err('eMobile',''); err('eAddress',''); err('eDistrict',''); err('eThana','');
  if(name.length<3){ err('eName','সঠিক পূর্ণ নাম লিখুন'); ok=false; }
  if(!/^01[3-9]\d{8}$/.test(mob)){ err('eMobile','সঠিক মোবাইল নম্বর লিখুন (যেমন: ০১৭১২৩৪৫৬৭৮)'); ok=false; }
  if(addr.length<5){ err('eAddress','বিস্তারিত ঠিকানা লিখুন'); ok=false; }
  if(!dist){ err('eDistrict','জেলা লিখুন'); ok=false; }
  if(!thana){ err('eThana','এলাকা / থানা লিখুন'); ok=false; }
  var pay=document.querySelector('input[name="payment"]:checked').value;
  if(pay!=='cod'){ var pf=document.querySelector('#pay-'+pay+' input'); if(pf && !/^01[3-9]\d{8}$/.test(pf.value.trim().replace(/[^0-9]/g,''))){ toast('পেমেন্টের জন্য সঠিক মোবাইল নম্বর দিন'); ok=false; } }
  if(!ok){ toast('অনুগ্রহ করে লাল চিহ্নিত ঘরগুলো ঠিক করুন'); return; }
  var now=new Date(); var oid='SG-'+now.getFullYear()+String(now.getMonth()+1).padStart(2,'0')+String(now.getDate()).padStart(2,'0')+'-'+Math.floor(1000+Math.random()*9000);
  var order={id:oid, date:now.toISOString(), name:name, mobile:mob, email:document.getElementById('fEmail').value.trim(), address:addr+', '+thana+', '+dist+', '+div, delivery:document.querySelector('input[name="delivery"]:checked').value, payment:pay, items:SG.cart, subtotal:cartSubtotal(), discount:window._coDisc||0, shipping:window._coShip||0, total:window._coTotal||cartSubtotal(), status:'received'};
  var orders=SG.orders; orders.unshift(order); SG.orders=orders;
  SG.cart=[]; SG.coupon=null; updateBadges(); renderMiniCart();
  localStorage.setItem('sg_last_order', oid);
  location.href='order-success.html?id='+oid;
};
