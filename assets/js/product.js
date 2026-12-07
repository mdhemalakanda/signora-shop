
/* Product detail */
var CUR=null, SEL={variant:'', qty:1};
document.addEventListener('DOMContentLoaded', function(){
  var id=new URLSearchParams(location.search).get('id')||'1'; CUR=getProduct(id)||SG_PRODUCTS[0];
  addRecent(CUR.id);
  document.getElementById('pName').textContent=CUR.name;
  document.getElementById('pCat').textContent=CUR.categoryBn+' • '+CUR.brand;
  document.getElementById('pStars').innerHTML=stars(CUR.rating)+' '+bn(CUR.rating)+' ('+bn(CUR.reviewCount)+'টি মতামত)';
  document.getElementById('pSku').textContent='এসকেইউ: '+CUR.sku;
  document.getElementById('pPrice').innerHTML='<span class="price" style="font-size:1.6rem">'+fmt(CUR.price)+'</span>'+(CUR.oldPrice?'<span class="old-price">'+fmt(CUR.oldPrice)+'</span> <span class="badge-sale" style="position:static">-'+bn(discountPct(CUR))+'% ছাড়</span>':'');
  document.getElementById('pShort').textContent=CUR.short;
  document.getElementById('pStock').innerHTML=CUR.stock?'<span style="color:var(--green);font-weight:700"><i class="fa-solid fa-circle-check"></i> স্টকে আছে</span>':'<span style="color:var(--red);font-weight:700"><i class="fa-solid fa-circle-xmark"></i> স্টক শেষ</span>';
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
  else { vb.innerHTML='<p style="color:var(--muted)">এই পণ্যের কোনো ভিন্ন শেড/সাইজ নেই।</p>'; }
  document.getElementById('wishBtn').classList.toggle('active', SG.wish.includes(CUR.id));
  document.getElementById('wishBtn').onclick=function(){ toggleWish(CUR.id); this.classList.toggle('active', SG.wish.includes(CUR.id)); };
  document.getElementById('addBtn').onclick=function(){ if(!CUR.stock){ toast('দুঃখিত, পণ্যটি স্টকে নেই'); return; } addToCart(CUR.id, SEL.qty, SEL.variant); };
  document.getElementById('buyBtn').onclick=function(){ if(!CUR.stock){ toast('দুঃখিত, পণ্যটি স্টকে নেই'); return; } addToCartSilent(CUR.id, SEL.qty, SEL.variant); location.href='checkout.html'; };
  var rel=document.getElementById('relGrid'); if(rel) rel.innerHTML=SG_PRODUCTS.filter(function(p){ return p.category===CUR.category && p.id!==CUR.id; }).slice(0,4).map(function(p){ return '<div class="col-6 col-md-3">'+productCard(p)+'</div>'; }).join('') || SG_PRODUCTS.filter(function(p){return p.id!==CUR.id;}).slice(0,4).map(function(p){ return '<div class="col-6 col-md-3">'+productCard(p)+'</div>'; }).join('');
  var fbt=document.getElementById('fbtGrid'); if(fbt) fbt.innerHTML=SG_PRODUCTS.filter(function(p){ return p.id!==CUR.id; }).slice(0,3).map(function(p){ return '<div class="col-6 col-md-4">'+productCard(p)+'</div>'; }).join('');
  renderReviews();
});
window.addToCartSilent=function(id,qty,variant){ var cart=SG.cart; var ex=cart.find(function(c){ return c.id===Number(id)&&(c.variant||'')===(variant||''); }); if(ex) ex.qty+=qty; else cart.push({id:Number(id),qty:qty,variant:variant||''}); SG.cart=cart; updateBadges(); renderMiniCart(); };
window.setMain=function(el,i){ window._mi=i; document.getElementById('pMain').src=CUR.images[i]; document.querySelectorAll('.thumb').forEach(function(t){ t.classList.remove('active'); }); el.classList.add('active'); };
window.pickVariant=function(el,v){ SEL.variant=v; document.querySelectorAll('#variantBox .size-pill').forEach(function(b){ b.classList.remove('active'); }); el.classList.add('active'); document.getElementById('selVariant').textContent='নির্বাচিত: '+v; };
window.chQty=function(d){ SEL.qty=Math.max(1, Math.min(10, SEL.qty+d)); document.getElementById('qtyVal').textContent=bn(SEL.qty); };
function renderReviews(){
  var box=document.getElementById('reviewList'); if(!box) return;
  var saved=JSON.parse(localStorage.getItem('sg_reviews_'+CUR.id)||'[]');
  var demo=[{n:'তানিয়া আহমেদ',r:5,t:'খুব ভালো পণ্য, প্যাকেজিংও সুন্দর। ডেলিভারি দ্রুত পেয়েছি।'},{n:'নুসরাত জাহান',r:4,t:'দাম অনুযায়ী মান ভালো। নিয়মিত ব্যবহার করছি।'}];
  var all=demo.concat(saved);
  box.innerHTML=all.map(function(r){ return '<div class="border rounded p-3 mb-2"><div class="stars">'+stars(r.r)+'</div><strong>'+r.n+'</strong><p class="mb-0">'+r.t+'</p></div>'; }).join('');
}
window.submitReview=function(e){ e.preventDefault(); var n=document.getElementById('rvName').value.trim(), t=document.getElementById('rvText').value.trim(); if(!n||!t){ toast('নাম ও মতামত লিখুন'); return; } var saved=JSON.parse(localStorage.getItem('sg_reviews_'+CUR.id)||'[]'); saved.unshift({n:n,r:5,t:t}); localStorage.setItem('sg_reviews_'+CUR.id, JSON.stringify(saved)); renderReviews(); toast('ধন্যবাদ! আপনার মতামত সংরক্ষিত হয়েছে।'); e.target.reset(); };
