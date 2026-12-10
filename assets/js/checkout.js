

/* Checkout — real orders via the local Strapi backend. COD ONLY.
   Order maths (discount, delivery, total) comes from the server response.
   If the backend is down, checkout is BLOCKED — no demo order is ever made. */
document.addEventListener('DOMContentLoaded', function(){
  renderCheckoutItems();
  updateSummary();
  document.querySelectorAll('input[name="delivery"]').forEach(function(el){ el.addEventListener('change', updateSummary); });
  if(window.SG_API){
    SG_API.ready.then(function(ok){
      if(!ok){
        var b=document.getElementById('coSubmit'); if(b) b.disabled=true;
        showCoError('সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না — এখন অর্ডার করা যাবে না। অনুগ্রহ করে পরে আবার চেষ্টা করুন।');
      } else { updateSummary(); renderCheckoutItems(); }
    });
  }
});
function renderCheckoutItems(){
  var box=document.getElementById('orderItems'); if(!box) return;
  if(!SG.cart.length){ box.innerHTML='<p style="color:var(--muted)">কার্ট খালি — প্রথমে পণ্য যোগ করুন। <a href="shop.html">শপে যান</a></p>'; }
  else { box.innerHTML=SG.cart.map(function(c){ var p=getProduct(c.id); return p?'<div class="d-flex justify-content-between py-1"><span>'+p.name+' × '+bn(c.qty)+'</span><span>'+fmt(unitPrice(p,c)*c.qty)+'</span></div>':''; }).join(''); }
}
function updateSummary(){
  var sub=cartSubtotal();
  var disc=(SG.coupon && typeof SG.coupon==='object') ? (SG.coupon.discount||0) : 0;
  var area=document.querySelector('input[name="delivery"]:checked'); var ship=0;
  if(area){ ship=area.value==='inside'?SIGNORA_CONFIG.delivery.insideDhaka:SIGNORA_CONFIG.delivery.outsideDhaka; if(sub-disc>=SIGNORA_CONFIG.delivery.freeAbove) ship=0; }
  document.getElementById('coSub').textContent=fmt(sub);
  document.getElementById('coDisc').textContent='− '+fmt(disc);
  document.getElementById('coShip').textContent=fmt(ship);
  document.getElementById('coTotal').textContent=fmt(sub-disc+ship);
  window._coTotal=sub-disc+ship; window._coShip=ship; window._coDisc=disc;
}
function showCoError(msg){ var e=document.getElementById('coError'); if(e){ e.textContent=msg; e.style.display='block'; } }
function bnToEn(s){ return String(s||'').replace(/[০-৯]/g, function(d){ return '০১২৩৪৫৬৭৮৯'.indexOf(d); }); }
function getIdemKey(){
  try{
    var k=sessionStorage.getItem('sg_idem_key');
    if(!k){ k=(window.crypto&&crypto.randomUUID)?crypto.randomUUID():('idem-'+Date.now()+'-'+Math.floor(Math.random()*1e9)); sessionStorage.setItem('sg_idem_key',k); }
    return k;
  }catch(e){ return 'idem-'+Date.now(); }
}
function err(id,msg){ var e=document.getElementById(id); if(e){ e.textContent=msg; } }
window.submitOrder=function(e){
  e.preventDefault();
  var btn=document.getElementById('coSubmit'); if(btn) btn.disabled=true;
  showCoError('');
  var coErr=document.getElementById('coError'); if(coErr) coErr.style.display='none';
  if(!SG.cart.length){ toast('কার্ট খালি — প্রথমে পণ্য যোগ করুন'); if(btn) btn.disabled=false; return; }
  var name=document.getElementById('fName').value.trim();
  var mob=bnToEn(document.getElementById('fMobile').value.trim()).replace(/[^0-9]/g,'');
  var addr=document.getElementById('fAddress').value.trim(), div=document.getElementById('fDivision').value;
  var dist=document.getElementById('fDistrict').value.trim(), thana=document.getElementById('fThana').value.trim();
  var email=document.getElementById('fEmail').value.trim();
  var ok=true;
  err('eName',''); err('eMobile',''); err('eAddress',''); err('eDistrict',''); err('eThana','');
  if(name.length<3){ err('eName','সঠিক পূর্ণ নাম লিখুন'); ok=false; }
  if(!/^01[3-9]\d{8}$/.test(mob)){ err('eMobile','সঠিক মোবাইল নম্বর লিখুন (যেমন: ০১৭১২৩৪৫৬৭৮)'); ok=false; }
  if(addr.length<5){ err('eAddress','বিস্তারিত ঠিকানা লিখুন'); ok=false; }
  if(!dist){ err('eDistrict','জেলা লিখুন'); ok=false; }
  if(!thana){ err('eThana','এলাকা / থানা লিখুন'); ok=false; }
  if(!ok){ toast('অনুগ্রহ করে লাল চিহ্নিত ঘরগুলো ঠিক করুন'); if(btn) btn.disabled=false; return; }
  if(!window.SG_API){ showCoError('সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না — এখন অর্ডার করা যাবে না।'); if(btn) btn.disabled=false; return; }
  SG_API.ready.then(function(online){
    if(!online){
      showCoError('সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না — এখন অর্ডার করা যাবে না। অনুগ্রহ করে পরে আবার চেষ্টা করুন।');
      toast('সার্ভারের সাথে সংযোগ নেই — অর্ডার করা যায়নি');
      if(btn) btn.disabled=false; return null;
    }
    var items=SG.cart.map(function(c){
      var p=getProduct(c.id);
      var it={ slug: p.slug, quantity: c.qty };
      var v=c.variant || ((p.variants && p.variants.length) ? p.variants[0].type+': '+p.variants[0].options[0] : '');
      if(v) it.variant=v;
      return it;
    });
    var zone=document.querySelector('input[name="delivery"]:checked').value==='inside' ? 'inside_dhaka' : 'outside_dhaka';
    var payload={ customerName: name, mobile: mob, address: addr+', '+thana+', '+dist+', '+div,
      division: div, district: dist, area: thana, deliveryZone: zone,
      items: items, paymentMethod: 'cash_on_delivery', idempotencyKey: getIdemKey() };
    if(email) payload.email=email;
    if(SG.coupon && SG.coupon.code) payload.couponCode=SG.coupon.code;
    return SG_API.createOrder(payload);
  }).then(function(res){
    if(!res) return;
    var d=res.data;
    var order={ id: d.orderNumber, date: d.createdAt||new Date().toISOString(), name: d.customerName,
      mobile: d.mobile, email: email, address: d.address,
      delivery: d.deliveryZone==='inside_dhaka'?'inside':'outside', payment: 'cod',
      items: SG.cart.slice(), subtotal: d.subtotal, discount: d.discount,
      shipping: d.deliveryCharge, total: d.total, status: d.status||'received' };
    var orders=SG.orders; orders.unshift(order); SG.orders=orders;
    SG.cart=[]; SG.coupon=null;
    try{ sessionStorage.removeItem('sg_idem_key'); }catch(e2){}
    localStorage.setItem('sg_last_order', d.orderNumber);
    updateBadges(); renderMiniCart();
    location.href='order-success.html?id='+encodeURIComponent(d.orderNumber);
  }).catch(function(er){
    var msg=(er && er.message) ? er.message : 'অর্ডার পাঠানো যায়নি — আবার চেষ্টা করুন।';
    showCoError(msg);
    toast(msg);
    if(btn) btn.disabled=false;
  });
};


