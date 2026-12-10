

/* Product detail — catalogue data from the Strapi API (via window.SG_PRODUCTS);
   approved reviews are loaded from the API; new reviews are submitted to the API
   and appear only after moderation. Prices/stock come from the server. */
var CUR=null, SEL={variant:'', qty:1};
window.renderProductDetail=function(){
  var id=new URLSearchParams(location.search).get('id')||'1';
  CUR=getProduct(id)||window.SG_PRODUCTS[0];
  if(!CUR) return;
  addRecent(CUR.id);
  document.getElementById('pName').textContent=CUR.name;
  document.getElementById('pCat').textContent=CUR.categoryBn+' • '+CUR.brand;
  document.getElementById('pStars').innerHTML=CUR.rating?stars(CUR.rating)+' '+bn(CUR.rating)+' ('+bn(CUR.reviewCount)+'টি মতামত)':'মতামত নেই';
  document.getElementById('pSku').textContent='এসকেইউ: '+CUR.sku;
  document.getElementById('pShort').textContent=CUR.short;
  document.getElementById('pDesc').textContent=CUR.full;
  document.getElementById('pIng').textContent=CUR.ingredients;
  document.getElementById('pHow').textContent=CUR.howTo;
  document.getElementById('pMain').src=CUR.images[0]; document.getElementById('pMain').alt=CUR.name;
  document.getElementById('pThumbs').innerHTML=CUR.images.map(function(src,i){ return '<img class="thumb'+(i===0?' active':'')+'" src="'+src+'" alt="'+CUR.name+' ছবি '+bn(i+1)+'" onclick="setMain(this,'+i+')">'; }).join('');
  document.getElementById('pMain').onclick=function(){ document.getElementById('lbImg').src=CUR.images[window._mi||0]; document.getElementById('lightbox').classList.add('open'); };
  window._mi=0;
  var vb=document.getElementById('variantBox');
  if(CUR.variants && CUR.variants.length){ var v=CUR.variants[0]; SEL.variant=v.type+': '+v.options[0];
    vb.innerHTML='<label class="form-label">'+v.type+' নির্বাচন করুন</label><div class="d-flex gap-2 flex-wrap">'+v.options.map(function(o,i){ return '<button type="button" class="size-pill'+(i===0?' active':'')+'" onclick="pickVariant(this,\''+v.type+': '+o+'\')">'+o+'</button>'; }).join('')+'</div>'; }
  else { SEL.variant=''; vb.innerHTML='<p style="color:var(--muted)">এই পণ্যের কোনো ভিন্ন শেড/সাইজ নেই।</p>'; }
  document.getElementById('selVariant').textContent=SEL.variant?('নির্বাচিত: '+SEL.variant):'';
  var wb=document.getElementById('wishBtn');
  wb.classList.toggle('active', SG.wish.includes(CUR.id));
  wb.onclick=function(){ toggleWish(CUR.id); this.classList.toggle('active', SG.wish.includes(CUR.id)); };
  document.getElementById('addBtn').onclick=function(){ if(!CUR.stock){ toast('দুঃখিত, পণ্যটি স্টকে নেই'); return; } addToCart(CUR.id, SEL.qty, SEL.variant); };
  document.getElementById('buyBtn').onclick=function(){ if(!CUR.stock){ toast('দুঃখিত, পণ্যটি স্টকে নেই'); return; } addToCartSilent(CUR.id, SEL.qty, SEL.variant); location.href='checkout.html'; };
  var rel=document.getElementById('relGrid'); if(rel) rel.innerHTML=SG_PRODUCTS.filter(function(p){ return p.category===CUR.category && p.id!==CUR.id; }).slice(0,4).map(function(p){ return '<div class="col-6 col-md-3">'+productCard(p)+'</div>'; }).join('') || SG_PRODUCTS.filter(function(p){return p.id!==CUR.id;}).slice(0,4).map(function(p){ return '<div class="col-6 col-md-3">'+productCard(p)+'</div>'; }).join('');
  var fbt=document.getElementById('fbtGrid'); if(fbt) fbt.innerHTML=SG_PRODUCTS.filter(function(p){ return p.id!==CUR.id; }).slice(0,3).map(function(p){ return '<div class="col-6 col-md-4">'+productCard(p)+'</div>'; }).join('');
  updatePriceStock();
  loadReviews();
};
function updatePriceStock(){
  if(!CUR) return;
  var vr=SEL.variant?(window.SG_API?SG_API.variantRow(CUR,SEL.variant):null):null;
  var price=vr?vr.price:CUR.price;
  document.getElementById('pPrice').innerHTML='<span class="price" style="font-size:1.6rem">'+fmt(price)+'</span>'+(CUR.oldPrice?'<span class="old-price">'+fmt(CUR.oldPrice)+'</span> <span class="badge-sale" style="position:static">-'+bn(discountPct(CUR))+'% ছাড়</span>':'');
  var inStock=!!CUR.stock && (vr?((vr.stock||0)>0):true);
  document.getElementById('pStock').innerHTML=inStock?'<span style="color:var(--green);font-weight:700"><i class="fa-solid fa-circle-check"></i> স্টকে আছে</span>':'<span style="color:var(--red);font-weight:700"><i class="fa-solid fa-circle-xmark"></i> স্টক শেষ</span>';
  var ab=document.getElementById('addBtn'); if(ab) ab.disabled=!inStock;
  var bb=document.getElementById('buyBtn'); if(bb) bb.disabled=!inStock;
}
function loadReviews(){
  var box=document.getElementById('reviewList'); if(!box || !CUR) return;
  box.innerHTML='<p style="color:var(--muted)">মতামত লোড হচ্ছে…</p>';
  if(!window.SG_API){ box.innerHTML='<p style="color:var(--muted)">সার্ভারের সাথে সংযোগ নেই — মতামত দেখা যাচ্ছে না।</p>'; return; }
  SG_API.ready.then(function(ok){
    if(!ok){ box.innerHTML='<p style="color:var(--muted)">সার্ভারের সাথে সংযোগ নেই — মতামত দেখা যাচ্ছে না।</p>'; return null; }
    return SG_API.getReviews(CUR.slug);
  }).then(function(res){
    if(!res) return;
    var list=res.data||[];
    if(!list.length){ box.innerHTML='<p style="color:var(--muted)">এখনো কোনো মতামত নেই। প্রথম মতামত দিন!</p>'; return; }
    box.innerHTML=list.map(function(r){
      return '<div class="border rounded p-3 mb-2"><div class="stars">'+stars(r.rating||5)+'</div><strong>'+(r.authorName||'গ্রাহক')+'</strong>'+(r.title?'<div>'+r.title+'</div>':'')+'<p class="mb-0">'+(r.comment||'')+'</p></div>';
    }).join('');
  }).catch(function(){
    box.innerHTML='<p style="color:var(--muted)">মতামত লোড করা যায়নি — পরে আবার চেষ্টা করুন।</p>';
  });
}
window.addToCartSilent=function(id,qty,variant){ var p=getProduct(id); if(p && !variant && p.variants && p.variants.length){ variant=p.variants[0].type+': '+p.variants[0].options[0]; } var cart=SG.cart; var ex=cart.find(function(c){ return c.id===Number(id)&&(c.variant||'')===(variant||''); }); if(ex) ex.qty+=qty; else cart.push({id:Number(id),qty:qty,variant:variant||''}); SG.cart=cart; updateBadges(); renderMiniCart(); };
window.setMain=function(el,i){ window._mi=i; document.getElementById('pMain').src=CUR.images[i]; document.querySelectorAll('.thumb').forEach(function(t){ t.classList.remove('active'); }); el.classList.add('active'); };
window.pickVariant=function(el,v){ SEL.variant=v; document.querySelectorAll('#variantBox .size-pill').forEach(function(b){ b.classList.remove('active'); }); el.classList.add('active'); document.getElementById('selVariant').textContent='নির্বাচিত: '+v; updatePriceStock(); };
window.chQty=function(d){ SEL.qty=Math.max(1, Math.min(10, SEL.qty+d)); document.getElementById('qtyVal').textContent=bn(SEL.qty); };
window.submitReview=function(e){
  e.preventDefault();
  var f=e.target;
  var nm=document.getElementById('rvName').value.trim(), t=document.getElementById('rvText').value.trim();
  var rt=document.getElementById('rvRating').value, em=document.getElementById('rvEmail').value.trim();
  if(!nm||!t){ toast('নাম ও মতামত লিখুন'); return; }
  if(!CUR || !CUR.documentId){ toast('সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।'); return; }
  var payload={ product: CUR.documentId, authorName: nm, rating: Number(rt)||5, comment: t };
  if(em) payload.reviewerEmail=em;
  if(!window.SG_API){ toast('সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।'); return; }
  SG_API.ready.then(function(ok){
    if(!ok){ toast('সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।'); return null; }
    return SG_API.submitReview(payload);
  }).then(function(res){
    if(!res) return;
    toast('ধন্যবাদ! আপনার মতামত যাচাইয়ের পর প্রকাশ করা হবে।');
    f.reset(); loadReviews();
  }).catch(function(err){ toast(err && err.message ? err.message : 'মতামত জমা হয়নি — আবার চেষ্টা করুন।'); });
};
document.addEventListener('DOMContentLoaded', function(){ renderProductDetail(); });


