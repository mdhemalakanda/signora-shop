
/* Shop / category / search shared filtering */
var SG_STATE={q:'',cat:'',brand:'',skin:'',concern:'',min:0,max:5000,avail:'',discount:false,rating:0,sort:'popular',page:1,per:12};
function getParams(){ var u=new URLSearchParams(location.search); SG_STATE.cat=u.get('cat')||window.__PRESET_CAT||''; SG_STATE.q=u.get('q')||''; if(u.get('filter')==='best') SG_STATE.sort='popular'; if(u.get('filter')==='sale') SG_STATE.discount=true; if(u.get('filter')==='new') SG_STATE.sort='newest'; }
function filtered(){
  var list=(window.SG_PRODUCTS||[]).slice();
  if(SG_STATE.cat) list=list.filter(function(p){ return p.category===SG_STATE.cat; });
  if(SG_STATE.q) list=list.filter(function(p){ return p.name.includes(SG_STATE.q)||p.categoryBn.includes(SG_STATE.q)||p.brand.includes(SG_STATE.q)||p.tags.join(' ').includes(SG_STATE.q); });
  if(SG_STATE.brand) list=list.filter(function(p){ return p.brand===SG_STATE.brand; });
  if(SG_STATE.skin) list=list.filter(function(p){ return (p.skinType||'').split(', ').indexOf(SG_STATE.skin)>=0; });
  if(SG_STATE.concern) list=list.filter(function(p){ return (p.concern||'').split(', ').indexOf(SG_STATE.concern)>=0; });
  if(SG_STATE.avail==='in') list=list.filter(function(p){ return p.stock; });
  if(SG_STATE.avail==='out') list=list.filter(function(p){ return !p.stock; });
  if(SG_STATE.discount) list=list.filter(function(p){ return discountPct(p)>0; });
  if(SG_STATE.rating) list=list.filter(function(p){ return p.rating>=SG_STATE.rating; });
  list=list.filter(function(p){ return p.price>=SG_STATE.min && p.price<=SG_STATE.max; });
  if(SG_STATE.sort==='low') list.sort(function(a,b){ return a.price-b.price; });
  if(SG_STATE.sort==='high') list.sort(function(a,b){ return b.price-a.price; });
  if(SG_STATE.sort==='rating') list.sort(function(a,b){ return (b.rating||0)-(a.rating||0); });
  if(SG_STATE.sort==='newest') list.sort(function(a,b){ return (b.new?1:0)-(a.new?1:0) || b.id-a.id; });
  if(SG_STATE.sort==='popular') list.sort(function(a,b){ return b.reviewCount-a.reviewCount; });
  return list;
}
function renderShop(){
  var list=filtered(); var total=list.length;
  var cnt=document.getElementById('prodCount'); if(cnt) cnt.textContent=bn(total)+'টি পণ্য পাওয়া গেছে';
  var pages=Math.max(1, Math.ceil(total/SG_STATE.per)); if(SG_STATE.page>pages) SG_STATE.page=pages;
  var slice=list.slice(0, SG_STATE.page*SG_STATE.per);
  var grid=document.getElementById('shopGrid');
  if(grid){ grid.innerHTML = slice.length? slice.map(function(p){ return '<div class="col-6 col-md-4 col-xl-3">'+productCard(p)+'</div>'; }).join('') : '<div class="col-12"><div class="empty"><div class="ic"><i class="fa-solid fa-magnifying-glass"></i></div><h3>কোনো পণ্য পাওয়া যায়নি</h3><p>অন্য ক্যাটাগরি বা ফিল্টার চেষ্টা করুন।</p><button class="btn btn-primary" onclick="clearFilters()">সব ফিল্টার মুছুন</button></div></div>'; }
  var more=document.getElementById('loadMore'); if(more) more.style.display = (SG_STATE.page*SG_STATE.per < total)?'inline-block':'none';
  var chips=document.getElementById('activeChips'); if(chips){ var c=[]; if(SG_STATE.cat) c.push(['ক্যাটাগরি: '+SG_CATEGORIES[SG_STATE.cat],'cat']); if(SG_STATE.brand) c.push(['ব্র্যান্ড: '+SG_STATE.brand,'brand']); if(SG_STATE.skin) c.push([SG_STATE.skin,'skin']); if(SG_STATE.concern) c.push([SG_STATE.concern,'concern']); if(SG_STATE.discount) c.push(['ছাড় আছে','discount']); if(SG_STATE.q) c.push(['খোঁজা: '+SG_STATE.q,'q']); chips.innerHTML=c.map(function(x){ return '<span class="chip">'+x[0]+'<button onclick="clearOne(\''+x[1]+'\')" aria-label="মুছুন" aria-label="সরান"><i class="fa-solid fa-xmark"></i></button></span>'; }).join(''); }
}
window.rebuildCatList=function(){ var sb=document.getElementById('catList'); if(!sb) return; sb.innerHTML=Object.keys(SG_CATEGORIES).map(function(k){ var n=SG_PRODUCTS.filter(function(p){return p.category===k;}).length; return '<label><input type="radio" name="catf" data-filter="cat" value="'+k+'" '+(SG_STATE.cat===k?'checked':'')+'> '+SG_CATEGORIES[k]+' <span style="color:var(--muted)">('+bn(n)+')</span></label>'; }).join('')+'<label><input type="radio" name="catf" data-filter="cat" value="" '+(SG_STATE.cat?'':'checked')+'> সব ক্যাটাগরি</label>'; sb.querySelectorAll('input').forEach(function(el){ el.addEventListener('change', function(){ SG_STATE.cat=el.value; SG_STATE.page=1; renderShop(); }); }); };
window.clearOne=function(k){ if(k==='cat') SG_STATE.cat=''; if(k==='brand') SG_STATE.brand=''; if(k==='skin') SG_STATE.skin=''; if(k==='concern') SG_STATE.concern=''; if(k==='discount') SG_STATE.discount=false; if(k==='q') SG_STATE.q=''; SG_STATE.page=1; syncFilterUI(); renderShop(); };
window.clearFilters=function(){ SG_STATE.brand='';SG_STATE.skin='';SG_STATE.concern='';SG_STATE.discount=false;SG_STATE.rating=0;SG_STATE.avail='';SG_STATE.min=0;SG_STATE.max=5000;SG_STATE.page=1; syncFilterUI(); renderShop(); toast('সব ফিল্টার মুছে ফেলা হয়েছে'); };
function syncFilterUI(){ ['brand','skin','concern','avail','rating'].forEach(function(k){ var els=document.querySelectorAll('[data-filter="'+k+'"]'); els.forEach(function(el){ if(el.type==='checkbox') el.checked = (k==='discount')? SG_STATE.discount : false; else el.checked = (SG_STATE[k]==el.value && el.value!==''); if(el.tagName==='SELECT') el.value=SG_STATE[k]||''; }); }); var mn=document.getElementById('minPrice'); if(mn) mn.value=SG_STATE.min; var mx=document.getElementById('maxPrice'); if(mx) mx.value=SG_STATE.max; var s=document.getElementById('sortSel'); if(s) s.value=SG_STATE.sort; var dc=document.getElementById('discountChk'); if(dc) dc.checked=SG_STATE.discount; var tpR=document.getElementById('tpRange'); if(tpR) tpR.value=SG_STATE.max; var tpMn=document.getElementById('tpMin'); if(tpMn) tpMn.value=SG_STATE.min; var tpMx=document.getElementById('tpMax'); if(tpMx) tpMx.value=SG_STATE.max; var tpL=document.getElementById('tpLabel'); if(tpL) tpL.textContent='সর্বোচ্চ '+fmt(SG_STATE.max); }
document.addEventListener('DOMContentLoaded', function(){
  getParams();
  document.querySelectorAll('[data-filter]').forEach(function(el){ el.addEventListener('change', function(){ var k=el.dataset.filter; if(k==='discount'){ SG_STATE.discount=el.checked; } else { SG_STATE[k]=el.value; } SG_STATE.page=1; renderShop(); }); });
  var mn=document.getElementById('minPrice'), mx=document.getElementById('maxPrice');
  if(mn) mn.addEventListener('change', function(){ SG_STATE.min=Number(mn.value)||0; SG_STATE.page=1; renderShop(); });
  if(mx) mx.addEventListener('change', function(){ SG_STATE.max=Number(mx.value)||5000; SG_STATE.page=1; renderShop(); });
  var s=document.getElementById('sortSel'); if(s) s.addEventListener('change', function(){ SG_STATE.sort=s.value; renderShop(); });
  var lm=document.getElementById('loadMore'); if(lm) lm.addEventListener('click', function(){ SG_STATE.page++; renderShop(); });
  // top price widget (Unimart-style toolbar above the grid)
  var tpR=document.getElementById('tpRange'), tpMn=document.getElementById('tpMin'), tpMx=document.getElementById('tpMax'), tpA=document.getElementById('tpApply');
  if(tpR) tpR.addEventListener('input', function(){ SG_STATE.max=Number(tpR.value)||5000; if(tpMx) tpMx.value=SG_STATE.max; var l=document.getElementById('tpLabel'); if(l) l.textContent='সর্বোচ্চ '+fmt(SG_STATE.max); SG_STATE.page=1; renderShop(); });
  if(tpA) tpA.addEventListener('click', function(){ SG_STATE.min=Number(tpMn&&tpMn.value)||0; SG_STATE.max=Number(tpMx&&tpMx.value)||5000; if(SG_STATE.max<SG_STATE.min){ var t=SG_STATE.min; SG_STATE.min=SG_STATE.max; SG_STATE.max=t; } SG_STATE.page=1; syncFilterUI(); renderShop(); });
  rebuildCatList();
  var title=document.getElementById('shopTitle'); if(title && SG_STATE.cat) title.textContent=SG_CATEGORIES[SG_STATE.cat];
  var qEl=document.getElementById('searchKeyword'); if(qEl && SG_STATE.q) qEl.textContent='“'+SG_STATE.q+'”';
  syncFilterUI(); renderShop();
});
