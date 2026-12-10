
/* Homepage rendering */
window.renderHomeGrids=function(){
  var P = window.SG_PRODUCTS||[];
  function grid(el, list){ var n=document.getElementById(el); if(n) n.innerHTML=list.map(function(p){ return '<div class="col-6 col-md-4 col-lg-3">'+productCard(p)+'</div>'; }).join(''); }
  grid('bestGrid', P.filter(function(p){return p.bestSeller;}).slice(0,8));
  grid('newGrid', P.filter(function(p){return p.new;}).slice(0,4));
  grid('saleGrid', P.filter(function(p){return p.sale;}).slice(0,8));
  grid('freqGrid', P.slice(0,4));
  var cg=document.getElementById('catGrid');
  if(cg){ var imgs={skincare:0,facewash:1,serum:5,moisturizer:3,sunscreen:4,makeup:8,lipstick:7,foundation:9,bodycare:13,haircare:14,perfume:18};
    cg.innerHTML=Object.keys(SG_CATEGORIES).map(function(k){ var ps=P.filter(function(p){return p.category===k;}); return '<div class="col-6 col-md-4 col-lg-3"><a class="cat-card d-block" href="category.html?cat='+k+'"><img loading="lazy" src="'+(ps[0]?ps[0].images[0]:FALLBACK_IMG)+'" alt="'+SG_CATEGORIES[k]+'"><h3>'+SG_CATEGORIES[k]+'</h3><p>'+bn(ps.length)+'টি পণ্য</p></a></div>'; }).join(''); }
  var rg=document.getElementById('recentGrid');
  if(rg && SG.recent.length){ rg.innerHTML=SG.recent.map(function(id){ var p=getProduct(id); return p?'<div class="col-6 col-md-3">'+productCard(p)+'</div>':''; }).join(''); document.getElementById('recentSec').style.display='block'; }
  if(window.Swiper && document.querySelector('.heroSwiper') && !window._swiperInit){ window._swiperInit=true; new Swiper('.heroSwiper',{loop:true,autoplay:{delay:5000},pagination:{el:'.swiper-pagination',clickable:true}}); }
};
document.addEventListener('DOMContentLoaded', function(){ renderHomeGrids(); });
