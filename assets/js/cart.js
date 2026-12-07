
/* Cart page */
function totals(){ var sub=cartSubtotal(); var cp=SG.coupon; var disc=0; if(cp){ var c=(window.SIGNORA_CONFIG.coupons||{})[cp]; if(c) disc = c.type==='percent'? Math.round(sub*c.value/100) : Math.min(c.value, sub); } return {sub:sub, disc:disc}; }
window.renderCartPage=function(){
  var box=document.getElementById('cartItems'); if(!box) return;
  var cart=SG.cart;
  if(!cart.length){ box.innerHTML='<div class="empty"><div class="ic"><i class="fa-solid fa-bag-shopping"></i></div><h3>আপনার কার্ট খালি</h3><p>পছন্দের পণ্য যোগ করে কেনাকাটা শুরু করুন।</p><a class="btn btn-primary" href="shop.html">কেনাকাটা করুন</a></div>'; }
  else { box.innerHTML=cart.map(function(c){ var p=getProduct(c.id); if(!p) return ''; return '<div class="row align-items-center border-bottom py-3"><div class="col-3 col-md-2"><img src="'+p.images[0]+'" class="rounded w-100" style="height:80px;object-fit:cover" alt="'+p.name+'"></div><div class="col-9 col-md-4"><a href="product.html?id='+p.id+'"><strong>'+p.name+'</strong></a>'+(c.variant?'<div style="font-size:.88rem;color:var(--muted)">'+c.variant+'</div>':'')+'<div>'+fmt(p.price)+'</div></div><div class="col-6 col-md-3 mt-2 mt-md-0"><span class="qty"><button onclick="chCartQty('+p.id+',\''+(c.variant||'').replace(/\'/g,'')+'\',-1)" aria-label="কমিয়ে দিন"><i class="fa-solid fa-minus"></i></button><input value="'+bn(c.qty)+'" readonly><button onclick="chCartQty('+p.id+',\''+(c.variant||'').replace(/\'/g,'')+'\',1)" aria-label="বাড়িয়ে দিন"><i class="fa-solid fa-plus"></i></button></span></div><div class="col-4 col-md-2 mt-2 mt-md-0"><strong>'+fmt(p.price*c.qty)+'</strong></div><div class="col-2 col-md-1 text-end"><button class="btn btn-sm btn-outline" onclick="removeFromCart('+p.id+',\''+(c.variant||'').replace(/\'/g,'')+'\')" aria-label="সরান"><i class="fa-solid fa-xmark"></i></button></div></div>'; }).join(''); }
  var t=totals(); var ship=0;
  var area=document.querySelector('input[name="shipArea"]:checked'); if(area && cart.length){ ship = area.value==='inside'? SIGNORA_CONFIG.delivery.insideDhaka : SIGNORA_CONFIG.delivery.outsideDhaka; if(t.sub-t.disc >= SIGNORA_CONFIG.delivery.freeAbove) ship=0; }
  document.getElementById('ctSub').textContent=fmt(t.sub);
  document.getElementById('ctDisc').textContent='− '+fmt(t.disc);
  document.getElementById('ctShip').textContent=cart.length? fmt(ship) : fmt(0);
  document.getElementById('ctTotal').textContent=fmt(t.sub - t.disc + (cart.length?ship:0));
  var cp=document.getElementById('couponMsg'); if(cp && SG.coupon) cp.textContent='কুপন প্রযোজ্য: '+SG.coupon;
};
window.chCartQty=function(id,variant,d){ var cart=SG.cart; var it=cart.find(function(c){ return c.id===Number(id)&&(c.variant||'')===(variant||''); }); if(!it) return; it.qty+=d; if(it.qty<1) it.qty=1; if(it.qty>10) it.qty=10; SG.cart=cart; updateBadges(); renderMiniCart(); renderCartPage(); };
window.applyCoupon=function(e){ e.preventDefault(); var code=document.getElementById('couponInput').value.trim().toUpperCase(); var c=(SIGNORA_CONFIG.coupons||{})[code]; var m=document.getElementById('couponMsg'); if(!c){ m.textContent='দুঃখিত, কুপন কোডটি সঠিক নয়।'; m.style.color='var(--red)'; return; } SG.coupon=code; m.textContent='কুপন প্রযোজ্য হয়েছে: '+c.label; m.style.color='var(--green)'; renderCartPage(); toast('কুপন প্রযোজ্য হয়েছে'); };
document.addEventListener('DOMContentLoaded', function(){ renderCartPage(); document.querySelectorAll('input[name="shipArea"]').forEach(function(el){ el.addEventListener('change', renderCartPage); }); });
