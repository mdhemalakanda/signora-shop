
/* Signora API — local Strapi 5 backend (http://127.0.0.1:1337).
   Frontend is served from http://127.0.0.1:8000 (CORS allows only 8000).
   All prices/stock/discounts/totals come from the server. If the server is
   unreachable, the local products.js data is used for BROWSING ONLY and
   checkout stays blocked (see the offline banner). COD only. */
(function(){
"use strict";
var API_ORIGIN = 'http://127.0.0.1:1337';
var API_BASE = API_ORIGIN + '/api';
var COD_NOTE = 'পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।';

function req(method, path, body, auth){
  var ctrl = null, timer = null;
  try { ctrl = new AbortController(); timer = setTimeout(function(){ ctrl.abort(); }, 8000); }
  catch(e){ ctrl = null; }
  var headers = { 'Content-Type': 'application/json' };
  var tok = null;
  try { tok = localStorage.getItem('sg_token'); } catch(e){}
  if(auth !== false && tok) headers['Authorization'] = 'Bearer ' + tok;
  var opts = { method: method, headers: headers };
  if(ctrl) opts.signal = ctrl.signal;
  if(body !== undefined && body !== null) opts.body = JSON.stringify(body);
  return fetch(API_BASE + path, opts).then(function(r){
    if(timer) clearTimeout(timer);
    return r.json().catch(function(){ return {}; }).then(function(j){
      if(!r.ok){
        var m = (j && j.error && j.error.message) || ('সার্ভার ত্রুটি (' + r.status + ')');
        var err = new Error(m); err.status = r.status; throw err;
      }
      return j;
    });
  }).catch(function(e){
    if(timer) clearTimeout(timer);
    if(e && e.name === 'AbortError') throw new Error('সার্ভারের উত্তর পেতে দেরি হচ্ছে — আবার চেষ্টা করুন।');
    if(e && e.status) throw e;
    var ne = new Error('NETWORK'); ne.cause = e; throw ne;
  });
}
function apiGet(path){ return req('GET', path); }
function apiPost(path, body, auth){ return req('POST', path, body, auth); }

function absUrl(u){
  if(!u) return null;
  if(/^https?:\/\//.test(u)) return u;
  return API_ORIGIN + u;
}
function mapProduct(p){
  var media = (p.images || []).map(function(im){ return absUrl(im.url); }).filter(Boolean);
  var imgs = media.length ? media : (p.imageUrls || []).slice();
  if(!imgs.length) imgs = [window.FALLBACK_IMG || ''];
  var variants = (p.variants || []).map(function(v){
    return { id: v.id, type: v.type, label: v.label,
      price: (v.price != null ? v.price : p.price),
      stock: (v.stock != null ? v.stock : 0) };
  });
  var grouped = {}, order = [];
  variants.forEach(function(v){
    if(!grouped[v.type]){ grouped[v.type] = { type: v.type, options: [] }; order.push(grouped[v.type]); }
    var opt = v.label;
    if(opt.indexOf(v.type + ': ') === 0) opt = opt.slice(v.type.length + 2);
    grouped[v.type].options.push(opt);
  });
  var rows = {};
  variants.forEach(function(v){ rows[v.label] = { price: v.price, stock: v.stock, type: v.type }; });
  var cat = p.category || {}, br = p.brandRef || {};
  // Product-level stock decides the "out of stock" display. Note: the seed has
  // p11/p33 with product stock 0 but variant stock 50, while the order endpoint
  // only checks variant stock — the frontend follows the product stock flag
  // (as in the original catalogue) and the backend still enforces per-variant
  // stock at order time.
  var stock = (p.stock || 0);
  return {
    id: (p.legacyId != null ? p.legacyId : p.id),
    documentId: p.documentId,
    name: p.name, slug: p.slug,
    category: cat.slug || 'skincare', categoryBn: cat.name || '',
    brand: br.name || p.brand || 'সিগনোরা',
    short: p.shortDescription || '', full: p.description || p.shortDescription || '',
    price: p.price, oldPrice: p.oldPrice || 0,
    images: imgs, rating: null, reviewCount: 0,
    sku: p.sku || '', stock: stock,
    skinType: p.skinType || '', concern: p.concern || '',
    tags: p.tags || [],
    featured: !!p.isFeatured, bestSeller: !!p.isBestSeller,
    new: !!p.isNew, sale: !!p.isOnSale,
    variants: order, variantRows: rows,
    ingredients: p.ingredients || '', howTo: p.howTo || ''
  };
}
function applySiteSetting(s){
  if(!s || !window.SIGNORA_CONFIG) return;
  var c = window.SIGNORA_CONFIG;
  if(s.deliveryInsideDhaka != null && s.deliveryOutsideDhaka != null && s.freeDeliveryAbove != null){
    c.delivery = { insideDhaka: s.deliveryInsideDhaka, outsideDhaka: s.deliveryOutsideDhaka,
      freeAbove: s.freeDeliveryAbove, insideLabel: 'ঢাকার ভিতরে', outsideLabel: 'ঢাকার বাইরে' };
  }
  if(s.announcement) c.announcement = s.announcement;
  if(s.brandNameBn) c.brandNameBn = s.brandNameBn;
  if(s.brandNameEn) c.brandNameEn = s.brandNameEn;
  if(s.taglineBn) c.taglineBn = s.taglineBn;
  if(s.phone || s.email || s.address || s.hours){
    c.contact = c.contact || {};
    if(s.phone) c.contact.phone = s.phone;
    if(s.email) c.contact.email = s.email;
    if(s.address) c.contact.address = s.address;
    if(s.hours) c.contact.hours = s.hours;
  }
}
function showOfflineBanner(){
  if(document.querySelector('.api-offline-banner')) return;
  if(!document.body) return;
  var d = document.createElement('div');
  d.className = 'api-offline-banner';
  d.textContent = 'সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না — এখন দেখানো দাম ও স্টক যাচাই করা হয়নি (ডেমো ডেটা)। ব্রাউজ করা যাবে, কিন্তু অর্ডার করা যাবে না।';
  document.body.insertBefore(d, document.body.firstChild);
}

var API = {
  BASE: API_BASE, ORIGIN: API_ORIGIN, COD_NOTE: COD_NOTE,
  online: null, ready: null,
  showOfflineBanner: showOfflineBanner,
  variantRow: function(p, label){ if(!p || !p.variantRows) return null; return p.variantRows[label] || null; },
  variantPrice: function(p, label){ var r = API.variantRow(p, label); return r ? r.price : null; },
  get: apiGet, post: apiPost,
  validateCoupon: function(code, subtotal){ return apiPost('/coupons/validate', { code: code, subtotal: subtotal }, false); },
  createOrder: function(payload){ return apiPost('/orders', { data: payload }, false); },
  trackOrder: function(num, phone){ return apiGet('/orders/track?orderNumber=' + encodeURIComponent(num) + '&phone=' + encodeURIComponent(phone)); },
  cancelOrder: function(num, phone){ return apiPost('/orders/' + encodeURIComponent(num) + '/cancel', { data: { phone: phone } }, false); },
  getReviews: function(slug){ return apiGet('/products/' + encodeURIComponent(slug) + '/reviews'); },
  submitReview: function(d){ return apiPost('/reviews', { data: d }, false); },
  subscribe: function(email){ return apiPost('/newsletter-subscribers/subscribe', { data: { email: email } }, false); },
  sendContact: function(d){ return apiPost('/contact-messages', { data: d }, false); },
  login: function(identifier, password){ return apiPost('/auth/local', { identifier: identifier, password: password }, false); },
  register: function(username, email, password){ return apiPost('/auth/local/register', { username: username, email: email, password: password }, false); },
  myOrders: function(){ return apiGet('/orders/mine'); },
  getBlogPosts: function(){ return apiGet('/blog-posts?populate=featuredImage&pagination%5BpageSize%5D=50&sort=publishedAt:desc'); },
  getBlogPostBySlug: function(slug){ return apiGet('/blog-posts?populate=featuredImage&filters%5Bslug%5D%5B%24eq%5D=' + encodeURIComponent(slug)); },
  blogImg: function(p){
    var f = p && p.featuredImage;
    var u = null;
    if(f){
      if(typeof f === 'string') u = f;
      else u = f.url || (f.data && (f.data.url || (f.data.attributes && f.data.attributes.url))) || (f.attributes && f.attributes.url) || null;
    }
    if(!u) return window.FALLBACK_IMG || '';
    return absUrl(u);
  },
  blogDate: function(p){
    try { return new Date(p.publishedAt || p.createdAt).toLocaleDateString('bn-BD', {day:'numeric', month:'long', year:'numeric'}); }
    catch(e){ return ''; }
  },
  blogCardHTML: function(p){
    var esc = function(s){ return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); };
    return '<div class="col-md-4"><article class="blog-card reveal visible"><img loading="lazy" src="' + esc(API.blogImg(p)) + '" alt="' + esc(p.title || '') + '"><div class="body"><small style="color:var(--muted)">' + esc(API.blogDate(p)) + '</small><h3 style="font-size:1.1rem;margin-top:6px">' + esc(p.title || '') + '</h3><p style="color:var(--muted)">' + esc(p.summary || '') + '</p><a href="blog-details.html?slug=' + encodeURIComponent(p.slug || '') + '" class="fw-bold" style="color:var(--maroon)">আরও পড়ুন <i class="fa-solid fa-arrow-right"></i></a></div></article></div>';
  },
  richtextToHTML: function(blocks){
    var esc = function(s){ return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); };
    var inline = function(children){
      return (children || []).map(function(n){
        if(n.type === 'link') return '<a href="' + esc(n.url || '#') + '">' + inline(n.children) + '</a>';
        var t = esc(n.text == null ? '' : n.text);
        if(n.bold) t = '<strong>' + t + '</strong>';
        if(n.italic) t = '<em>' + t + '</em>';
        if(n.underline) t = '<u>' + t + '</u>';
        if(n.strikethrough) t = '<del>' + t + '</del>';
        if(n.code) t = '<code>' + t + '</code>';
        return t;
      }).join('');
    };
    if(typeof blocks === 'string'){
      if(/<[a-z][\s\S]*>/i.test(blocks)) return blocks;
      return blocks.split(/\n\s*\n/).filter(function(s){ return s.trim(); }).map(function(s){ return '<p>' + esc(s) + '</p>'; }).join('');
    }
    if(!Array.isArray(blocks)) return '';
    return blocks.map(function(b){
      if(!b || !b.type) return '';
      if(b.type === 'paragraph') return '<p>' + inline(b.children) + '</p>';
      if(b.type === 'heading') return '<h' + (b.level || 2) + '>' + inline(b.children) + '</h' + (b.level || 2) + '>';
      if(b.type === 'quote') return '<blockquote>' + inline(b.children) + '</blockquote>';
      if(b.type === 'code') return '<pre><code>' + inline(b.children) + '</code></pre>';
      if(b.type === 'list'){
        var tag = (b.format === 'ordered') ? 'ol' : 'ul';
        var items = (b.children || []).map(function(li){ return '<li>' + inline(li.children) + '</li>'; }).join('');
        return '<' + tag + '>' + items + '</' + tag + '>';
      }
      if(b.type === 'image'){
        var im = b.image || {};
        return '<p><img src="' + esc(absUrl(im.url || '')) + '" alt="' + esc(im.alternativeText || '') + '" class="img-fluid rounded-4"></p>';
      }
      return '';
    }).join('');
  }
};

function init(){
  return Promise.all([
    req('GET', '/products?pagination%5BpageSize%5D=100&populate=category,brandRef,images,variants', null, false),
    req('GET', '/categories?pagination%5BpageSize%5D=50&sort=sortOrder:asc', null, false).catch(function(){ return null; }),
    req('GET', '/site-setting', null, false).catch(function(){ return null; })
  ]).then(function(res){
    var prods = res[0];
    if(!prods || !Array.isArray(prods.data)) throw new Error('no products');
    window.SG_PRODUCTS = prods.data.map(mapProduct);
    if(res[1] && Array.isArray(res[1].data) && res[1].data.length){
      var cats = {};
      res[1].data.forEach(function(c){ if(c.slug) cats[c.slug] = c.name; });
      window.SG_CATEGORIES = cats;
    }
    if(res[2] && res[2].data) applySiteSetting(res[2].data);
    API.online = true;
    try { document.dispatchEvent(new CustomEvent('sg-api-ready')); } catch(e){}
    if(window.SG_rerenderAll) window.SG_rerenderAll();
    return true;
  }).catch(function(){
    API.online = false;
    showOfflineBanner();
    try { document.dispatchEvent(new CustomEvent('sg-api-offline')); } catch(e){}
    return false;
  });
}
API.ready = init();
window.SG_API = API;
})();
