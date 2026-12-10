
/* Signora common — header/footer injection, cart, wishlist, search, toasts. No fetch() fragments: header/footer are JS templates, so file:// works. */
(function(){
"use strict";
var CFG = window.SIGNORA_CONFIG || {};
var BN_D = {'0':'০','1':'১','2':'২','3':'৩','4':'৪','5':'৫','6':'৬','7':'৭','8':'৮','9':'৯'};
window.bn = function(n){ return String(n).replace(/[0-9]/g, function(d){ return BN_D[d]; }); };
window.fmt = function(n){ return '৳' + bn(Number(n||0).toLocaleString('en-US')); };
window.cfg = CFG;
window.FALLBACK_IMG = 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80';
document.addEventListener('error', function(e){ var t=e.target; if(t && t.tagName==='IMG' && !t.dataset.fb){ t.dataset.fb='1'; t.src=window.FALLBACK_IMG; } }, true);
function store(k, d){ try{ return JSON.parse(localStorage.getItem(k)) ?? d; }catch(e){ return d; } }
function save(k, v){ localStorage.setItem(k, JSON.stringify(v)); }
window.SG = {
  get cart(){ return store('sg_cart', []); }, set cart(v){ save('sg_cart', v); },
  get wish(){ return store('sg_wishlist', []); }, set wish(v){ save('sg_wishlist', v); },
  get recent(){ return store('sg_recent', []); }, set recent(v){ save('sg_recent', v); },
  get orders(){ return store('sg_orders', []); }, set orders(v){ save('sg_orders', v); },
  get user(){ return store('sg_user', null); }, set user(v){ save('sg_user', v); },
  get coupon(){ return store('sg_coupon', null); }, set coupon(v){ save('sg_coupon', v); },
  get token(){ try{ return localStorage.getItem('sg_token'); }catch(e){ return null; } }, set token(v){ if(v) localStorage.setItem('sg_token', v); else localStorage.removeItem('sg_token'); }
};
window.getProduct = function(id){ return (window.SG_PRODUCTS||[]).find(function(p){ return p.id===Number(id); }); };
window.stars = function(r){ var s=''; for(var i=1;i<=5;i++){ s += i<=Math.round(r)?'<i class="fa-solid fa-star"></i>':'<i class="fa-regular fa-star"></i>'; } return s; };
window.discountPct = function(p){ return p.oldPrice && p.oldPrice>p.price ? Math.round((1-p.price/p.oldPrice)*100) : 0; };
window.orderStatusBn = function(s){ var m={received:'অর্ডার গৃহীত হয়েছে',confirmed:'নিশ্চিত করা হয়েছে',processing:'প্রস্তুত করা হচ্ছে',shipped:'পাঠানো হয়েছে',delivered:'ডেলিভারি সম্পন্ন',cancelled:'বাতিল করা হয়েছে'}; return m[s]||s; };
window.toast = function(msg){ var w=document.querySelector('.toast-wrap'); if(!w){ w=document.createElement('div'); w.className='toast-wrap'; document.body.appendChild(w); } var t=document.createElement('div'); t.className='toast-msg'; t.innerHTML=msg; w.appendChild(t); setTimeout(function(){ t.remove(); }, 3200); };
window.cartCount = function(){ return SG.cart.reduce(function(a,c){ return a+c.qty; },0); };
window.unitPrice = function(p, item){ if(!p) return 0; var v=(item&&item.variant)?(window.SG_API?SG_API.variantPrice(p,item.variant):null):null; return (v!=null?v:p.price); };
window.cartSubtotal = function(){ return SG.cart.reduce(function(a,c){ var p=getProduct(c.id); return a + unitPrice(p,c)*c.qty; },0); };
window.updateBadges = function(){ document.querySelectorAll('[data-cart-count]').forEach(function(el){ el.textContent=bn(cartCount()); el.style.display=cartCount()?'grid':'none'; }); document.querySelectorAll('[data-wish-count]').forEach(function(el){ el.textContent=bn(SG.wish.length); el.style.display=SG.wish.length?'grid':'none'; }); };
window.addToCart = function(id, qty, variant){ qty=qty||1; var p=getProduct(id); if(!p) return false; if(!variant && p.variants && p.variants.length){ variant=p.variants[0].type+': '+p.variants[0].options[0]; } if(!p.stock){ toast('দুঃখিত, পণ্যটি স্টকে নেই'); return false; } var vr=variant?(window.SG_API?SG_API.variantRow(p,variant):null):null; if(vr && (vr.stock||0)<=0){ toast('দুঃখিত, এই ভ্যারিয়েন্টটি স্টকে নেই'); return false; } var avail=vr?vr.stock:p.stock; var cart=SG.cart; var key=variant||''; var ex=cart.find(function(c){ return c.id===Number(id) && (c.variant||'')===key; }); if(((ex?ex.qty:0)+qty)>avail){ toast('স্টকে আছে মাত্র '+bn(avail)+'টি'); return false; } if(ex){ ex.qty+=qty; } else { cart.push({id:Number(id), qty:qty, variant:key}); } SG.cart=cart; updateBadges(); renderMiniCart(); toast('কার্টে যোগ হয়েছে'); openDrawer('mini'); return true; };
window.toggleWish = function(id){ var w=SG.wish; var i=w.indexOf(Number(id)); if(i>=0){ w.splice(i,1); toast('পছন্দের তালিকা থেকে সরানো হয়েছে'); } else { w.push(Number(id)); toast('পছন্দের তালিকায় যোগ হয়েছে'); } SG.wish=w; updateBadges(); document.querySelectorAll('[data-wish-btn="'+id+'"]').forEach(function(b){ b.classList.toggle('active', SG.wish.includes(Number(id))); }); if(window.renderWishlistPage) renderWishlistPage(); };
window.productCard = function(p){
  var pct=discountPct(p); var badge = pct? '<span class="badge-sale">-'+bn(pct)+'% ছাড়</span>' : (p.new?'<span class="badge-new">নতুন</span>':'');
  var best = p.bestSeller? '<span class="badge-best">সেরা বিক্রিত</span>':'';
  var wished = SG.wish.includes(p.id)?' active':'';
  return '<article class="pcard reveal visible"><div class="pcard-img"><a href="product.html?id='+p.id+'"><img loading="lazy" src="'+p.images[0]+'" alt="'+p.name+'"><img loading="lazy" class="img2" src="'+(p.images[1]||p.images[0])+'" alt=""></a>'+badge+best+'<button class="wish-btn'+wished+'" data-wish-btn="'+p.id+'" onclick="toggleWish('+p.id+')" aria-label="পছন্দের তালিকায় যোগ করুন"><i class="fa-regular fa-heart"></i></button><button class="quick-btn" onclick="quickView('+p.id+')">দ্রুত দেখুন</button></div><div class="pcard-body"><span class="pcard-cat">'+p.categoryBn+' • '+p.brand+'</span><h3 class="pcard-name"><a href="product.html?id='+p.id+'">'+p.name+'</a></h3><div class="stars">'+(p.rating?stars(p.rating)+' <span style="color:var(--muted)">('+bn(p.reviewCount)+')</span>':'<span style="color:var(--muted)">মতামত নেই</span>')+'</div><div style="margin-top:6px"><span class="price">'+fmt(p.price)+'</span>'+(p.oldPrice?'<span class="old-price">'+fmt(p.oldPrice)+'</span>':'')+'</div>'+(p.stock?'':'<div style="color:var(--red);font-size:.88rem">স্টক শেষ</div>')+'<div class="pcard-actions"><button class="btn btn-primary" '+(p.stock?'':'disabled')+' onclick="addToCart('+p.id+',1)"><i class="fa-solid fa-bag-shopping"></i>কার্টে যোগ করুন</button><a class="btn btn-outline" href="product.html?id='+p.id+'"><i class="fa-solid fa-eye"></i>বিস্তারিত</a></div></div></article>';
};
window.quickView = function(id){ var p=getProduct(id); if(!p) return; var m=document.getElementById('quickModal'); if(!m) return; document.getElementById('qvImg').src=p.images[0]; document.getElementById('qvImg').alt=p.name; document.getElementById('qvName').textContent=p.name; document.getElementById('qvPrice').innerHTML='<span class="price">'+fmt(p.price)+'</span>'+(p.oldPrice?'<span class="old-price">'+fmt(p.oldPrice)+'</span>':''); document.getElementById('qvDesc').textContent=p.short; document.getElementById('qvStars').innerHTML=p.rating?stars(p.rating)+' ('+bn(p.reviewCount)+'টি মতামত)':'মতামত নেই'; window._qvQty=1; var qv=document.getElementById('qvQtyVal'); if(qv) qv.textContent=bn(1); document.getElementById('qvAdd').onclick=function(){ addToCart(p.id, window._qvQty||1); }; document.getElementById('qvGo').href='product.html?id='+p.id; new bootstrap.Modal(m).show(); };
window.qvChQty=function(d){ window._qvQty=Math.max(1,Math.min(10,(window._qvQty||1)+d)); var q=document.getElementById('qvQtyVal'); if(q) q.textContent=bn(window._qvQty); };
window.openDrawer = function(which){ document.getElementById('overlay').classList.add('show'); document.getElementById(which==='mini'?'miniCart':which).classList.add('open'); };
window.closeDrawers = function(){ document.querySelectorAll('.drawer').forEach(function(d){ d.classList.remove('open'); }); var o=document.getElementById('overlay'); if(o) o.classList.remove('show'); };
window.renderMiniCart = function(){ var box=document.getElementById('miniItems'); if(!box) return; var cart=SG.cart; if(!cart.length){ box.innerHTML='<div class="empty"><div class="ic"><i class="fa-solid fa-bag-shopping"></i></div><p>আপনার শপিং ব্যাগ খালি।</p><a class="btn btn-primary btn-sm" href="shop.html">কেনাকাটা শুরু করুন</a></div>'; } else { box.innerHTML=cart.map(function(c){ var p=getProduct(c.id); if(!p) return ''; return '<div class="mini-item"><img src="'+p.images[0]+'" alt="'+p.name+'"><div style="flex:1"><strong>'+p.name+'</strong>'+(c.variant?'<div style="font-size:.85rem;color:var(--muted)">'+c.variant+'</div>':'')+'<div>'+bn(c.qty)+' × '+fmt(unitPrice(p,c))+'</div></div><button class="btn btn-sm btn-outline" onclick="removeFromCart('+p.id+',\''+(c.variant||'').replace(/'/g,'')+'\')" aria-label="সরান"><i class="fa-solid fa-xmark"></i></button></div>'; }).join(''); } var st=document.getElementById('miniSubtotal'); if(st) st.textContent=fmt(cartSubtotal()); };
window.removeFromCart = function(id, variant){ SG.cart=SG.cart.filter(function(c){ return !(c.id===Number(id) && (c.variant||'')===(variant||'')); }); updateBadges(); renderMiniCart(); if(window.renderCartPage) renderCartPage(); toast('পণ্যটি সরানো হয়েছে'); };
window.addRecent = function(id){ var r=SG.recent.filter(function(x){ return x!==Number(id); }); r.unshift(Number(id)); SG.recent=r.slice(0,8); };

/* ---- header / footer templates (from config) ---- */
function headerHTML(){
  var c=CFG; var user=SG.user;
  var cats=Object.keys(window.SG_CATEGORIES||{}).map(function(k){ return '<a href="category.html?cat='+k+'">'+window.SG_CATEGORIES[k]+'</a>'; }).join('');
  return '<div class="announce">'+(c.announcement||'')+'</div>'
  +'<header class="site-header" id="siteHeader"><div class="container"><div class="d-flex align-items-center gap-3 py-2 flex-wrap">'
  +'<button class="header-icon d-lg-none" onclick="openDrawer(\'mobileNav\')" aria-label="মেনু"><i class="fa-solid fa-bars"></i></button>'
  +'<a class="brand" href="index.html"><img class="logo-img" src="assets/images/logo-header.jpg" alt="সিগনোরা শপ — SIGNORA SHOP" width="1000" height="512"></a>'
  +'<div class="search-box flex-grow-1 d-none d-md-block"><form action="search.html" method="get" onsubmit="return true"><input id="hdrSearch" name="q" type="search" placeholder="পণ্য খুঁজুন… যেমন: সিরাম, লিপস্টিক" autocomplete="off"><button type="submit" aria-label="খুঁজুন"><i class="fa-solid fa-magnifying-glass"></i></button></form><div class="search-suggest" id="hdrSuggest"></div></div>'
  +'<div class="d-flex align-items-center gap-2 ms-auto">'
  +'<a class="header-icon" href="'+(user?'track-order.html':'login.html')+'" aria-label="আমার অ্যাকাউন্ট" title="আমার অ্যাকাউন্ট"><i class="fa-regular fa-user"></i></a>'
  +'<a class="header-icon" href="wishlist.html" aria-label="পছন্দের তালিকা"><i class="fa-regular fa-heart"></i><span class="count-badge" data-wish-count style="display:none">০</span></a>'
  +'<button class="header-icon" onclick="openDrawer(\'mini\')" aria-label="শপিং ব্যাগ"><i class="fa-solid fa-bag-shopping"></i><span class="count-badge" data-cart-count style="display:none">০</span></button>'
  +'</div></div>'
  +'<nav class="main-nav d-none d-lg-flex align-items-center"><a class="nav-link" href="index.html">হোম</a>'
  +'<div class="mega"><a class="nav-link" href="shop.html">শপ <i class="fa-solid fa-chevron-down" style="font-size:.7rem"></i></a><div class="mega-panel"><div class="row"><div class="col-6"><h6>ত্বকের যত্ন</h6>'+cats+'</div><div class="col-6"><h6>জনপ্রিয়</h6><a href="shop.html?filter=best">সেরা বিক্রিত পণ্য</a><a href="shop.html?filter=new">নতুন পণ্য</a><a href="shop.html?filter=sale">বিশেষ ছাড়</a><a href="blog.html">বিউটি টিপস</a><a href="track-order.html">অর্ডার ট্র্যাক করুন</a></div></div></div></div>'
  +'<a class="nav-link" href="category.html?cat=skincare">ত্বকের যত্ন</a><a class="nav-link" href="category.html?cat=makeup">মেকআপ</a><a class="nav-link" href="category.html?cat=haircare">চুলের যত্ন</a><a class="nav-link" href="category.html?cat=perfume">পারফিউম</a><a class="nav-link" href="blog.html">ব্লগ</a><a class="nav-link" href="about.html">আমাদের সম্পর্কে</a><a class="nav-link" href="contact.html">যোগাযোগ</a></nav>'
  +'<div class="search-box d-md-none pb-2"><form action="search.html" method="get"><input name="q" type="search" placeholder="পণ্য খুঁজুন…" autocomplete="off"><button type="submit" aria-label="খুঁজুন"><i class="fa-solid fa-magnifying-glass"></i></button></form></div>'
  +'</div></header>';
}
function footerHTML(){
  var c=CFG, ct=c.contact||{};
  return '<footer class="site-footer"><div class="container py-5"><div class="row g-4">'
  +'<div class="col-md-4"><a href="index.html"><img class="footer-logo" src="assets/images/logo-signora.jpg" alt="সিগনোরা শপ — SIGNORA SHOP" width="1200" height="800"></a><p class="mt-3" style="color:#D8C6BF">'+(c.taglineBn||'')+' — মানসম্মত প্রসাধনী, সহজ অনলাইন কেনাকাটা এবং সারা দেশে ক্যাশ অন ডেলিভারি।</p><p><i class="fa-solid fa-phone"></i> '+ct.phone+'<br><i class="fa-solid fa-envelope"></i> '+ct.email+'<br><i class="fa-solid fa-location-dot"></i> '+ct.address+'</p><div class="d-flex gap-2 mt-2"><a class="social-icon" href="'+(ct.facebook||'#')+'" aria-label="ফেসবুক"><i class="fa-brands fa-facebook-f"></i></a><a class="social-icon" href="'+(ct.instagram||'#')+'" aria-label="ইনস্টাগ্রাম"><i class="fa-brands fa-instagram"></i></a><a class="social-icon" href="'+(ct.youtube||'#')+'" aria-label="ইউটিউব"><i class="fa-brands fa-youtube"></i></a></div></div>'
  +'<div class="col-6 col-md-2"><h5>দ্রুত লিংক</h5><a class="d-block py-1" href="index.html">হোম</a><a class="d-block py-1" href="shop.html">সকল পণ্য</a><a class="d-block py-1" href="blog.html">বিউটি ব্লগ</a><a class="d-block py-1" href="about.html">আমাদের সম্পর্কে</a><a class="d-block py-1" href="contact.html">যোগাযোগ</a></div>'
  +'<div class="col-6 col-md-2"><h5>কেনাকাটা</h5><a class="d-block py-1" href="category.html?cat=skincare">ত্বকের যত্ন</a><a class="d-block py-1" href="category.html?cat=makeup">মেকআপ</a><a class="d-block py-1" href="category.html?cat=haircare">চুলের যত্ন</a><a class="d-block py-1" href="category.html?cat=perfume">পারফিউম</a><a class="d-block py-1" href="track-order.html">অর্ডার ট্র্যাক করুন</a></div>'
  +'<div class="col-6 col-md-2"><h5>গ্রাহক সেবা</h5><a class="d-block py-1" href="faq.html">সচরাচর জিজ্ঞাসা</a><a class="d-block py-1" href="shipping-return.html">ডেলিভারি ও রিটার্ন</a><a class="d-block py-1" href="privacy-policy.html">গোপনীয়তা নীতি</a><a class="d-block py-1" href="terms-conditions.html">শর্তাবলি</a><a class="d-block py-1" href="track-order.html">অর্ডার ট্র্যাক করুন</a></div>'
  +'<div class="col-md-2"><h5>নিউজলেটার</h5><p style="color:#D8C6BF;font-size:.92rem">নতুন পণ্য ও ছাড়ের খবর পেতে সাবস্ক্রাইব করুন।</p><form onsubmit="newsletterSubmit(event,this)"><input class="form-control mb-2" type="email" required placeholder="আপনার ইমেইল"><button class="btn btn-rose w-100 btn-sm">সাবস্ক্রাইব করুন</button></form></div>'
  +'</div><hr style="border-color:#4a3530"><div class="d-flex flex-wrap justify-content-between gap-2 small"><span>© '+bn(new Date().getFullYear())+' '+(c.brandNameBn||'সিগনোরা শপ')+' — সর্বস্বত্ব সংরক্ষিত।</span><span>'+(c.demo&&c.demo.note||'')+'</span><span>পেমেন্ট: ক্যাশ অন ডেলিভারি — পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।</span></div></div></footer>'
  +'<div class="overlay" id="overlay" onclick="closeDrawers()"></div>'
  +'<aside class="drawer" id="miniCart" aria-label="শপিং ব্যাগ"><div class="drawer-head"><h3 class="m-0" style="font-size:1.15rem">শপিং ব্যাগ</h3><button class="btn btn-outline btn-sm" onclick="closeDrawers()"><i class="fa-solid fa-xmark"></i> বন্ধ করুন</button></div><div class="drawer-body" id="miniItems"></div><div class="drawer-foot"><div class="d-flex justify-content-between mb-3"><strong>মোট:</strong><strong id="miniSubtotal">৳০</strong></div><a class="btn btn-primary w-100 mb-2" href="checkout.html">অর্ডার সম্পন্ন করুন</a><a class="btn btn-outline w-100" href="cart.html">কার্ট দেখুন</a></div></aside>'
  +'<aside class="drawer drawer-left" id="mobileNav" aria-label="মোবাইল মেনু"><div class="drawer-head"><h3 class="m-0" style="font-size:1.15rem">মেনু</h3><button class="btn btn-outline btn-sm" onclick="closeDrawers()" aria-label="বন্ধ করুন"><i class="fa-solid fa-xmark"></i></button></div><div class="drawer-body"><a class="d-block py-2 fw-bold" href="index.html">হোম</a><a class="d-block py-2 fw-bold" href="shop.html">সকল পণ্য</a>'+Object.keys(window.SG_CATEGORIES||{}).map(function(k){ return '<a class="d-block py-2" href="category.html?cat='+k+'">'+window.SG_CATEGORIES[k]+'</a>'; }).join('')+'<hr><a class="d-block py-2" href="wishlist.html">পছন্দের তালিকা</a><a class="d-block py-2" href="'+(SG.user?'track-order.html':'login.html')+'">'+(SG.user?'আমার অর্ডার':'লগইন')+'</a><a class="d-block py-2" href="track-order.html">অর্ডার ট্র্যাক করুন</a><a class="d-block py-2" href="blog.html">ব্লগ</a><a class="d-block py-2" href="faq.html">সচরাচর জিজ্ঞাসা</a><a class="d-block py-2" href="contact.html">যোগাযোগ</a></div></aside>'
  +'<div class="modal fade" id="quickModal" tabindex="-1" aria-hidden="true"><div class="modal-dialog modal-dialog-centered"><div class="modal-content" style="border-radius:18px"><div class="modal-body p-3"><button type="button" class="btn-close float-end" data-bs-dismiss="modal" aria-label="বন্ধ করুন"></button><img id="qvImg" class="w-100" style="height:280px;object-fit:cover;border-radius:12px" alt=""><h3 id="qvName" class="mt-3"></h3><div id="qvStars" class="stars"></div><div id="qvPrice" class="my-2"></div><p id="qvDesc"></p><div class="d-flex gap-2 align-items-center mb-2"><span class="qty"><button type="button" onclick="qvChQty(-1)" aria-label="কমিয়ে দিন"><i class="fa-solid fa-minus"></i></button><span id="qvQtyVal" style="min-width:42px;text-align:center;font-weight:700">১</span><button type="button" onclick="qvChQty(1)" aria-label="বাড়িয়ে দিন"><i class="fa-solid fa-plus"></i></button></span><span style="color:var(--muted);font-size:.9rem">পরিমাণ</span></div><div class="qv-actions"><button id="qvAdd" class="btn btn-primary w-100"><i class="fa-solid fa-bag-shopping"></i>কার্টে যোগ করুন</button><a id="qvGo" class="btn btn-outline w-100" href="#">বিস্তারিত দেখুন</a></div></div></div></div></div>'
  +'<div class="lightbox" id="lightbox" onclick="this.classList.remove(\'open\')"><button aria-label="বন্ধ করুন" aria-label="বন্ধ করুন"><i class="fa-solid fa-xmark"></i></button><img id="lbImg" src="" alt="বড় ছবি"></div>'
  +'<button class="back-top" id="backTop" onclick="window.scrollTo({top:0,behavior:\'smooth\'})" aria-label="উপরে যান"><i class="fa-solid fa-arrow-up"></i></button>'
  +'<nav class="bottom-nav" aria-label="নিচের মেনু"><a href="index.html" data-nav="home"><i class="fa-solid fa-house"></i><span>হোম</span></a><a href="shop.html" data-nav="shop"><i class="fa-solid fa-store"></i><span>শপ</span></a><a href="search.html" data-nav="search"><i class="fa-solid fa-magnifying-glass"></i><span>খুঁজুন</span></a><a href="wishlist.html" data-nav="wish"><i class="fa-regular fa-heart"></i><span>পছন্দ</span><span class="count-badge" data-wish-count style="display:none">০</span></a><a href="cart.html" data-nav="bag"><i class="fa-solid fa-bag-shopping"></i><span>ব্যাগ</span><span class="count-badge" data-cart-count style="display:none">০</span></a></nav>';
}
window.newsletterSubmit = function(e, f){ e.preventDefault(); var em=f.querySelector('input[type=email]'); var email=em?em.value.trim():''; if(!email){ toast('সঠিক ইমেইল ঠিকানা দিন'); return; } if(!window.SG_API){ toast('সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।'); return; } SG_API.ready.then(function(ok){ if(!ok){ toast('সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।'); return null; } return SG_API.subscribe(email); }).then(function(res){ if(!res) return; toast(res.data && res.data.alreadySubscribed ? 'এই ইমেইলটি আগেই সাবস্ক্রাইব করা আছে।' : 'ধন্যবাদ! সাবস্ক্রাইব সম্পন্ন হয়েছে।'); f.reset(); }).catch(function(err){ toast(err && err.message ? err.message : 'সাবস্ক্রাইব করা যায়নি — আবার চেষ্টা করুন।'); }); };
window.SG_logout = function(){ SG.token=null; SG.user=null; toast('লগআউট সম্পন্ন হয়েছে'); location.href='index.html'; };
window.SG_bindHeaderSearch = function(){
  var inp=document.getElementById('hdrSearch'); var sug=document.getElementById('hdrSuggest');
  if(inp && sug){ inp.addEventListener('input', function(){ var q=inp.value.trim(); if(q.length<2){ sug.style.display='none'; return; } var res=(window.SG_PRODUCTS||[]).filter(function(p){ return p.name.includes(q) || p.categoryBn.includes(q) || p.brand.includes(q); }).slice(0,6); if(!res.length){ sug.innerHTML='<div style="padding:12px;color:var(--muted)">কোনো পণ্য পাওয়া যায়নি</div>'; } else { sug.innerHTML=res.map(function(p){ return '<a href="product.html?id='+p.id+'"><img src="'+p.images[0]+'" alt=""><span>'+p.name+'<br><small style="color:var(--muted)">'+fmt(p.price)+'</small></span></a>'; }).join('')+'<a href="search.html?q='+encodeURIComponent(q)+'" style="justify-content:center;font-weight:700">সব ফলাফল দেখুন <i class="fa-solid fa-arrow-right"></i></a>'; } sug.style.display='block'; }); document.addEventListener('click', function(e){ if(!sug.contains(e.target) && e.target!==inp) sug.style.display='none'; }); }
};
window.SG_rerenderAll = function(){
  var h=document.getElementById('site-header'); if(h) h.innerHTML=headerHTML();
  var f=document.getElementById('site-footer'); if(f) f.innerHTML=footerHTML();
  SG_bindHeaderSearch(); updateBadges(); renderMiniCart();
  if(window.renderHomeGrids) renderHomeGrids();
  if(window.renderShop) renderShop();
  if(window.rebuildCatList) rebuildCatList();
  if(window.renderCartPage) renderCartPage();
  if(window.renderWishlistPage) renderWishlistPage();
  if(window.renderProductDetail) renderProductDetail();
  if(window.updateSummary) updateSummary();
};
document.addEventListener('sg-api-ready', function(){ SG_rerenderAll(); });
document.addEventListener('sg-api-offline', function(){ if(window.SG_API) SG_API.showOfflineBanner(); });
document.addEventListener('DOMContentLoaded', function(){
  var h=document.getElementById('site-header'); if(h) h.innerHTML=headerHTML();
  var f=document.getElementById('site-footer'); if(f) f.innerHTML=footerHTML();
  updateBadges(); renderMiniCart();
  if(window.SG_API){ if(SG_API.online===false) SG_API.showOfflineBanner(); else if(SG_API.online===true) SG_rerenderAll(); }
  var hdr=document.getElementById('siteHeader');
  window.addEventListener('scroll', function(){ if(hdr) hdr.classList.toggle('scrolled', window.scrollY>10); var b=document.getElementById('backTop'); if(b) b.style.display=window.scrollY>400?'block':'none'; });
  // active nav
  var here=location.pathname.split('/').pop()||'index.html';
  document.querySelectorAll('.main-nav .nav-link').forEach(function(a){ if(a.getAttribute('href')===here) a.classList.add('active'); });
  var navMap={'index.html':'home','shop.html':'shop','category.html':'shop','product.html':'shop','search.html':'search','wishlist.html':'wish','cart.html':'bag','checkout.html':'bag'};
  var navKey=navMap[here]; if(navKey){ document.querySelectorAll('.bottom-nav a').forEach(function(a){ if(a.getAttribute('data-nav')===navKey) a.classList.add('active'); }); }
  SG_bindHeaderSearch();
  // reveal on scroll
  var io=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add('visible'); io.unobserve(en.target); } }); }, {threshold:.12});
  document.querySelectorAll('.reveal').forEach(function(el){ io.observe(el); });
});
})();
