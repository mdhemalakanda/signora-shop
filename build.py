#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build script for Signora Shop — stamps shared header/footer via common.js injection.
Run: python3 build.py   (regenerates all pages, CSS and JS)"""
import os, json, textwrap
ROOT = os.path.dirname(os.path.abspath(__file__))
def w(path, content):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(content)
    print('wrote', path)

# ---------- CSS ----------
CSS = r"""
:root{--primary:#B97883;--primary-dark:#9c5f6a;--maroon:#6E1423;--maroon-dark:#4E0E19;--blush:#F5E8E9;--ivory:#FFFCF8;--white:#fff;--cocoa:#332724;--muted:#817572;--border:#EEE5E2;--champagne:#D9C1A1;--gold:#B9975B;--green:#2E7D32;--red:#C0392B;--radius:14px;--shadow:0 8px 30px rgba(51,39,36,.08);--shadow-sm:0 3px 14px rgba(51,39,36,.07)}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{font-family:'Hind Siliguri','Noto Sans Bengali',system-ui,sans-serif;background:var(--ivory);color:var(--cocoa);font-size:16.5px;line-height:1.75;overflow-x:hidden}
h1,h2,h3,h4,h5{font-family:'Noto Serif Bengali','Hind Siliguri',serif;font-weight:700;line-height:1.4;color:var(--cocoa)}
.section-title{font-family:'Noto Serif Bengali','Hind Siliguri',serif;font-weight:700;letter-spacing:.01em}
.page-hero h1{font-family:'Noto Serif Bengali','Hind Siliguri',serif}
.hero h1{font-family:'Noto Serif Bengali','Hind Siliguri',serif}
.pcard-name{font-family:'Noto Serif Bengali','Hind Siliguri',serif;font-weight:600}
.price{font-family:'Hind Siliguri',sans-serif}
a{color:var(--cocoa);text-decoration:none}
a:hover{color:var(--primary-dark)}
img{max-width:100%}
::selection{background:var(--blush);color:var(--maroon)}
:focus-visible{outline:3px solid var(--champagne);outline-offset:2px}
.btn{border-radius:999px;padding:.65rem 1.6rem;font-weight:600;border:1px solid transparent;transition:.25s}
.btn-primary{background:var(--maroon);border-color:var(--maroon);color:#fff}
.btn-primary:hover,.btn-primary:focus{background:var(--maroon-dark);border-color:var(--maroon-dark);color:#fff;transform:translateY(-1px)}
.btn-rose{background:var(--primary);border-color:var(--primary);color:#fff}
.btn-rose:hover{background:var(--primary-dark);color:#fff}
.btn-outline{background:#fff;border-color:var(--border);color:var(--cocoa)}
.btn-outline:hover{border-color:var(--primary);color:var(--primary-dark)}
.btn-sm{padding:.4rem 1rem;font-size:.9rem}
.section{padding:84px 0}
.section-title{margin-bottom:38px}
.section-title{text-align:center;font-size:clamp(1.7rem,3.4vw,2.3rem)}
.eyebrow{text-align:center;color:var(--primary);font-weight:600;letter-spacing:.08em;font-size:.85rem;text-transform:uppercase}
/* announcement + header */
.announce{background:var(--maroon);color:#FBEFEF;font-size:.9rem;text-align:center;padding:8px 12px}
.announce b{color:#F3D9A4}
.site-header{position:sticky;top:0;z-index:1030;background:rgba(255,252,248,.96);backdrop-filter:blur(8px);border-bottom:1px solid var(--border);transition:.3s}
.site-header.scrolled{box-shadow:0 4px 24px rgba(51,39,36,.08)}
.brand{display:flex;align-items:center;gap:10px}
.brand{display:flex;align-items:center}
.brand img.logo-img{height:54px;width:auto;border-radius:10px;object-fit:cover;object-position:center;display:block;box-shadow:0 2px 10px rgba(51,39,36,.10)}
.footer-logo{max-width:230px;width:100%;height:auto;border-radius:14px;display:block;box-shadow:0 4px 18px rgba(0,0,0,.25)}
.social-icon{width:38px;height:38px;border-radius:50%;border:1px solid #4a3530;display:inline-grid;place-items:center;color:#EADFD9;transition:.2s}
.social-icon:hover{background:var(--maroon);color:#fff;border-color:var(--maroon)}
.brand-name{font-size:1.5rem;font-weight:700;color:var(--maroon);line-height:1.1}
.brand-name small{display:block;font-size:.68rem;letter-spacing:.35em;color:var(--gold);font-weight:600}
.main-nav .nav-link{color:var(--cocoa);font-weight:600;padding:.6rem .8rem;position:relative}
.main-nav .nav-link:hover,.main-nav .nav-link.active{color:var(--maroon)}
.main-nav .nav-link.active::after{content:"";position:absolute;left:.8rem;right:.8rem;bottom:2px;height:2px;background:var(--primary);border-radius:2px}
.header-icon{width:44px;height:44px;border-radius:50%;border:1px solid var(--border);background:#fff;display:inline-grid;place-items:center;position:relative;color:var(--cocoa);transition:.2s;font-size:18px;line-height:1}
.header-icon i{font-size:18px}
.header-icon:hover{border-color:var(--primary);color:var(--maroon)}
.count-badge{position:absolute;top:-5px;right:-5px;background:var(--maroon);color:#fff;font-size:.68rem;min-width:19px;height:19px;border-radius:999px;display:grid;place-items:center;padding:0 4px;font-weight:700}
.search-box{position:relative}
.search-box input{border-radius:999px;border:1px solid var(--border);padding:.55rem 2.6rem .55rem 1.1rem;background:#fff;width:100%}
.search-box input:focus{border-color:var(--primary);box-shadow:0 0 0 3px var(--blush);outline:none}
.search-box button{position:absolute;right:5px;top:50%;transform:translateY(-50%);border:0;background:var(--maroon);color:#fff;width:34px;height:34px;border-radius:50%}
.search-suggest{position:absolute;top:calc(100% + 8px);left:0;right:0;background:#fff;border:1px solid var(--border);border-radius:12px;box-shadow:var(--shadow);z-index:1050;overflow:hidden;display:none}
.search-suggest a{display:flex;gap:10px;align-items:center;padding:9px 12px;border-bottom:1px solid #f6efed}
.search-suggest a:hover{background:var(--blush)}
.search-suggest img{width:42px;height:42px;object-fit:cover;border-radius:8px}
/* mega menu */
.mega{position:relative}
.mega-panel{position:absolute;left:0;top:100%;width:640px;max-width:92vw;background:#fff;border:1px solid var(--border);border-radius:16px;box-shadow:var(--shadow);padding:22px;display:none;z-index:1040}
.mega:hover .mega-panel,.mega:focus-within .mega-panel{display:block}
.mega-panel h6{color:var(--maroon);font-size:.95rem;margin-bottom:10px}
.mega-panel a{display:block;padding:4px 0;color:var(--muted)}
.mega-panel a:hover{color:var(--maroon)}
/* hero */
.hero{background:linear-gradient(105deg,#FBF1F0 0%,#FFF9F4 55%,#F7E9DC 100%);border-radius:0 0 32px 32px;overflow:hidden}
.hero h1{font-size:clamp(2.1rem,4.5vw,3.5rem);line-height:1.3}
.hero h1 span{color:var(--maroon)}
.hero-img{border-radius:24px;object-fit:cover;width:100%;height:480px;box-shadow:var(--shadow)}
.hero-card{position:absolute;bottom:18px;left:18px;background:#fff;border-radius:14px;padding:12px 16px;box-shadow:var(--shadow);display:flex;gap:12px;align-items:center}
.hero-card img{width:52px;height:52px;border-radius:10px;object-fit:cover}
/* category */
.cat-card{background:#fff;border:1px solid var(--border);border-radius:var(--radius);padding:18px 10px;text-align:center;transition:.25s;height:100%}
.cat-card:hover{transform:translateY(-4px);box-shadow:var(--shadow);border-color:var(--champagne)}
.cat-card img{width:100%;height:110px;object-fit:cover;border-radius:10px;margin-bottom:10px}
.cat-card h3{font-size:1rem;margin:0}
.cat-card p{color:var(--muted);font-size:.85rem;margin:2px 0 0}
/* product card */
.pcard{background:#fff;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:.3s;height:100%;display:flex;flex-direction:column;position:relative}
.pcard:hover{transform:translateY(-4px);box-shadow:var(--shadow)}
.pcard-img{position:relative;aspect-ratio:1/1;overflow:hidden;background:#F8F1EE}
.pcard-img img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.pcard:hover .pcard-img img{transform:scale(1.06)}
.pcard-img .img2{position:absolute;inset:0;opacity:0;transition:.4s}
.pcard:hover .img2{opacity:1}
.badge-sale{position:absolute;top:10px;left:10px;background:var(--maroon);color:#fff;font-size:.75rem;padding:3px 9px;border-radius:999px;z-index:2}
.badge-new{position:absolute;top:10px;left:10px;background:var(--green);color:#fff;font-size:.75rem;padding:3px 9px;border-radius:999px;z-index:2}
.badge-best{position:absolute;top:38px;left:10px;background:var(--gold);color:#fff;font-size:.75rem;padding:3px 9px;border-radius:999px;z-index:2}
.wish-btn{position:absolute;top:10px;right:10px;width:36px;height:36px;border-radius:50%;background:#fff;border:1px solid var(--border);z-index:2;display:grid;place-items:center;font-size:17px;transition:.2s}
.wish-btn.active,.wish-btn:hover{color:#fff;background:var(--maroon);border-color:var(--maroon)}
.wish-btn.active{animation:pop .35s}
@keyframes pop{50%{transform:scale(1.25)}}
.pcard-body{padding:14px 15px 16px;display:flex;flex-direction:column;flex:1}
.pcard-cat{color:var(--muted);font-size:.8rem}
.pcard-name{font-size:1.02rem;font-weight:600;margin:2px 0 4px;line-height:1.45}
.stars{color:#E8A93D;letter-spacing:2px;font-size:.88rem}
.stars i{font-size:.85rem}
.price{font-weight:700;font-size:1.12rem;color:var(--maroon)}
.old-price{color:var(--muted);text-decoration:line-through;font-size:.9rem;font-weight:400;margin-left:6px}
.pcard-actions{margin-top:auto;padding-top:14px;display:flex;flex-direction:column;gap:10px}
.qv-actions{display:flex;flex-direction:column;gap:10px}
.qv-actions .btn{min-height:44px;display:flex;align-items:center;justify-content:center;white-space:nowrap;font-size:.92rem;gap:6px}
.pcard-actions .btn{width:100%;min-height:42px;padding:.5rem .6rem;font-size:.88rem;line-height:1.25;white-space:nowrap;display:flex;align-items:center;justify-content:center;gap:6px}
.pcard-actions .btn i{font-size:.85rem;flex:none}
.quick-btn{position:absolute;left:12px;right:12px;bottom:12px;background:rgba(255,255,255,.95);border:1px solid var(--border);border-radius:999px;padding:8px;text-align:center;font-weight:600;opacity:0;transform:translateY(8px);transition:.25s;z-index:2;cursor:pointer}
.pcard:hover .quick-btn{opacity:1;transform:none}
/* benefits, banners */
.promo{background:var(--maroon);color:#fff;border-radius:24px;padding:44px 36px;position:relative;overflow:hidden}
.promo h2{color:#fff}
.promo .btn{background:#fff;color:var(--maroon);border-color:#fff}
.concern-card{border-radius:var(--radius);overflow:hidden;position:relative;height:190px;display:block}
.concern-card img{width:100%;height:100%;object-fit:cover;transition:.4s}
.concern-card:hover img{transform:scale(1.06)}
.concern-card span{position:absolute;inset:auto 0 0 0;background:linear-gradient(transparent,rgba(51,39,36,.75));color:#fff;padding:34px 16px 14px;font-weight:700;font-size:1.1rem}
.testi{background:#fff;border:1px solid var(--border);border-radius:var(--radius);padding:24px;height:100%}
.blog-card{background:#fff;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;height:100%}
.blog-card img{height:190px;width:100%;object-fit:cover}
.blog-card .body{padding:18px}
.newsletter{background:var(--blush);border-radius:24px;padding:44px 28px;text-align:center}
/* top price filter widget (Unimart-style shop toolbar) */
.price-top{background:#fff;border:1px solid var(--border);border-radius:var(--radius);padding:18px 20px;margin-bottom:20px;box-shadow:var(--shadow-sm)}
.price-top .form-range{accent-color:var(--maroon)}
@media(max-width:767px){.brand img.logo-img{height:42px}}
/* footer */
.site-footer{background:#2A1D1A;color:#EADFD9;margin-top:70px}
.site-footer a{color:#D8C6BF}
.site-footer a:hover{color:#fff}
.site-footer h5{color:#fff;font-size:1.05rem;margin-bottom:14px}
.site-footer .brand-name{color:#F3D9A4}
/* drawer / modal */
.drawer{position:fixed;top:0;right:0;height:100%;width:min(420px,94vw);background:#fff;z-index:1060;transform:translateX(105%);transition:transform .35s;box-shadow:-10px 0 40px rgba(0,0,0,.15);display:flex;flex-direction:column}
.drawer.open{transform:none}
.drawer-left{left:0;right:auto;transform:translateX(-105%);box-shadow:10px 0 40px rgba(0,0,0,.15)}
.drawer-left.open{transform:none}
.overlay{position:fixed;inset:0;background:rgba(51,39,36,.45);z-index:1055;opacity:0;pointer-events:none;transition:.3s}
.overlay.show{opacity:1;pointer-events:auto}
.drawer-head{display:flex;justify-content:space-between;align-items:center;padding:16px 20px;border-bottom:1px solid var(--border)}
.drawer-body{flex:1;overflow:auto;padding:16px 20px}
.drawer-foot{padding:16px 20px;border-top:1px solid var(--border)}
.mini-item{display:flex;gap:12px;padding:10px 0;border-bottom:1px solid #f6efed}
.mini-item img{width:64px;height:64px;object-fit:cover;border-radius:10px}
.qty{display:inline-flex;align-items:center;border:1px solid var(--border);border-radius:999px;overflow:hidden}
.qty button{width:36px;height:36px;border:0;background:#fff;font-size:14px;display:grid;place-items:center;color:var(--cocoa)}
.qty input{width:42px;border:0;text-align:center;font-weight:600}
.qty input:focus{outline:none}
/* forms */
.form-label{font-weight:600}
.form-control,.form-select{border-radius:10px;border:1px solid var(--border);padding:.6rem .9rem}
.form-control:focus,.form-select:focus{border-color:var(--primary);box-shadow:0 0 0 3px var(--blush)}
.invalid-feedback{display:block;color:var(--red);font-size:.88rem}
.is-invalid{border-color:var(--red)!important}
/* toast */
.toast-wrap{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);z-index:2000;display:flex;flex-direction:column;gap:8px;align-items:center;width:min(480px,92vw)}
.toast-msg{background:var(--cocoa);color:#fff;padding:12px 20px;border-radius:999px;box-shadow:var(--shadow);font-weight:600;text-align:center;animation:toastIn .3s}
@keyframes toastIn{from{opacity:0;transform:translateY(10px)}}
.api-offline-banner{background:#6E1423;color:#fff;text-align:center;padding:10px 14px;font-weight:600;position:sticky;top:0;z-index:1200}
.cod-note{background:var(--blush);border:1px solid var(--champagne);border-radius:12px;padding:12px 14px;font-weight:600;color:var(--maroon)}
/* misc */
.breadcrumb{background:none;padding:0;margin:0}
.breadcrumb a{color:var(--muted)}
.chip{display:inline-flex;align-items:center;gap:6px;background:var(--blush);border:1px solid var(--champagne);border-radius:999px;padding:4px 6px 4px 12px;font-size:.88rem}
.chip button{border:0;background:var(--maroon);color:#fff;width:20px;height:20px;border-radius:50%;font-size:12px;line-height:1}
.filter-box{background:#fff;border:1px solid var(--border);border-radius:var(--radius);padding:20px;margin-bottom:18px}
.filter-box h3{font-size:1.02rem;border-bottom:1px solid var(--border);padding-bottom:10px;margin-bottom:12px}
.filter-box label{display:flex;gap:8px;align-items:center;padding:3px 0;color:#5b4a45;cursor:pointer}
.page-hero{background:var(--blush);padding:38px 0;text-align:center}
.page-hero h1{margin-bottom:4px}
.timeline{border-left:3px solid var(--champagne);margin-left:8px;padding-left:22px}
.timeline li{list-style:none;position:relative;padding-bottom:22px}
.timeline li::before{content:"";position:absolute;left:-30px;top:6px;width:14px;height:14px;border-radius:50%;background:var(--primary);border:3px solid #fff;box-shadow:0 0 0 2px var(--primary)}
.timeline li.done::before{background:var(--green);box-shadow:0 0 0 2px var(--green)}
.gallery-main{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:18px;border:1px solid var(--border);cursor:zoom-in;background:#F8F1EE}
.thumb{width:76px;height:76px;object-fit:cover;border-radius:10px;border:2px solid var(--border);cursor:pointer;background:#F8F1EE}
.thumb.active{border-color:var(--maroon)}
.shade{width:36px;height:36px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px var(--border);cursor:pointer}
.shade.active{box-shadow:0 0 0 2px var(--maroon)}
.size-pill{border:1px solid var(--border);border-radius:999px;padding:6px 14px;background:#fff;cursor:pointer;font-weight:600}
.size-pill.active{background:var(--maroon);color:#fff;border-color:var(--maroon)}
.tab-btn{border:0;background:none;font-weight:600;padding:10px 4px;margin-right:22px;color:var(--muted);border-bottom:2px solid transparent}
.tab-btn.active{color:var(--maroon);border-color:var(--maroon)}
.back-top{position:fixed;right:18px;bottom:18px;width:46px;height:46px;border-radius:50%;background:var(--maroon);color:#fff;border:0;z-index:1040;display:none;box-shadow:var(--shadow);font-size:20px}
.bottom-nav{display:none}
.faq-item{background:#fff;border:1px solid var(--border);border-radius:12px;margin-bottom:12px;overflow:hidden}
.faq-q{width:100%;text-align:left;background:none;border:0;padding:16px 18px;font-weight:700;display:flex;justify-content:space-between;gap:10px}
.faq-a{padding:0 18px 16px;color:#5b4a45;display:none}
.faq-item.open .faq-a{display:block}
.empty{text-align:center;padding:60px 20px;color:var(--muted)}
.empty .ic{font-size:56px}
.sticky-mobile-cta{position:fixed;left:0;right:0;bottom:0;z-index:1045;background:#fff;border-top:1px solid var(--border);padding:10px 14px;display:none;gap:10px}
.sticky-mobile-cta .btn{flex:1}
.lightbox{position:fixed;inset:0;background:rgba(20,10,10,.9);z-index:3000;display:none;place-items:center}
.lightbox.open{display:grid}
.lightbox img{max-width:92vw;max-height:88vh;border-radius:12px}
.lightbox button{position:absolute;top:18px;right:20px;background:#fff;border:0;width:42px;height:42px;border-radius:50%;font-size:20px}
@media(max-width:991px){.hero-img{height:340px}.section{padding:56px 0}}
@media(max-width:767px){.hero-img{height:300px}.section-title{margin-bottom:28px}.sticky-mobile-cta{display:flex;left:12px;right:12px;bottom:calc(88px + env(safe-area-inset-bottom));border:1px solid var(--border);border-radius:18px;box-shadow:0 8px 24px rgba(51,39,36,.12)}body{padding-bottom:96px}.bottom-nav{display:flex;position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:1050;background:rgba(255,255,255,.98);border:1px solid var(--border);border-radius:26px;box-shadow:0 12px 32px rgba(51,39,36,.18);padding:6px 4px}.bottom-nav a{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:54px;padding:6px 2px;color:var(--muted);font-size:.72rem;font-weight:600;line-height:1.2;position:relative;border-radius:18px}.bottom-nav a i{font-size:19px;line-height:1}.bottom-nav a.active{color:var(--maroon);background:var(--blush)}.bottom-nav .count-badge{top:2px;right:calc(50% - 24px)}.back-top{bottom:108px;right:14px}.toast-wrap{bottom:110px}.pcard-body{padding:12px 11px 13px}.pcard-actions{gap:8px;padding-top:12px}.pcard-actions .btn{font-size:.78rem;min-height:40px;padding:.45rem .35rem;gap:5px}.pcard-actions .btn i{font-size:.78rem}}@media(max-width:400px){.pcard-actions .btn{font-size:.74rem}}
"""
w('assets/css/style.css', CSS)
w('assets/css/responsive.css', "/* Responsive overrides live in style.css media queries; kept for structure. */\n@media (max-width:575px){.section{padding:52px 0}.hero h1{font-size:1.9rem}}\n")
w('assets/css/animations.css', "/* Subtle reveal animations */\n.reveal{opacity:0;transform:translateY(18px);transition:opacity .6s ease,transform .6s ease}\n.reveal.visible{opacity:1;transform:none}\n@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}*{animation-duration:.01ms!important;transition-duration:.01ms!important}}\n")

# ---------- config ----------
CONFIG = r"""
/* সিগনোরা শপ — কেন্দ্রীয় কনফিগারেশন। ব্র্যান্ড / দাম / যোগাযোগ বদলাতে শুধু এই ফাইলটি সম্পাদনা করুন।
   Change brand, delivery charges, coupons and contact details ONLY here. */
window.SIGNORA_CONFIG = {
  brandNameBn: "সিগনোরা শপ",
  brandNameEn: "SIGNORA SHOP",
  taglineBn: "আপনার রূপের যত্নে, ভালোবাসায়",
  taglineEn: "BEAUTY • CARE • ELEGANCE",
  colors: { primary: "#B97883", maroon: "#6E1423", blush: "#F5E8E9", ivory: "#FFFCF8", cocoa: "#332724" },
  delivery: { insideDhaka: 60, outsideDhaka: 120, freeAbove: 2000, insideLabel: "ঢাকার ভিতরে", outsideLabel: "ঢাকার বাইরে" },
  coupons: {}, /* কুপন সার্ভার (Strapi) থেকে যাচাই করা হয় — এখানে কোনো ছাড়ের হিসাব নেই। */
  contact: { phone: "০১৭০০-০০০০০০", email: "hello@signora.com.bd", address: "ঢাকা, বাংলাদেশ", hours: "সকাল ৯টা — রাত ৯টা (প্রতিদিন)", facebook: "#", instagram: "#", youtube: "#" },
  demo: { note: "স্থানীয় Strapi ব্যাকএন্ডের সাথে সংযুক্ত — অর্ডার আসলভাবে পাঠানো হয়। পেমেন্ট শুধু ক্যাশ অন ডেলিভারি।" },
  announcement: "সারা দেশে ক্যাশ অন ডেলিভারি • ২০০০ টাকার বেশি অর্ডারে ফ্রি ডেলিভারি"
};
"""
w('assets/js/config.js', CONFIG)
print("css+config done")

# ---------- products ----------
IMG = lambda pid: f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w=800&q=80"
POOL = ["1596462502278-27bfdc403348","1522335789203-aabd1fc54bc9","1571781926291-c477ebfd024b","1556228720-195a672e8a03","1556228720-195a672e8a03","1620916566398-39f1143ab7be","1608248543803-ba4f8c70ae0b","1598440947619-2c35fc9aa908","1586495777744-4413f21062fa","1512496015851-a90fb38ba796","1596462502278-27bfdc403348","1586495777744-4413f21062fa","1625772452859-1c03d5bf1137","1631729371254-42c2892f0e6e","1600612253971-422e7f7faeb6","1541643600914-78b084683601","1594035910387-fea47794261f","1526947425960-945c6e72858f","1556228578-8c89e6adf883","1599305090598-fe179d501227","1512496015851-a90fb38ba796","1631729371254-42c2892f0e6e","1585652757141-8837d676fac8","1571781926291-c477ebfd024b","1599305090598-fe179d501227","1617897903246-719242758050"]
def im(i): return IMG(POOL[i % len(POOL)])
def im2(i): return IMG(POOL[(i+7) % len(POOL)])
# (name, cat, brand, price, old, rating, reviews, stock, skinType, concern, tags, flags)
CATS = {"skincare":"ত্বকের যত্ন","facewash":"ফেসওয়াশ","serum":"সিরাম","moisturizer":"ময়েশ্চারাইজার","sunscreen":"সানস্ক্রিন","makeup":"মেকআপ","lipstick":"লিপস্টিক","foundation":"ফাউন্ডেশন","bodycare":"বডি কেয়ার","haircare":"চুলের যত্ন","perfume":"পারফিউম"}
# ---------- real Perbelo products (imported 2026-12-10 from perbelo.com/shop) ----------
# Source: signora-backend/scripts/perbelo-export.csv — 55 published rows (draft 1149 skipped).
# Generated by /tmp/gen_frontend.py (mapping mirrors scripts/import-perbelo.js);
# do not hand-edit — re-run the generator to refresh.
PRODUCTS_REAL = [{'id': 107, 'name': 'Anua Heartleaf Silky Moisture Sun Cream, 50 ML', 'slug': 'anua-heartleaf-silky-moisture-sun-cream-50-ml', 'category': 'sunscreen', 'categoryBn': 'সানস্ক্রিন', 'brand': 'COSRX', 'short': 'সূর্যের ক্ষতিকর রশ্মি থেকে ত্বককে সুরক্ষা দিন, সাথে রাখুন ত্বককে হাইড্রেটেড ও আরামদায়ক! 💚', 'full': 'সূর্যের ক্ষতিকর রশ্মি থেকে ত্বককে সুরক্ষা দিন, সাথে রাখুন ত্বককে হাইড্রেটেড ও আরামদায়ক! 💚\n\n✅ SPF50+ PA++++ Broad Spectrum Protection\n\n✅ Lightweight & Non-Sticky Formula\n\n✅ ত্বককে ময়েশ্চারাইজ করে\n\n✅ White Cast ছাড়াই ন্যাচারাল ফিনিশ\n\nপ্রতিদিনের সান কেয়ারের জন্য পারফেক্ট একটি সানস্ক্রিন! ✨', 'price': 1700, 'oldPrice': 1850, 'images': ['https://perbelo.com/wp-content/uploads/2026/04/anua_heartleaf_silky_moisture_sun_cream.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-107', 'stock': 50, 'skinType': '', 'concern': 'ত্বকের উজ্জ্বলতা', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 109, 'name': 'XHC Botanical Aloe Vera Moisturising Vegan Hair Serum, 100 ML', 'slug': 'xhc-botanical-aloe-vera-moisturising-vegan-hair-serum-100-ml', 'category': 'haircare', 'categoryBn': 'চুলের যত্ন', 'brand': '', 'short': 'XHC Botanical Aloe Vera Moisturising Vegan Hair Serum, 100 ML — সিগনোরা শপের আসল পণ্য।', 'full': 'XHC Botanical Aloe Vera Moisturising Vegan Hair Serum, 100 ML — সিগনোরা শপের আসল পণ্য।', 'price': 452, 'oldPrice': 781, 'images': ['https://perbelo.com/wp-content/uploads/2026/04/xhc_ALOE_VERA_VEGAN_HAIR_new_serum.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-109', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 110, 'name': 'COSRX Salicylic Acid Daily Gentle Cleanser 150 ML', 'slug': 'cosrx-salicylic-acid-daily-gentle-cleanser-150-ml', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'COSRX', 'short': 'Give your skin a fresh, deep cleanse with COSRX Salicylic Acid Daily Gentle Cleanser.\n\nFormulated with 0.5% Salicylic Acid and botanical ingredients, it helps remove excess oil, impurities and dead skin cells while keeping skin feeling clean and smooth.\n\n\xa0Key Benefits\n\nDeeply cleanses pores.\n\nHelps control excess oil.\n\nSupports acne-prone skin care.\n\nGently exfoliates dead skin cells.\n\nLeaves skin feeling fresh and smooth.\n\nBest For: Oily, acne-prone and combination skin.', 'full': 'ব্রণ, অতিরিক্ত তেলতেলে ভাব ও ত্বকের জমে থাকা ময়লা থেকে ত্বককে দিন গভীর পরিষ্কার-পরিচ্ছন্নতার যত্ন COSRX Salicylic Acid Daily Gentle Cleanser-এর মাধ্যমে।\n\nএই জনপ্রিয় Korean facial cleanser-টি 0.5% Salicylic Acid এবং Botanical Ingredients দিয়ে তৈরি, যা ত্বকের অতিরিক্ত Sebum, জমে থাকা ময়লা ও Impurities পরিষ্কার করতে সাহায্য করে। এর Gentle Cleansing Formula ত্বকের পোরস পরিষ্কার রাখতে, অতিরিক্ত তেল নিয়ন্ত্রণে সহায়তা করতে এবং ত্বককে পরিষ্কার ও মসৃণ রাখতে সাহায্য করে। বিশেষ করে Oily ও Acne-Prone Skin-এর দৈনন্দিন যত্নে এটি একটি ভালো পছন্দ।\n\nবিশেষ উপকারিতা\n\nDeep Cleansing: ত্বকের গভীরে জমে থাকা ময়লা ও Impurities পরিষ্কার করতে সাহায্য করে।\n\nOil Control: ত্বকের অতিরিক্ত Sebum ও তেলতেলে ভাব নিয়ন্ত্রণে সহায়তা করে।\n\nAcne-Prone Skin Care: ব্রণপ্রবণ ত্বকের যত্নে এবং পোরস পরিষ্কার রাখতে সাহায্য করে।\n\nGentle Exfoliation: Salicylic Acid ত্বকের মৃত কোষ দূর করতে এবং ত্বক মসৃণ রাখতে সাহায্য করে।\n\nClear & Smooth Skin: নিয়মিত ব্যবহারে ত্বককে পরিষ্কার, সতেজ ও মসৃণ রাখতে সহায়তা করে।\n\nবিশেষভাবে উপযোগী: Oily Skin, Acne-Prone Skin এবং Combination Skin-এর জন্য।', 'price': 1150, 'oldPrice': 1450, 'images': ['https://perbelo.com/wp-content/uploads/2026/04/7a884c6a-fca0-43b2-945d-a857db954525.png', 'https://perbelo.com/wp-content/uploads/2026/04/COSRX_Salicylic_Acid_Daily_Gentle_Cleanser.150_ML-1.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-110', 'stock': 50, 'skinType': '', 'concern': '', 'tags': ['korienskincare'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 112, 'name': 'COSRX Advanced Snail 92 All in one Cream, 100 GM', 'slug': 'cosrx-advanced-snail-92-all-in-one-cream-100-gm', 'category': 'moisturizer', 'categoryBn': 'ময়েশ্চারাইজার', 'brand': '', 'short': '✨ ত্বকের গভীর যত্নে স্নেইল মিউসিনের শক্তি! ✨', 'full': '✨ ত্বকের গভীর যত্নে স্নেইল মিউসিনের শক্তি! ✨\n\nCOSRX Advanced Snail 92 All In One Cream হলো একটি জনপ্রিয় কোরিয়ান স্কিনকেয়ার ক্রিম, যা ৯২% স্নেইল সিক্রেশন ফিল্ট্রেট (Snail Mucin) দিয়ে তৈরি। এটি ত্বককে গভীরভাবে ময়েশ্চারাইজ করে, শুষ্কতা কমায় এবং ত্বকের প্রাকৃতিক উজ্জ্বলতা ফিরিয়ে আনতে সাহায্য করে।\n\nপ্রধান উপকারিতা:\n\n✔️ ত্বককে দীর্ঘক্ষণ আর্দ্র রাখে\n✔️ ব্রণ ও দাগের চিহ্ন কমাতে সহায়তা করে\n✔️ ক্ষতিগ্রস্ত ত্বক পুনর্গঠনে সাহায্য করে\n✔️ ত্বকের ইলাস্টিসিটি উন্নত করে\n✔️ ত্বককে মসৃণ, কোমল ও স্বাস্থ্যোজ্জ্বল করে তোলে\n✔️ সংবেদনশীল ত্বকের জন্যও উপযোগী\n\nব্যবহারের নিয়ম:\n\nমুখ পরিষ্কার ও টোনার ব্যবহারের পর পরিমাণমতো ক্রিম নিয়ে পুরো মুখ ও গলায় আলতোভাবে লাগান। সকালে ও রাতে নিয়মিত ব্যবহার করলে ভালো ফল পাওয়া যায়।\n\nকেন বেছে নেবেন?\n\nহালকা জেল-ক্রিম টেক্সচার\n\nদ্রুত ত্বকে শোষিত হয়\n\nপ্যারাবেন ও ক্ষতিকর উপাদানমুক্ত\n\nসব ধরনের ত্বকের জন্য উপযোগী\n\n🌿 প্রতিদিনের স্কিনকেয়ারে যোগ করুন COSRX Advanced Snail 92 All In One Cream এবং পান আরও নরম, উজ্জ্বল ও স্বাস্থ্যকর ত্বক। 🌿', 'price': 1680, 'oldPrice': 1880, 'images': ['https://perbelo.com/wp-content/uploads/2026/04/COSRX_Advanced_Snail_92_All_In_One._Cream.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-112', 'stock': 50, 'skinType': 'শুষ্ক', 'concern': 'পোরের যত্ন, চুল পড়া', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 113, 'name': 'COSRX Advanced Snail 96 Mucin Power Essence - 100 ml', 'slug': 'cosrx-advanced-snail-96-mucin-power-essence-100-ml', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': '', 'short': 'ত্বকের গভীর থেকে হাইড্রেশন, রিপেয়ার ও ন্যাচারাল গ্লো একসাথে! 🐌💧', 'full': 'ত্বকের গভীর থেকে হাইড্রেশন, রিপেয়ার ও ন্যাচারাল গ্লো একসাথে! 🐌💧\n\n✅ 96% Snail Mucin Extract\n\n✅ ত্বককে ময়েশ্চারাইজ ও রিপেয়ার করে\n\n✅ ব্রণ পরবর্তী দাগ কমাতে সহায়ক\n\n✅ সকল ত্বকের জন্য উপযোগী\n\nসুস্থ, মসৃণ ও উজ্জ্বল ত্বকের জন্য আজই যোগ করুন আপনার স্কিনকেয়ার রুটিনে! ✨', 'price': 1600, 'oldPrice': 1800, 'images': ['https://perbelo.com/wp-content/uploads/2026/04/COSRX_Advanced_Snail_96_Mucin_Power._Essence-1.webp', 'https://perbelo.com/wp-content/uploads/2026/04/Low_pH_Good_Morning_Gel_Cleanser_150ml.webp', 'https://perbelo.com/wp-content/uploads/2026/04/Cosrx_The_Ceramide_Skin_Barrier_Moisturizer_mist_2.webp', 'https://perbelo.com/wp-content/uploads/2026/04/COSRX_Salicylic_Acid_Daily_Gentle_Cleanser.150_ML.webp', 'https://perbelo.com/wp-content/uploads/2026/04/COSRX_Advanced_Snail_Mucin_Gel_Cleanse_20g.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-113', 'stock': 50, 'skinType': 'তৈলাক্ত, মিশ্র', 'concern': 'তৈলাক্ত ত্বক, মিশ্র ত্বক', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 344, 'name': 'Acne-Combo-Cosrx-Salicylic-Acid-Cleanser-50ml-AXIS-Y-Dark-Spot-Serum-5ml', 'slug': 'acne-combo-cosrx-salicylic-acid-cleanser-50ml-axis-y-dark-spot-serum-5ml', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': '', 'short': 'আপনার স্কিনেও কি ব্রণ, দাগ আর অয়েলি সমস্যা আছে?', 'full': 'আপনার স্কিনেও কি ব্রণ, দাগ আর অয়েলি সমস্যা আছে?\n\nPerfect For:\n\n✔ ব্রণ ও দাগ\n\n✔ অয়েলি ও সেনসিটিভ স্কিন\n\n✔ ক্লিয়ার ও স্মুথ স্কিন\n\nCOSRX Salicylic Acid Cleanser\n\nAXIS-Y Dark Spot Serum\n\nহয়তো আপনার স্কিনের দরকার সঠিক কেয়ার।\n\nআপনার সমস্যার কথা আমরা শুনতে চাই।', 'price': 850, 'oldPrice': 1250, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Acne-Combo-Cosrx-Salicylic-Acid-Cleanser-50ml-AXIS-Y-Dark-Spot-Serum-5ml-850.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-344', 'stock': 50, 'skinType': 'তৈলাক্ত', 'concern': 'ব্রণের যত্ন, তৈলাক্ত ত্বক, দাগ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 348, 'name': '3-Step Korean Skincare Combo for Redness, Acne & Sensitive Skin', 'slug': '3-step-korean-skincare-combo-for-redness-acne-sensitive-skin', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'DABO', 'short': '❓আপনার স্কিনও কি এমন?', 'full': '❓আপনার স্কিনও কি এমন?\n\n✔ ব্রণ ও লালচে ভাব\n\n✔ সেনসিটিভ ত্বক\n\n✔ দুর্বল স্কিন ব্যারিয়ার\n\nহয়তো আপনার ত্বকের দরকার সঠিক যত্ন।\n\nআপনার সমস্যার কথা আমরা শুনতে চাই। 💚', 'price': 4800, 'oldPrice': 5800, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/3-Step-Korean-Skincare-Combo-for-Redness-Acne-Sensitive-Skin-5800.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-348', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 431, 'name': 'Anua PDRN Hyaluronic Acid Capsule 100 Serum', 'slug': 'anua-pdrn-hyaluronic-acid-capsule-100-serum', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': '', 'short': '❓আপনার স্কিনেও কি এই সমস্যাগুলো আছে?', 'full': '❓আপনার স্কিনেও কি এই সমস্যাগুলো আছে?\n\n✔ শুষ্ক ও রাফ ত্বক\n\n✔ ডাল ও ক্লান্ত লুক\n\n✔ স্কিনে পানিশূন্যতা\n\nহয়তো আপনার ত্বকের দরকার গভীর হাইড্রেশন ও সঠিক কেয়ার। 💙\n\nআপনার স্কিনের সমস্যার সমাধানে আমরা আছি আপনার পাশে।', 'price': 880, 'oldPrice': 1080, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Anua-Pdrn-Hyaluronic-Acid-Capsule-100-Serum-10-ml-3-880.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-431', 'stock': 50, 'skinType': 'শুষ্ক', 'concern': 'শুষ্ক ত্বক, বয়সের ছাপ প্রতিরোধ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 433, 'name': 'Forest Phyton Hydra Cica Serum', 'slug': 'forest-phyton-hydra-cica-serum', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': 'DABO', 'short': '❓আপনার স্কিনও কি এমন?', 'full': '❓আপনার স্কিনও কি এমন?\n\n✔ ব্রণ ও লালচে ভাব\n\n✔ সেনসিটিভ ত্বক\n\n✔ দুর্বল স্কিন ব্যারিয়ার\n\nহয়তো আপনার ত্বকের দরকার সঠিক যত্ন।\n\nআপনার সমস্যার কথা আমরা শুনতে চাই। 💚', 'price': 1150, 'oldPrice': 1250, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Forest-Phyton-Hydra-Cica-Serum-50-ml-21150.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-433', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 435, 'name': 'Forest-Vita-C-Tangerine-Toning-Serum-50-ml-3', 'slug': 'forest-vita-c-tangerine-toning-serum-50-ml-3', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': 'FoRest', 'short': '❓আপনার স্কিনেও কি এই সমস্যাগুলো আছে?', 'full': '❓আপনার স্কিনেও কি এই সমস্যাগুলো আছে?\n\n✔ মুখে ডার্ক স্পট ও দাগ\n\n✔ নিস্তেজ ও ক্লান্ত ত্বক\n\n✔ অসমান স্কিন টোন\n\nহয়তো আপনার ত্বকের দরকার ভিটামিন C এর উজ্জ্বল যত্ন। 🍊\n\nএই সিরাম ত্বককে ব্রাইট, গ্লোয়িং ও ফ্রেশ দেখাতে সাহায্য করে। 💛', 'price': 1250, 'oldPrice': 1450, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Forest-Vita-C-Tangerine-Toning-Serum-50-ml-3-1250.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-435', 'stock': 50, 'skinType': 'মিশ্র', 'concern': 'মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ, ডার্ক সার্কেল', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 438, 'name': 'MISSHA Aqua Sun SPF50+ PA++++ (50ml)', 'slug': 'missha-aqua-sun-spf50-pa-50ml', 'category': 'sunscreen', 'categoryBn': 'সানস্ক্রিন', 'brand': 'MISSHA', 'short': '🌞 হালকা ও আরামদায়ক সানস্ক্রিন, যা ত্বককে সূর্যের ক্ষতিকর UVA ও UVB রশ্মি থেকে সুরক্ষা দেয়।', 'full': '🌞 হালকা ও আরামদায়ক সানস্ক্রিন, যা ত্বককে সূর্যের ক্ষতিকর UVA ও UVB রশ্মি থেকে সুরক্ষা দেয়।\n\n✅ SPF50+ PA++++ – উচ্চমাত্রার সান প্রোটেকশন\n✅ হালকা জেল-ধরনের টেক্সচার – ত্বকে ভারী লাগে না\n✅ ত্বককে হাইড্রেটেড রাখে – শুষ্ক অনুভূতি কমায়\n✅ হোয়াইট কাস্ট প্রায় নেই – সহজে ব্লেন্ড হয়ে যায়\n✅ তৈলাক্ত ও মিশ্র ত্বকের জন্য উপযোগী\n\nযাদের জন্য ভালো:\n\nতৈলাক্ত (Oily) ত্বক\n\nমিশ্র (Combination) ত্বক\n\nসাধারণ (Normal) ত্বক\n\nসতর্কতা:\n\nএতে অ্যালকোহল ও ফ্র্যাগরেন্স রয়েছে, তাই খুব সংবেদনশীল (Sensitive) ত্বকে ব্যবহারের আগে প্যাচ টেস্ট করা ভালো।\n\nব্যবহারবিধি:\n\nসকালের স্কিনকেয়ার রুটিনের শেষ ধাপে মুখ ও গলায় পর্যাপ্ত পরিমাণে লাগান। বাইরে থাকলে প্রতি ২-৩ ঘণ্টা পর পুনরায় ব্যবহার করুন।\n\nসংক্ষিপ্ত রিভিউ:\n“হালকা, নন-স্টিকি এবং বাংলাদেশের গরম আবহাওয়ার জন্য বেশ ভালো একটি ডেইলি সানস্ক্রিন।” ☀️✨', 'price': 980, 'oldPrice': 1380, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Missha-Super-Aqua-Ultra-Hyalron-Foaming-Cleanser-200-ml-1-1180.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-438', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 447, 'name': 'Dabo Pink Collagen PDRN Brightening UV Sunscreen SPF 50+ 50 ML', 'slug': 'dabo-pink-collagen-pdrn-brightening-uv-sunscreen-spf-50-50-ml', 'category': 'sunscreen', 'categoryBn': 'সানস্ক্রিন', 'brand': 'DABO', 'short': '❓আপনার স্কিনেও কি এমন সমস্যা আছে?', 'full': '❓আপনার স্কিনেও কি এমন সমস্যা আছে?\n\n✔ রোদে বের হলে স্কিন কালচে দেখায়\n\n✔ ত্বক ডাল ও নিস্তেজ লাগে\n\n✔ স্কিনে হাইড্রেশন কম অনুভব হয়\n\nএই Dabo Pink Collagen PDRN Brightening UV Sunscreen SPF 50+ ত্বককে সূর্যের ক্ষতিকর রশ্মি থেকে সুরক্ষা দেয় এবং স্কিনকে উজ্জ্বল ও হাইড্রেটেড রাখতে সাহায্য করে। ☀️💖\n\nপ্রতিদিন ব্যবহারে ত্বক দেখাবে আরও গ্লোয়িং, সফট ও ফ্রেশ। 🤍', 'price': 780, 'oldPrice': 900, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Dabo-Pink-Collagen-PDRN-Brightening-UV-Sunscreen-SPF-50-50-ML-3-780.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-447', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 449, 'name': 'Purito Mighty Bamboo Panthenol Serum 30 ml', 'slug': 'purito-mighty-bamboo-panthenol-serum-30-ml', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': 'Purito', 'short': '✔ ত্বক শুষ্ক ও রাফ লাগে', 'full': '✔ ত্বক শুষ্ক ও রাফ লাগে\n\n✔ স্কিন ব্যারিয়ার দুর্বল হয়ে যায়\n\n✔ সহজেই লালচে ও ইরিটেটেড হয়ে পড়ে\n\nএই Purito Mighty Bamboo Panthenol Serum ত্বককে গভীরভাবে হাইড্রেট করে এবং স্কিন ব্যারিয়ার শক্তিশালী করতে সাহায্য করে। 💧\n\nPanthenol ও Bamboo Extract সমৃদ্ধ এই সিরাম ত্বককে রাখে সফট, শান্ত ও স্বাস্থ্যোজ্জ্বল। 🤍', 'price': 1700, 'oldPrice': 2000, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Purito-Mighty-Bamboo-Panthenol-Serum-30-ml-1700.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-449', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, বয়সের ছাপ প্রতিরোধ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 451, 'name': 'Dabo Vita C Yuja Ampoule Pad 100 Pcs 120 ml', 'slug': 'dabo-vita-c-yuja-ampoule-pad-100-pcs-120-ml', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'DABO', 'short': 'স্কিন কি ডাল ও ক্লান্ত দেখায়?', 'full': 'স্কিন কি ডাল ও ক্লান্ত দেখায়?\n\n✔ ত্বক উজ্জ্বলতা হারিয়ে ফেলেছে\n\n✔ স্কিন রাফ ও অসমান লাগে\n\n✔ মুখে অতিরিক্ত অয়েল ও ডার্ট জমে থাকে\n\nএই Dabo Vita C Yuja Ampoule Pad ত্বককে জেন্টলি ক্লিন ও এক্সফোলিয়েট করতে সাহায্য করে। 🍋\n\nVitamin C ও Yuja Extract সমৃদ্ধ এই প্যাড স্কিনকে ব্রাইট, ফ্রেশ ও হাইড্রেটেড রাখতে সহায়তা করে। ✨🤍', 'price': 1150, 'oldPrice': 1350, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Dabo-Vita-C-Yuja-Ampoule-Pad-120-ml-2-1150.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-451', 'stock': 50, 'skinType': '', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 453, 'name': 'Mandarin Honey Mask 120g', 'slug': 'mandarin-honey-mask-120g', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'Mandarin Honey', 'short': '❓স্কিন কি ড্রাই ও নিস্তেজ দেখায়?', 'full': '❓স্কিন কি ড্রাই ও নিস্তেজ দেখায়?\n\n✔ ত্বক রাফ ও শুষ্ক লাগে\n\n✔ স্কিনে ন্যাচারাল গ্লো কমে গেছে\n\n✔ ক্লান্ত ও ডাল লুক দেখা যায়\n\nএই Mandarin Honey Mask ত্বককে গভীরভাবে হাইড্রেট ও নরিশ করতে সাহায্য করে। 🍯🍊\n\nHoney ও Mandarin Extract সমৃদ্ধ এই মাস্ক স্কিনকে সফট, গ্লোয়িং ও ফ্রেশ রাখতে সহায়তা করে। ✨🤍', 'price': 1600, 'oldPrice': 1800, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/I_m-from-Mandarin-Honey-Mask-120g-2-1600.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-453', 'stock': 50, 'skinType': '', 'concern': 'মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 455, 'name': 'W. Skin Laboratory A.M Clearing Toner 250 ml', 'slug': 'w-skin-laboratory-a-m-clearing-toner-250-ml', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'W. Skin Laboratory', 'short': '❓স্কিন কি অতিরিক্ত অয়েলি ও ব্রণপ্রবণ?', 'full': '❓স্কিন কি অতিরিক্ত অয়েলি ও ব্রণপ্রবণ?\n\n✔ মুখে অতিরিক্ত তেল জমে\n\n✔ স্কিনে ব্রণ ও ছোট ছোট বাম্প দেখা যায়\n\n✔ ত্বক রাফ ও আনইভেন লাগে\n\nএই W. Skin Laboratory A.M Clearing Toner ত্বককে রিফ্রেশ ও ব্যালান্স রাখতে সাহায্য করে। 💧\n\nএটি স্কিনের অতিরিক্ত অয়েল ও ডার্ট পরিষ্কার করে ত্বককে আরও ক্লিন, সফট ও ফ্রেশ দেখাতে সহায়তা করে। ✨🤍', 'price': 1850, 'oldPrice': 2050, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/W.-Skin-Laboratory-A.M-Clearing-Toner-250-ml-4-1850.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-455', 'stock': 50, 'skinType': 'মিশ্র', 'concern': 'ব্রণের যত্ন, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 457, 'name': 'Essance Pearl Whitening Cream And Toner', 'slug': 'essance-pearl-whitening-cream-and-toner', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'Essance', 'short': '❓স্কিন কি ডাল ও নিস্তেজ দেখায়?', 'full': '❓স্কিন কি ডাল ও নিস্তেজ দেখায়?\n\n✔ ত্বকের উজ্জ্বলতা কমে গেছে\n\n✔ স্কিন রাফ ও ড্রাই লাগে\n\n✔ মুখে ক্লান্ত ও আনইভেন লুক দেখা যায়\n\nএই Essance Pearl Whitening Cream And Toner ত্বককে হাইড্রেট ও ব্রাইট রাখতে সাহায্য করে। ✨\n\nPearl Extract সমৃদ্ধ এই সেট স্কিনকে সফট, ফ্রেশ ও গ্লোয়িং দেখাতে সহায়তা করে। 🤍', 'price': 2760, 'oldPrice': 3000, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/essence-f-2760.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-457', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 507, 'name': 'Medicube Glutathione Glow Serum 30 g', 'slug': 'medicube-glutathione-glow-serum-30-g', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': 'Medicube', 'short': '❓স্কিন কি ডাল ও প্রাণহীন দেখাচ্ছে?', 'full': '❓স্কিন কি ডাল ও প্রাণহীন দেখাচ্ছে?\n\n✔ ত্বকের ন্যাচারাল গ্লো কমে গেছে\n✔ স্কিন শুষ্ক ও রাফ লাগে\n✔ মুখে ক্লান্ত ও আনইভেন টোন দেখা যায়\n✔ স্কিন আগের মতো ব্রাইট দেখায় না\n\nএই Glutathione Glow Serum ত্বককে হাইড্রেট, ব্রাইট ও গ্লোয়িং রাখতে সাহায্য করে। ✨\nGlutathione ও nourishing ingredients সমৃদ্ধ এই সিরাম স্কিনকে সফট, ফ্রেশ ও রেডিয়েন্ট দেখাতে সহায়তা করে। 🤍', 'price': 1950, 'oldPrice': 2100, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Medicube-Glutathione-Glow-Serum-30-g-2-1950.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-507', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 511, 'name': 'Medicube Kojic Acid Turmeric Night wrapping Mask 75 ml', 'slug': 'medicube-kojic-acid-turmeric-night-wrapping-mask-75-ml', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'Medicube', 'short': '❓স্কিন কি ডাল, ট্যানড ও প্রাণহীন দেখাচ্ছে?', 'full': '❓স্কিন কি ডাল, ট্যানড ও প্রাণহীন দেখাচ্ছে?\n\n✔ মুখে ডার্ক স্পট ও একনে মার্ক রয়েছে\n✔ স্কিন আগের মতো ব্রাইট দেখায় না\n✔ ত্বক রাফ ও ডিহাইড্রেটেড লাগে\n✔ আনইভেন স্কিন টোনের কারণে ফেস ক্লান্ত দেখায়\n\n✨ Medicube Kojic Acid Turmeric Night Wrapping Mask ত্বককে রাতভর হাইড্রেট, ব্রাইট ও গ্লোয়িং রাখতে সাহায্য করে।\nKojic Acid ও Turmeric সমৃদ্ধ এই overnight wrapping mask ডার্ক স্পট, ট্যান ও ডালনেস কমাতে সহায়তা করে এবং স্কিনকে সফট, স্মুথ ও রেডিয়েন্ট দেখাতে সাহায্য করে। 🤍\n\n🌙 Overnight glow care\n💛 Helps improve uneven skin tone\n💧 Hydrating & nourishing formula\n✨ Wake up with fresh and glowing skin', 'price': 2080, 'oldPrice': 2200, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Medicube-Kojic-Acid-Turmeric-Night-wrapping-Mask-75-ml-2-2080.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-511', 'stock': 50, 'skinType': '', 'concern': 'মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, দাগ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 526, 'name': 'Cosrx Centella Water Alcohol-Free Toner 150 ml', 'slug': 'cosrx-centella-water-alcohol-free-toner-150-ml', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'COSRX', 'short': '❓স্কিন কি খুব সেনসিটিভ, রেড বা ডিহাইড্রেটেড লাগছে?', 'full': '❓স্কিন কি খুব সেনসিটিভ, রেড বা ডিহাইড্রেটেড লাগছে?\n\n✔ মুখে সহজেই রেডনেস দেখা যায়\n\n✔ স্কিন শুষ্ক ও টান টান লাগে\n\n✔ ব্রণ বা ইরিটেশনের পর স্কিন শান্ত লাগে না\n\n✔ হালকা ও soothing toner খুঁজছেন\n\n✨ COSRX Centella Water Alcohol-Free Toner ত্বককে hydrate ও calm রাখতে সাহায্য করে।\n\nCentella Asiatica Leaf Water সমৃদ্ধ এই lightweight toner স্কিনকে soothing feeling দেয় এবং skin barrier fresh রাখতে সহায়তা করে। Alcohol-free formula হওয়ায় এটি sensitive skin এর জন্যও comfortable feel দিতে পারে। 🤍\n\n🌿 Soothing & calming care\n\n💧 Lightweight hydration\n\n✨ Helps refresh tired skin\n\n🤍 Alcohol-free gentle formula', 'price': 1480, 'oldPrice': 1600, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Cosrx-Centella-Water-Alcohol-Free-Toner-150-ml-2-1480.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-526', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, ডার্ক সার্কেল, খুশকি', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 596, 'name': 'Nature Skin Advanced Snail Mucin 4 in 1 Repairing cream ( New ) 102 ml', 'slug': 'nature-skin-advanced-snail-mucin-4-in-1-repairing-cream-new-102-ml', 'category': 'moisturizer', 'categoryBn': 'ময়েশ্চারাইজার', 'brand': 'W. Skin Laboratory', 'short': 'Is your skin feeling dry, rough, or damaged?\nThis Snail Mucin Repairing Cream helps moisturize, nourish, and support skin repair for a softer, healthier-looking glow. 💧\nIts 4-in-1 care formula helps improve hydration, smoothness, and overall skin texture.\nWith regular use, your skin looks fresher, softer, and more naturally radiant. 🤍🌿', 'full': 'স্কিন কি শুষ্ক, রুক্ষ আর গ্লো হারিয়ে ফেলেছে?\n\n✔ ত্বক দেখতে ক্লান্ত ও প্রাণহীন লাগে\n✔ ড্রাইনেস, রাফনেস বা ছোট দাগ দেখা যায়\n✔ স্কিনের ন্যাচারাল গ্লো কমে গেছে\n\nএই\xa0Nature Skin Advanced Snail Mucin 4 in 1 Repairing Cream (New) 102 ml\xa0ত্বককে ময়েশ্চারাইজ, রিপেয়ার ও স্মুথ রাখতে সাহায্য করে। 💧✨\nএর Snail Mucin সমৃদ্ধ ফর্মুলা ত্বককে নরম, ফ্রেশ ও হেলদি লুক দিতে সহায়তা করে। 🤍\nনিয়মিত ব্যবহারে স্কিন আরও গ্লোয়িং, সফট ও প্রাণবন্ত দেখায়।', 'price': 1080, 'oldPrice': 1200, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Nature-Skin-Advanced-Snail-Mucin-4-in-1-Repairing-cream-New-102-ml-3.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-596', 'stock': 50, 'skinType': 'শুষ্ক', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, বয়সের ছাপ প্রতিরোধ, খুশকি', 'tags': ['102ml Snail Mucin Cream', 'Advanced Snail Mucin Repairing Cream', 'Nature Skin Snail Mucin', 'Snail Mucin 4 in 1 Cream', 'Snail Mucin Repair Cream'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 598, 'name': 'Dabo 10 - Second PDRN Bubble Collagen Mask 90 ml', 'slug': 'dabo-10-second-pdrn-bubble-collagen-mask-90-ml', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'DABO', 'short': 'Is your skin feeling dry, rough, or damaged?\nThis Snail Mucin Repairing Cream helps moisturize, nourish, and support skin repair for a softer, healthier-looking glow. 💧\nIts 4-in-1 care formula helps improve hydration, smoothness, and overall skin texture.\nWith regular use, your skin looks fresher, softer, and more naturally radiant. 🤍🌿', 'full': '❓স্কিন কি ডাল, ডিহাইড্রেটেড ও গ্লো হারিয়ে ফেলেছে?\n\n✔ ত্বক শুষ্ক ও রাফ লাগে\n✔ স্কিনের ইলাস্টিসিটি কমে গেছে\n✔ ফেসে ন্যাচারাল গ্লো নেই\n\nএই Dabo 10-Second PDRN Bubble Collagen Mask 90ml ত্বককে দ্রুত রিফ্রেশ ও হাইড্রেট করতে সাহায্য করে। 💧✨\n\nবাবল ফর্মুলা স্কিনকে গভীরভাবে পরিষ্কার করতে সহায়তা করে, আর কোলাজেন সমৃদ্ধ উপাদান ত্বককে আরও সফট, স্মুথ ও প্লাম্প দেখাতে সাহায্য করে। 🤍🌿\n\nনিয়মিত ব্যবহারে ত্বক আরও সতেজ, উজ্জ্বল ও স্বাস্থ্যকর দেখাতে সহায়তা করে। ✨', 'price': 1150, 'oldPrice': 1300, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Dabo-10-Second-PDRN-Bubble-Collagen-Mask-90-ml-2-1150.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-598', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ, ডার্ক সার্কেল', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 603, 'name': 'On the body Rice Therapy Heartleaf Acne Cleanser 150 m', 'slug': 'on-the-body-rice-therapy-heartleaf-acne-cleanser-150-m', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'On The Body', 'short': 'On The Body Rice Therapy Heartleaf Acne Cleanser 150ml is a gentle Korean facial cleanser specially formulated for acne-prone and oily skin. Enriched with Heartleaf Extract, it helps remove excess oil, dirt, and impurities from pores while soothing and refreshing the skin. With regular use, it leaves the skin feeling clean, smooth, balanced, and healthier-looking. 🌿✨', 'full': '❓ব্রণপ্রবণ ও সেনসিটিভ স্কিন নিয়ে চিন্তিত?\n\n✔ অতিরিক্ত তেল ও ময়লা জমে যায়\n✔ ব্রণ ও ছোট ছোট বাম্প দেখা দেয়\n✔ স্কিন সহজেই লালচে ও ইরিটেটেড হয়ে পড়ে\n\nএই On The Body Rice Therapy Heartleaf Acne Cleanser 150ml ত্বককে গভীরভাবে পরিষ্কার করতে সাহায্য করে এবং ব্রণপ্রবণ ত্বককে সতেজ ও আরামদায়ক রাখে। 🌿\n\nHeartleaf Extract সমৃদ্ধ এই ক্লেনজার অতিরিক্ত তেল, ময়লা ও ইমপিউরিটি দূর করে, পাশাপাশি ত্বককে শান্ত রাখতে সহায়তা করে। ✨\nনিয়মিত ব্যবহারে স্কিন থাকে আরও ক্লিন, ফ্রেশ ও স্বাস্থ্যোজ্জ্বল। 🤍', 'price': 900, 'oldPrice': 1100, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/On-the-body-Rice-Therapy-Heartleaf-Acne-Cleanser-150-ml-2-900.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-603', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, তৈলাক্ত ত্বক, ডার্ক সার্কেল, মেছতা, দাগ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 605, 'name': 'Skin’O Anti Dandruff Treatment Shampoo 200ml', 'slug': 'skino-anti-dandruff-treatment-shampoo-200ml', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'Skin’O', 'short': 'Skin’O Anti Dandruff Treatment Shampoo 200ml is a specialized shampoo designed to help control dandruff, reduce scalp discomfort, and keep the scalp clean and refreshed. Its cleansing formula removes excess oil and impurities while promoting healthier-looking, softer, and more manageable hair. ✨🧴', 'full': '❓খুশকি ও চুলকানির সমস্যায় ভুগছেন?\n\n✔ মাথার ত্বকে খুশকি জমে যায়\n✔ স্ক্যাল্পে চুলকানি ও অস্বস্তি অনুভূত হয়\n✔ চুল রুক্ষ ও প্রাণহীন দেখায়\n\nএই Skin’O Anti Dandruff Treatment Shampoo 200ml খুশকি কমাতে এবং স্ক্যাল্পকে পরিষ্কার ও সতেজ রাখতে সাহায্য করে। ✨\n\nএর কার্যকর ফর্মুলা স্ক্যাল্পের অতিরিক্ত তেল ও ময়লা দূর করে, খুশকি নিয়ন্ত্রণে সহায়তা করে এবং চুলকে করে তোলে পরিষ্কার, নরম ও স্বাস্থ্যোজ্জ্বল। 💙', 'price': 350, 'oldPrice': 500, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/skin_O-Anti-Dandruff-Treatment-Shampoo-200ml-removebg-preview1.png'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-605', 'stock': 50, 'skinType': '', 'concern': 'শুষ্ক ত্বক, বয়সের ছাপ প্রতিরোধ, পোরের যত্ন, দাগ', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 607, 'name': 'Skin’O Tea Tree Toner With (Light AHA, BHA)', 'slug': 'skino-tea-tree-toner-with-light-aha-bha', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'Skin’O', 'short': 'Skin’O Tea Tree Toner With Light AHA & BHA is a refreshing toner formulated to help control excess oil, gently exfoliate dead skin cells, and keep pores clear. Infused with Tea Tree Extract, AHA, and BHA, it helps soothe acne-prone skin while promoting a smoother, clearer, and healthier-looking complexion. 🌿✨', 'full': 'ব্রণ, অতিরিক্ত তেল ও বন্ধ পোরের সমস্যায় ভুগছেন?\n\n✔ ত্বকে অতিরিক্ত তেল জমে যায়\n✔ ব্রণ ও ছোট ছোট বাম্প দেখা দেয়\n✔ পোরে ময়লা জমে স্কিন রাফ লাগে\n\nএই Skin’O Tea Tree Toner With Light AHA & BHA ত্বককে পরিষ্কার, সতেজ ও ব্যালান্সড রাখতে সাহায্য করে। 🌿\n\nTea Tree Extract, AHA ও BHA সমৃদ্ধ এই টোনার মৃত কোষ দূর করতে, পোর পরিষ্কার রাখতে এবং ব্রণপ্রবণ ত্বককে শান্ত করতে সহায়তা করে। নিয়মিত ব্যবহারে ত্বক আরও মসৃণ, উজ্জ্বল ও স্বাস্থ্যোজ্জ্বল দেখায়। ✨', 'price': 320, 'oldPrice': 480, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/600by600-Tree-tea-removebg-preview.png'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-607', 'stock': 50, 'skinType': 'তৈলাক্ত, মিশ্র', 'concern': 'ব্রণের যত্ন, তৈলাক্ত ত্বক, মিশ্র ত্বক, বয়সের ছাপ প্রতিরোধ, পোরের যত্ন, খুশকি', 'tags': ['Acne Toner', 'AHA BHA Toner', 'Korean Toner', 'Pore Minimizing Tone', 'Skin’O Tea Tree Toner', 'Skin’O Toner', 'Tea Tree Toner'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 609, 'name': 'Skin’O Lavender Soothing Shower Gel 220ml', 'slug': 'skino-lavender-soothing-shower-gel-220ml', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'Skin’O', 'short': 'Skin’O Lavender Soothing Shower Gel 220ml is a gentle body cleanser that helps remove dirt, excess oil, and impurities while leaving the skin feeling soft, clean, and refreshed. Infused with Lavender Extract, it provides a soothing shower experience and a pleasant long-lasting fragrance. 💜✨', 'full': '❓গোসলের পরও কি ত্বক শুষ্ক ও প্রাণহীন লাগে?\n\n✔ ত্বকে ময়লা ও ঘাম জমে যায়\n✔ স্কিন রাফ ও শুষ্ক অনুভূত হয়\n✔ সারাদিন ফ্রেশ অনুভূতি থাকে না\n\nএই Skin’O Lavender Soothing Shower Gel 220ml ত্বককে মৃদুভাবে পরিষ্কার করে এবং সতেজ অনুভূতি দিতে সাহায্য করে। 💜\n\nLavender Extract সমৃদ্ধ এই শাওয়ার জেল ত্বকের ময়লা ও অতিরিক্ত তেল দূর করে, ত্বককে কোমল ও মসৃণ রাখে। এর মনোরম ল্যাভেন্ডার সুগন্ধ গোসলের সময়কে আরও আরামদায়ক ও রিফ্রেশিং করে তোলে। ✨', 'price': 250, 'oldPrice': 380, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/lavender-removebg-preview.png'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-609', 'stock': 50, 'skinType': '', 'concern': 'মিশ্র ত্বক, মেছতা, খুশকি', 'tags': ['avender Shower Gel', 'Body Wash', 'Fragrant Shower Gel', 'Lavender Body Wash', 'Skin’O Lavender Soothing Shower Gel', 'Skin’O Shower Gel'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 611, 'name': 'Purito Txa 6 Niacinamide 10 Retinal Serum 30 ml', 'slug': 'purito-txa-6-niacinamide-10-retinal-serum-30-ml', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': 'Purito', 'short': 'Purito TXA 6% Niacinamide 10% Retinal Serum 30ml is a powerful skin-renewing serum designed to target dark spots, uneven skin tone, and signs of aging. With Tranexamic Acid, Niacinamide, and Retinal, it helps improve skin clarity, refine pores, and promote a brighter, smoother, and more youthful-looking complexion. ✨', 'full': '❓ডার্ক স্পট, ব্রণ আর বয়সজনিত দাগ নিয়ে চিন্তিত?\n\n✔ ত্বকে ডার্ক স্পট ও পিগমেন্টেশন থাকে\n✔ ব্রণ ও ব্রণের দাগ সহজে কমে না\n✔ স্কিন ডাল ও আনইভেন টোন দেখা যায়\n\nএই Purito TXA 6% Niacinamide 10% Retinal Serum 30ml ত্বককে ব্রাইট, ক্লিয়ার এবং রিফাইন করতে সাহায্য করে। ✨\n\nTranexamic Acid (TXA), Niacinamide এবং Retinal সমৃদ্ধ এই সিরাম ডার্ক স্পট হালকা করতে, পোর ছোট করতে এবং স্কিন টোন ইভেন করতে সহায়তা করে। নিয়মিত ব্যবহারে ত্বক আরও স্মুথ, উজ্জ্বল ও ইউথফুল দেখায়। 💛', 'price': 1700, 'oldPrice': 1950, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/Purito-Txa-6-Niacinamide-10-Retinal-Serum-30-ml-21700.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-611', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, মিশ্র ত্বক, পোরের যত্ন, খুশকি', 'tags': ['Niacinamide Serum'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 614, 'name': 'Skin’O Acne + Spot Treatment Serum', 'slug': 'skino-acne-spot-treatment-serum', 'category': 'serum', 'categoryBn': 'সিরাম', 'brand': 'Medicube', 'short': 'Medicube Kojic Acid Turmeric Night Wrapping Mask is an overnight skincare treatment designed to brighten and hydrate dull, tired skin. Enriched with Kojic Acid and Turmeric, it helps reduce dark spots, tan, and uneven skin tone while improving overall skin radiance. With regular use, it leaves the skin soft, smooth, and glowing by morning. ✨', 'full': '❓স্কিন কি ডাল, ট্যানড ও প্রাণহীন দেখাচ্ছে?\n\n✔ মুখে ডার্ক স্পট ও একনে মার্ক রয়েছে\n✔ স্কিন আগের মতো ব্রাইট দেখায় না\n✔ ত্বক রাফ ও ডিহাইড্রেটেড লাগে\n✔ আনইভেন স্কিন টোনের কারণে ফেস ক্লান্ত দেখায়\n\n✨ Medicube Kojic Acid Turmeric Night Wrapping Mask ত্বককে রাতভর হাইড্রেট, ব্রাইট ও গ্লোয়িং রাখতে সাহায্য করে।\nKojic Acid ও Turmeric সমৃদ্ধ এই overnight wrapping mask ডার্ক স্পট, ট্যান ও ডালনেস কমাতে সহায়তা করে এবং স্কিনকে সফট, স্মুথ ও রেডিয়েন্ট দেখাতে সাহায্য করে। 🤍\n\n🌙 Overnight glow care\n💛 Helps improve uneven skin tone\n💧 Hydrating & nourishing formula', 'price': 490, 'oldPrice': 600, 'images': ['https://perbelo.com/wp-content/uploads/2026/05/skin_O-Acne-Spot-Treatment-Serum-30ml-removebg-preview.png'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-614', 'stock': 50, 'skinType': 'শুষ্ক', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, বয়সের ছাপ প্রতিরোধ, ডার্ক সার্কেল, খুশকি', 'tags': ['Kojic Acid Mask', 'Medicube', 'Medicube Mask', 'Night Wrapping Mask', 'Overnight Mask', 'Turmeric Mask'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 637, 'name': 'Lebelage Black Snail Eye Cream EX 40ML', 'slug': 'lebelage-black-snail-eye-cream-ex-40ml', 'category': 'moisturizer', 'categoryBn': 'ময়েশ্চারাইজার', 'brand': 'LEBELAGE', 'short': 'Lebelage Black Snail Eye Cream EX 40ML is a nourishing eye cream formulated with snail secretion filtrate and soothing ingredients to help hydrate, smooth, and revitalize the delicate skin around the eyes. It helps reduce the appearance of dryness and tired-looking under-eyes for a refreshed look.', 'full': '❓চোখের নিচে কি ডার্ক সার্কেল, শুষ্কতা বা ক্লান্ত ভাব দেখা যায়?\n\n✔ চোখের নিচে কালচে দাগ\n\n✔ শুষ্ক ও রুক্ষ আন্ডার-আই এরিয়া\n\n✔ ফাইন লাইন ও বয়সের ছাপ\n\n✔ চোখের চারপাশে নিস্তেজ ভাব\n\nহয়তো আপনার আন্ডার-আই এরিয়ার দরকার স্নেইল মিউসিনের পুষ্টিকর যত্ন। 🐌✨\n\nLebelage Black Snail Eye Cream EX স্নেইল সিক্রেশন ফিল্ট্রেট, সেন্টেলা ও ময়েশ্চারাইজিং উপাদান সমৃদ্ধ, যা চোখের চারপাশের ত্বককে হাইড্রেটেড, মসৃণ ও সতেজ রাখতে সাহায্য করে। নিয়মিত ব্যবহারে আন্ডার-আই এরিয়া আরও উজ্জ্বল ও প্রাণবন্ত দেখাতে পারে। 💖', 'price': 450, 'oldPrice': 600, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/Lebelage-Black-Snail-Eye-Cream-EX-40ML-4.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-637', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, মিশ্র ত্বক, ডার্ক সার্কেল, খুশকি', 'tags': ['body care', 'body cream', 'breauty', 'cream', 'dark cyrcle', 'dry skin', 'hydrolnic cream', 'skin care'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 642, 'name': 'Skin’O Refreshing Micellar Cleansing Water', 'slug': 'skino-refreshing-micellar-cleansing-water', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'Skin’O', 'short': 'Skin’O Refreshing Micellar Cleansing Water gently removes makeup, dirt, excess oil, and impurities while keeping the skin refreshed, clean, and hydrated. Suitable for daily use on all skin types.\n\nTags:', 'full': '❓মেকআপ, সানস্ক্রিন বা সারাদিনের ধুলো-ময়লা কি সহজে পরিষ্কার হচ্ছে না?\n\n✔ স্কিনে জমে থাকা ময়লা ও অতিরিক্ত তেল\n\n✔ মেকআপ ও সানস্ক্রিনের অবশিষ্টাংশ\n\n✔ স্কিন রাফ ও ক্লান্ত দেখায়\n\n💧 Skin’O Refreshing Micellar Cleansing Water আপনার ত্বককে গভীরভাবে পরিষ্কার করতে সাহায্য করে, মেকআপ ও ময়লা সহজেই দূর করে এবং স্কিনকে রাখে ফ্রেশ ও হাইড্রেটেড।\n\n🌿 এর মৃদু ফর্মুলা ত্বককে শুষ্ক না করে পরিষ্কার করে, ফলে প্রতিদিনের স্কিনকেয়ার রুটিনে এটি হতে পারে একটি আদর্শ ক্লেনজিং সলিউশন।\n\n✨ নিয়মিত ব্যবহারে ত্বক অনুভব করবে আরও পরিষ্কার, সতেজ ও আরামদায়ক।\n\nব্যবহারের নিয়ম:\n\nএকটি কটন প্যাডে পর্যাপ্ত পরিমাণ Micellar Cleansing Water নিয়ে মুখ, চোখ ও ঠোঁটের মেকআপ এবং ময়লা আলতোভাবে মুছে ফেলুন। প্রয়োজন হলে পুনরায় ব্যবহার করুন।', 'price': 270, 'oldPrice': 400, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skin_O-Refreshing-Micellar-Cleansing-Water-100ml-removebg-preview.png'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-642', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ, পোরের যত্ন, মেছতা, খুশকি', 'tags': ['best micellar wate', 'Body Wash', 'clean skin care', 'dirt and oil remover', 'gentle face cleanser', 'gentle skincare products', 'healthy skin routine', 'hydrating cleanser', 'makeup remover water', 'micellar cleansing water Bangladesh', 'Skin’O Refreshing Micellar Cleansing Water', 'waterproof makeup remover'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 647, 'name': "Skin'O Miracle Anti Acne Cleansing Foam 100ml", 'slug': 'skino-miracle-anti-acne-cleansing-foam-100ml', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'Skin’O', 'short': "Skin'O Miracle Anti Acne Cleansing Foam is a gentle yet powerful face cleanser designed for oily and acne-prone skin. Enriched with Salicylic Acid, it deeply cleans pores, controls excess oil, and helps reduce acne while keeping the skin fresh, clean, and balanced.", 'full': 'Description\n\n❓ত্বকে কি বারবার ব্রণ হচ্ছে? অতিরিক্ত তেল আর clogged pores-এর কারণে কি স্কিন দেখতে নিস্তেজ লাগছে?\n\n✔ মুখে অতিরিক্ত তেল (Sebum) জমে যায়\n✔ ব্রণ, ব্ল্যাকহেডস ও ছোট ছোট বাম্প দেখা দেয়\n✔ Pores বন্ধ হয়ে স্কিন রাফ ও আনইভেন লাগে\n\n🫧 Skin’O Miracle Anti Acne Cleansing Foam বিশেষভাবে Acne-Prone ও Oily Skin-এর জন্য তৈরি। এতে থাকা Salicylic Acid (BHA) ত্বকের গভীরে প্রবেশ করে pores-এর ভেতরের ময়লা, অতিরিক্ত তেল এবং dead skin cells পরিষ্কার করতে সাহায্য করে।\n\n🌿 এটি ত্বককে গভীরভাবে পরিষ্কার করে, ব্রণের কারণ হওয়া impurities দূর করতে সহায়তা করে এবং স্কিনকে রাখে ফ্রেশ ও রিফ্রেশড।\n\n✨ নিয়মিত ব্যবহারে ত্বক অনুভব করবে আরও পরিষ্কার, মসৃণ ও স্বাস্থ্যকর। ব্রণপ্রবণ ত্বকের জন্য এটি হতে পারে আপনার দৈনন্দিন skincare routine-এর একটি গুরুত্বপূর্ণ ধাপ।\n\n✅ মূল উপকারিতা\n\nঅতিরিক্ত তেল (Sebum) নিয়ন্ত্রণে সাহায্য করে\n\nব্রণ ও clogged pores কমাতে সহায়তা করে\n\nব্ল্যাকহেডস ও হোয়াইটহেডস দূর করতে সাহায্য করে\n\nত্বকের ময়লা ও dead skin cells পরিষ্কার করে\n\nস্কিনকে সতেজ, পরিষ্কার ও মসৃণ অনুভব করায়\n\n🧴 ব্যবহারের নিয়ম\n\nপর্যাপ্ত পরিমাণ Skin’O Miracle Anti Acne Cleansing Foam হাতে নিয়ে পানি দিয়ে ফেনা তৈরি করুন। এরপর ভেজা মুখে আলতোভাবে ম্যাসাজ করুন এবং পরিষ্কার পানি দিয়ে ধুয়ে ফেলুন। সকালে ও রাতে ব্যবহার করুন।', 'price': 280, 'oldPrice': 320, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/Gemini_Generated_Image_r60b0ur60b0ur60b.jpg', 'https://perbelo.com/wp-content/uploads/2026/06/skino-miracle-anti-acne-cleansing-foam.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-647', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন, পোরের যত্ন', 'tags': ['#acnecleanser', '#acneproneskin', '#antiacnefoam', '#salicylicacidcleanser', '#skincareroutine'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 679, 'name': "Skin'O Niacinamide & Green Tea Gel Moisturizer | Daily Hydration & Oil Control", 'slug': 'skino-niacinamide-green-tea-gel-moisturizer-daily-hydration-oil-control', 'category': 'moisturizer', 'categoryBn': 'ময়েশ্চারাইজার', 'brand': 'Skin’O', 'short': "Skin'O Daily Gel Moisturizer with Niacinamide & Green Tea is a lightweight, oil-free gel moisturizer designed to provide long-lasting hydration while helping to control excess oil and improve overall skin tone. Enriched with Niacinamide (Vitamin B3) and Green Tea Extract, this daily face moisturizer helps keep the skin fresh, balanced, and healthy-looking without feeling heavy or greasy.\n\nThis hydrating gel moisturizer is ideal for oily skin, combination skin, and acne-prone skin, delivering essential moisture while minimizing shine and supporting a smoother complexion. The fast-absorbing formula helps soothe the skin, refine the appearance of pores, and promote a brighter, more even skin tone.\n\nRegular use of Skin'O Niacinamide & Green Tea Gel Moisturizer can help maintain skin hydration, improve skin texture, and support a healthy skin barrier. Its non-sticky, lightweight texture makes it perfect for daily skincare routines and suitable for Bangladesh's humid weather.", 'full': "Description\n\n❓ময়েশ্চারাইজার ব্যবহার করার পরও কি স্কিন শুষ্ক, অয়েলি বা নিস্তেজ দেখায়?\n\n✔ ত্বকে পর্যাপ্ত হাইড্রেশন থাকে না\n✔ অতিরিক্ত তেলের কারণে স্কিন আঠালো লাগে\n✔ স্কিন টোন আনইভেন ও ক্লান্ত দেখায়\n\nSkin'O Daily Gel Moisturizer with Niacinamide & Green Tea একটি হালকা, নন-স্টিকি জেল ময়েশ্চারাইজার যা ত্বককে দীর্ঘসময় হাইড্রেটেড রাখতে সাহায্য করে। এতে থাকা Niacinamide স্কিন টোন উন্নত করতে এবং অতিরিক্ত তেল নিয়ন্ত্রণে সহায়তা করে, আর Green Tea Extract ত্বককে শান্ত ও সতেজ অনুভব করায়।\n\nএর দ্রুত শোষণযোগ্য জেল ফর্মুলা ত্বকে ভারী অনুভূতি তৈরি করে না, ফলে এটি Oily, Combination ও Acne-Prone Skin-এর জন্যও উপযোগী।\n\n\xa0নিয়মিত ব্যবহারে ত্বক দেখাবে আরও মসৃণ, ফ্রেশ, হাইড্রেটেড ও স্বাস্থ্যকর।\n\n\xa0মূল উপকারিতা\n\nত্বককে গভীরভাবে হাইড্রেট করে\n\nঅতিরিক্ত তেল নিয়ন্ত্রণে সাহায্য করে\n\nস্কিনকে ফ্রেশ ও সুতিং অনুভূতি দেয়\n\nস্কিন টোন উজ্জ্বল ও সমান দেখাতে সহায়তা করে\n\nহালকা জেল টেক্সচার, দ্রুত শোষিত হয়\n\nপ্রতিদিন ব্যবহারের জন্য উপযোগী\n\n\xa0ব্যবহারের নিয়ম\n\nফেসওয়াশ ও টোনার ব্যবহারের পর প্রয়োজনমতো Skin'O Daily Gel Moisturizer with Niacinamide & Green Tea মুখ ও গলায় লাগান। আলতোভাবে ম্যাসাজ করুন যতক্ষণ না সম্পূর্ণ শোষিত হয়। সকালে ও রাতে ব্যবহার করুন।", 'price': 350, 'oldPrice': 420, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/e47329be-d96b-4272-be43-e65740dbeb9b.png', 'https://perbelo.com/wp-content/uploads/2026/06/skin-o-daily-gel-moisturizer-with-niacinamide-green-tea-70ml.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-679', 'stock': 50, 'skinType': 'তৈলাক্ত', 'concern': 'ব্রণের যত্ন, তৈলাক্ত ত্বক, ত্বকের উজ্জ্বলতা, পোরের যত্ন', 'tags': ['#acneproneskin', '#GlowingSkin', '#HealthySkin', '#HydratedSkin', '#SkincareBangladesh'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 691, 'name': 'Dabo Shea Butter Skin Relief Hand Cream', 'slug': 'dabo-shea-butter-skin-relief-hand-cream', 'category': 'moisturizer', 'categoryBn': 'ময়েশ্চারাইজার', 'brand': 'DABO', 'short': 'Dabo Shea Butter Skin Relief Hand Cream 75ml deeply nourishes and moisturizes dry hands. Enriched with Shea Butter, it helps restore softness, prevent dryness, and keep hands smooth and healthy without a greasy feel.', 'full': '❓হাত কি শুষ্ক, রুক্ষ ও প্রাণহীন দেখাচ্ছে?\n\n✔ হাতের ত্বক শুষ্ক ও খসখসে হয়ে যায়\n\n✔ বারবার হাত ধোয়ার কারণে ময়েশ্চার হারিয়ে ফেলে\n\n✔ হাতের ত্বকে টানটান ও অস্বস্তিকর অনুভূতি হয়\n\nDabo Shea Butter Skin Relief Hand Cream আপনার হাতের ত্বককে গভীরভাবে ময়েশ্চারাইজ করে এবং দীর্ঘক্ষণ নরম ও মসৃণ রাখতে সাহায্য করে। এতে থাকা Shea Butter ত্বকের শুষ্কতা কমিয়ে প্রয়োজনীয় পুষ্টি প্রদান করে, ফলে হাতের ত্বক থাকে কোমল, স্বাস্থ্যোজ্জ্বল ও আরামদায়ক।', 'price': 450, 'oldPrice': 600, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/Dabo-Skin-Relief-Hand-Cream-Shea-Butter-75-ml-5-450.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-691', 'stock': 50, 'skinType': '', 'concern': 'শুষ্ক ত্বক, তৈলাক্ত ত্বক, পোরের যত্ন, ডার্ক সার্কেল, খুশকি', 'tags': ['dabo shea butter hand cream', 'dabo shea butter skin relief hand cream', 'hand hydration cream', 'healthy skin care', 'hydrating hand cream', 'korean hand cream', 'moisturizing hand cream', 'shea butter hand cream'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 693, 'name': 'Dr.Althea Pure Grinding Cleansing Balm 50 ml', 'slug': 'dr-althea-pure-grinding-cleansing-balm-50-ml', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'DABO', 'short': 'Dr.Althea Pure Grinding Cleansing Balm 50ml is a gentle Korean cleansing balm that effectively removes makeup, sunscreen, excess oil, and impurities while keeping the skin soft, hydrated, and refreshed.', 'full': '❓মেকআপ, সানস্ক্রিন ও ত্বকের গভীরের ময়লা কি সহজে পরিষ্কার হচ্ছে না?\n\n✔ ওয়াটারপ্রুফ মেকআপ সম্পূর্ণভাবে উঠছে না\n\n✔ পোরসের ভেতরে ময়লা ও অতিরিক্ত তেল জমে যাচ্ছে\n\n✔ ক্লেনজিংয়ের পর ত্বক শুষ্ক ও টানটান লাগে\n\nDr.Althea Pure Grinding Cleansing Balm একটি প্রিমিয়াম কোরিয়ান ক্লেনজিং বাম যা মেকআপ, সানস্ক্রিন, অতিরিক্ত তেল এবং ত্বকের জমে থাকা ময়লা কার্যকরভাবে পরিষ্কার করতে সাহায্য করে। এর বিশেষ Grinding Packaging ডিজাইন প্রোডাক্টকে আরও স্বাস্থ্যকর ও সহজে ব্যবহারযোগ্য করে তোলে।\n\nত্বকের উপর বামটি গলে গিয়ে সিল্কি অয়েলে পরিণত হয়, যা গভীরভাবে পরিষ্কার করলেও ত্বকের প্রাকৃতিক আর্দ্রতা নষ্ট করে না। ফলে ত্বক থাকে পরিষ্কার, নরম ও সতেজ', 'price': 1650, 'oldPrice': 1800, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/Dr.Althea-Pure-Grinding-Cleansing-Balm-50-ml-1-1650.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-693', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র, সংবেদনশীল', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ, পোরের যত্ন, ডার্ক সার্কেল, দাগ, খুশকি, সংবেদনশীল ত্বক', 'tags': ['double cleansing', 'dr althea cleansing balm', 'dr althea pure grinding cleansing balm', 'korean cleansing balm', 'korean skincare', 'makeup remover balm', 'pore cleansing balm', 'sensitive skin cleanse'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 705, 'name': 'Dabo Rice PDRN Galactomy Glow Milky Toner 140 ml', 'slug': 'dabo-rice-pdrn-galactomy-glow-milky-toner-140-ml', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'DABO', 'short': 'A nourishing milky toner enriched with Rice Extract, PDRN, and Galactomyces to deeply hydrate, support the skin barrier, and enhance natural radiance. Its lightweight formula absorbs quickly, leaving the skin soft, smooth, and glowing.', 'full': '❓ আপনার ত্বক কি শুষ্ক, নিস্তেজ ও প্রাণহীন দেখায়?\n\n✔ ত্বকে hydration কমে যাচ্ছে\n✔ Skin tone dull ও ক্লান্ত দেখায়\n✔ মুখে healthy glow নেই\n✔ Skin barrier দুর্বল মনে হয়\n\nহয়তো আপনার ত্বকের দরকার Rice, PDRN ও Galactomyces-এর nourishing care। 🌾✨\n\nDabo Rice PDRN Galactomy Glow Milky Toner 140ml ত্বককে গভীরভাবে hydrate করতে, moisture balance বজায় রাখতে এবং প্রাকৃতিক glow ফিরিয়ে আনতে সাহায্য করে। এর milky texture দ্রুত ত্বকে মিশে যায়, ত্বককে করে নরম, মসৃণ ও refreshed।\n\n✨ মূল উপকারিতা:\n\n✅ Deep hydration প্রদান করে\n✅ Skin barrier support করতে সাহায্য করে\n✅ Dull skin-এ healthy glow আনে\n✅ ত্বককে নরম ও supple রাখে\n✅ Dryness ও roughness কমাতে সহায়তা করে\n✅ পরবর্তী skincare products ভালোভাবে absorb হতে সাহায্য করে', 'price': 1200, 'oldPrice': 1450, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/Dabo-Rice-Pdrn-Galactomy-Glow-Milky-Toner-140-ml-5-1200.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-705', 'stock': 50, 'skinType': 'শুষ্ক, মিশ্র', 'concern': 'শুষ্ক ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা', 'tags': ['dabo', 'dabo cream', 'dabo product', 'Dabo Rice PDRN Galactomy Glow Milky Toner', 'facial', 'facial care.', 'Glass Skin Toner', 'Hydrating Toner', 'korean skincare', 'skin care cream', 'skincare products'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 711, 'name': 'Innsaei Pure Radiance Body Oil', 'slug': 'innsaei-pure-radiance-body-oil', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'Innsaei', 'short': 'A lightweight moisturizing body oil designed for deep hydration, dry skin care, and a natural healthy glowing skin effect. This nourishing body oil absorbs quickly without greasiness, helping to improve skin softness, smooth texture, and overall radiant skin care. Perfect for daily body care routine, it leaves your skin soft, silky, and beautifully glowing. ✨', 'full': '❓আপনার ত্বকেও কি এই সমস্যাগুলো আছে?\n\n✔ শুষ্ক ও রুক্ষ ত্বক\n✔ নিস্তেজ ও প্রাণহীন স্কিন\n✔ মসৃণতা ও glow-এর অভাব\n✔ স্কিনে আর্দ্রতার ঘাটতি\n\nহয়তো আপনার ত্বকের দরকার Innsaei Pure Radiance Body Oil এর গভীর পুষ্টি ও hydration। ✨\nএই body oil ত্বককে গভীরভাবে moisturize করে, skin softness বাড়ায় এবং natural healthy glow ফিরিয়ে আনে। 💛', 'price': 432, 'oldPrice': 490, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/innsaei-pure-radiance-body-oil.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-711', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, তৈলাক্ত ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, পোরের যত্ন', 'tags': [], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 712, 'name': 'Innsaei Low pH Daily Gel Cleanser 5.5', 'slug': 'innsaei-low-ph-daily-gel-cleanser-5-5', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'Innsaei', 'short': "Innsaei Low pH Daily Gel Cleanser 5.5 | Gentle Hydrating Face Wash\n\nInnsaei Low pH Daily Gel Cleanser 5.5 is a gentle, skin-friendly face wash designed to cleanse impurities while maintaining the skin's natural pH balance. Enriched with skin-loving ingredients, this hydrating gel cleanser helps remove excess oil, dirt, and daily buildup without stripping moisture. Its lightweight formula supports a healthy skin barrier, leaving skin fresh, soft, and balanced. Perfect for oily, sensitive, combination, and acne-prone skin, this daily cleanser promotes a clean, healthy-looking complexion.", 'full': 'Innsaei Low pH Daily Gel Cleanser 5.5\n\n❓ফেসওয়াশ ব্যবহারের পরও কি ত্বক শুষ্ক, টানটান বা সংবেদনশীল অনুভব হয়?\n\n✔ মুখ ধোয়ার পর ত্বক রুক্ষ লাগে\n\n✔ অতিরিক্ত তেল ও ময়লা পুরোপুরি পরিষ্কার হয় না\n\n✔ Skin barrier দুর্বল হয়ে ত্বক সহজেই irritate হয়\n\n💙 Innsaei Low pH Daily Gel Cleanser 5.5 একটি মৃদু জেল ক্লেনজার যা ত্বকের প্রাকৃতিক pH balance বজায় রেখে গভীরভাবে পরিষ্কার করতে সাহায্য করে। এর Low pH 5.5 Formula ত্বকের natural moisture barrier রক্ষা করে, ফলে মুখ ধোয়ার পর ত্বক শুষ্ক বা টানটান লাগে না।\n\n🌿 এই gentle daily cleanser অতিরিক্ত তেল, ধুলাবালি, sunscreen residue এবং দৈনন্দিন ময়লা পরিষ্কার করতে সাহায্য করে। Sensitive, Oily, Combination এবং Acne-Prone Skin-এর জন্য এটি একটি আদর্শ face cleanser।\n\n✨ নিয়মিত ব্যবহারে ত্বক থাকবে আরও পরিষ্কার, সতেজ, মসৃণ ও স্বাস্থ্যকর।\n\n✅ মূল উপকারিতা\n\nত্বকের pH balance বজায় রাখতে সাহায্য করে\n\nSkin barrier রক্ষা করে\n\nঅতিরিক্ত তেল ও ময়লা পরিষ্কার করে\n\nত্বককে শুষ্ক না করে gentle cleansing প্রদান করে\n\nSensitive ও Acne-Prone Skin-এর জন্য উপযোগী\n\nত্বককে ফ্রেশ, নরম ও হাইড্রেটেড অনুভূতি দেয়\n\nপ্রতিদিন ব্যবহারের জন্য উপযুক্ত\n\n🧴 ব্যবহারের নিয়ম\n\nপ্রথমে মুখ ভিজিয়ে নিন। এরপর পরিমাণমতো Innsaei Low pH Daily Gel Cleanser 5.5 হাতে নিয়ে মুখে আলতোভাবে ম্যাসাজ করুন। ৩০-৬০ সেকেন্ড পরিষ্কার করার পর পানি দিয়ে ধুয়ে ফেলুন। প্রতিদিন সকাল ও রাতে ব্যবহার করুন।\n\n✨ Healthy, Balanced & Fresh Skin-এর জন্য প্রতিদিন ব্যবহার করুন Innsaei Low pH Daily Gel Cleanser 5.5।', 'price': 316, 'oldPrice': 360, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/innsaei-low-ph-daily-gel-cleanser-55-new-316.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-712', 'stock': 50, 'skinType': 'তৈলাক্ত, মিশ্র', 'concern': 'ব্রণের যত্ন, তৈলাক্ত ত্বক, মিশ্র ত্বক, ডার্ক সার্কেল, মেছতা, খুশকি', 'tags': ['#HealthySkin', 'Combination Skin', 'Deep Cleansing', 'face care', 'facial', 'facial care.', 'Glowing Skin', 'Healthy Complexion', 'Hydrated Skin', 'innsaie', 'innsaie skin care', 'k beauty', 'korean skincare', 'Oily Skin Care', 'Sensitive Skin Care', 'skin care', 'Skin care Bangladesh'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 819, 'name': 'Innsaei Salicylic Acid Acne Solution Cleansing Foam', 'slug': 'innsaei-salicylic-acid-acne-solution-cleansing-foam', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'Innsaei', 'short': 'Innsaei Salicylic Acid Acne Solution Cleansing Foam is an organic-inspired facial cleanser designed for acne-prone and oily skin. Enriched with Salicylic Acid, it helps deeply cleanse pores, remove excess oil, and wash away impurities for a fresh, healthy-looking complexion. This gentle daily face wash supports clear skin, oil control, and pore care without over-drying, making it an ideal addition to your natural skincare routine.', 'full': '❓ ব্রণ, অতিরিক্ত তেলতেলে ভাব ও বন্ধ পোরসের সমস্যায় ভুগছেন?\n\n✔ বারবার acne ফিরে আসছে?\n\n✔ মুখে অতিরিক্ত oil জমে ত্বক আঠালো লাগে?\n\n✔ Blackheads ও clogged pores-এর কারণে ত্বক রুক্ষ দেখায়?\n\n✨ Innsaei Salicylic Acid Acne Solution Cleansing Foam হলো একটি গভীরভাবে পরিষ্কার করা acne care cleanser যা ত্বকের অতিরিক্ত তেল, ময়লা ও পোরসে জমে থাকা impurities দূর করতে সাহায্য করে।\n\n💧 Salicylic Acid সমৃদ্ধ এই cleansing foam ত্বককে gentle exfoliation-এর মাধ্যমে পরিষ্কার রাখতে সাহায্য করে, clogged pores কমাতে সহায়তা করে এবং acne-prone skin-এর জন্য সতেজ অনুভূতি প্রদান করে।\n\n🌿 এর soft foaming formula ত্বককে শুষ্ক না করে পরিষ্কার করে, excess sebum control করতে সাহায্য করে এবং ত্বককে করে আরও ফ্রেশ, মসৃণ ও পরিষ্কার।\n\n✨ মূল উপকারিতা\n\n✅ অতিরিক্ত তেল ও ময়লা পরিষ্কার করতে সাহায্য করে\n\n✅ Acne-prone skin-এর জন্য উপযোগী\n\n✅ Pores পরিষ্কার রাখতে সহায়তা করে\n\n✅ Blackheads ও clogged pores কমাতে সাহায্য করে\n\n✅ ত্বককে ফ্রেশ ও পরিষ্কার অনুভূতি দেয়\n\n✅ Gentle cleansing-এর মাধ্যমে ত্বককে সতেজ রাখে\n\n✅ দৈনন্দিন ব্যবহারের জন্য উপযোগী\n\n🧴 ব্যবহারের নিয়ম\n\nপ্রথমে মুখ ভিজিয়ে নিন। পরিমাণমতো Cleansing Foam হাতে নিয়ে ফেনা তৈরি করুন এবং মুখে আলতোভাবে ম্যাসাজ করুন। এরপর পরিষ্কার পানি দিয়ে ধুয়ে ফেলুন। প্রতিদিন সকাল ও রাতে ব্যবহার করুন ভালো ফলাফলের জন্য।', 'price': 330, 'oldPrice': 400, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/jkdh.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-819', 'stock': 50, 'skinType': 'তৈলাক্ত, মিশ্র', 'concern': 'ব্রণের যত্ন, তৈলাক্ত ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ, পোরের যত্ন, খুশকি', 'tags': ['#SalicylicAcid #', 'Acne-Prone Skin Care', 'Deep Pore Cleansing', 'Face Wash', 'facewash', 'Gentle Facial Cleanser', 'Innsaei', 'innsaei facewash', 'InnsaeiCleansingFoam', 'innsaie skin care', 'Natural Face Wash', 'Oil Control Face Wash', 'Organic Acne Care', 'Organic Skincare'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 843, 'name': "Skin'O Niacinamide Ultra Light Glow Toner", 'slug': 'skino-niacinamide-ultra-light-glow-toner', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'Skin’O', 'short': "Skin'O Niacinamide Ultra Light Glow Toner\n\nSkin'O Niacinamide Ultra Light Glow Toner is an organic-inspired brightening toner designed to hydrate, refresh, and enhance your skin's natural glow. Enriched with Niacinamide, it helps improve uneven skin tone, control excess oil, and refine the appearance of pores for a smoother, healthier-looking complexion. This lightweight daily toner supports radiant skin, balanced hydration, and gentle pore care without feeling sticky, making it a perfect addition to your natural skincare routine. ✨🌿", 'full': "❓ ত্বক কি নিস্তেজ, অসমান স্কিন টোন ও অতিরিক্ত তেলতেলে ভাবের কারণে প্রাণহীন দেখাচ্ছে?\n\n✔ মুখে dullness ও lack of glow আছে?\n\n✔ Excess oil-এর কারণে ত্বক আঠালো লাগে?\n\n✔ Pores বড় দেখায় এবং skin texture অসমান মনে হয়?\n\n✨ Skin'O Niacinamide Ultra Light Glow Toner হলো একটি lightweight brightening toner যা ত্বককে hydrate করতে, excess oil balance করতে এবং healthy glow ফিরিয়ে আনতে সাহায্য করে।\n\n💧 Niacinamide সমৃদ্ধ এই toner ত্বকের উজ্জ্বলতা বাড়াতে, uneven skin tone-এর উপস্থিতি কমাতে এবং pores-এর appearance minimize করতে সহায়তা করে। এটি ত্বককে সতেজ, মসৃণ ও radiant দেখাতে সাহায্য করে।\n\n🌿 এর ultra-light formula দ্রুত ত্বকে শোষিত হয়, sticky feeling তৈরি করে না এবং skin barrier-এর যত্ন নিয়ে ত্বককে দীর্ঘ সময় fresh অনুভব করায়।\n\n✨ মূল উপকারিতা\n\n✅ ত্বকে healthy glow আনতে সাহায্য করে\n✅ Excess oil control করতে সহায়তা করে\n✅ Uneven skin tone-এর appearance উন্নত করতে সাহায্য করে\n✅ Pores-এর দৃশ্যমানতা কমাতে সহায়তা করে\n✅ Skin texture মসৃণ দেখাতে সাহায্য করে\n✅ ত্বককে hydrate ও refresh রাখে\n✅ Daily skincare routine-এর জন্য উপযোগী\n\n🧴 ব্যবহারের নিয়ম\n\nমুখ পরিষ্কার করার পর একটি cotton pad বা হাতের তালুতে পরিমাণমতো toner নিন। আলতোভাবে পুরো মুখ ও গলায় apply করুন। সম্পূর্ণ শোষিত হলে serum ও moisturizer ব্যবহার করুন। প্রতিদিন সকাল ও রাতে ব্যবহার করতে পারেন ভালো ফলাফলের জন্য।", 'price': 300, 'oldPrice': 350, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-niacinamide-ultra-light-glow-toner-4.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-843', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত, মিশ্র', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, তৈলাক্ত ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ, পোরের যত্ন, মেছতা', 'tags': ['BrighteningToner', 'Daily Skincare', 'FaceToner', 'Glass Skin', 'GlowToner', 'HealthyGlow', 'Hydrating Toner', 'k beauty', 'korean skincare', 'NaturalSkincare', 'NiacinamideToner', 'Oil Control', 'PoreCare', 'Radian tSkin', 'Skincare', 'skino'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 853, 'name': 'Skin’O Refresh Your Skin Deep Ocean Mineral Shower Gel', 'slug': 'skino-refresh-your-skin-deep-ocean-mineral-shower-gel', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'Skin’O', 'short': 'Description:\n\nSkin’O Refresh Your Skin Deep Ocean Mineral Shower Gel is a hydrating body wash enriched with ocean minerals that deeply cleanses, refreshes, and nourishes the skin. This organic-inspired shower gel helps remove dirt and impurities while maintaining skin moisture, leaving your body soft, smooth, and glowing with long-lasting freshness. Perfect for daily body care, it revives dull, dry, and tired skin naturally.', 'full': '❓ আপনার ত্বক কি গোসলের পরও শুষ্ক, টানটান ও নিষ্প্রাণ লাগে?\n\n✔ Skin hydration কমে যাচ্ছে\n\n✔ ত্বক রুক্ষ ও dry অনুভব হয়\n\n✔ Fresh ও clean feeling বেশিক্ষণ থাকে না\n\n✔ Skin dull ও tired দেখায়\n\nহয়তো আপনার ত্বকের দরকার Deep Ocean Mineral-এর refreshing care 🌊✨\n\nSkin’O Refresh Your Skin Deep Ocean Mineral Shower Gel ত্বককে গভীরভাবে পরিষ্কার করতে, প্রাকৃতিক hydration বজায় রাখতে এবং দীর্ঘস্থায়ী fresh feeling দিতে সাহায্য করে। এর ocean mineral-rich formula ত্বককে করে soft, smooth ও revitalized।\n\n✨ মূল উপকারিতা:\n\n✅ Deep cleansing করে skin impurities দূর করে\n\n✅ Ocean minerals দিয়ে skin hydrate রাখতে সাহায্য করে\n\n✅ Long-lasting fresh ও clean feeling দেয়\n\n✅ Dryness ও roughness কমাতে সহায়তা করে\n\n✅ Skin কে soft, smooth ও refreshed রাখে\n\n✅ Shower এর পরও healthy glow ও comfort অনুভব করায়', 'price': 250, 'oldPrice': 350, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-refresh-your-skin-deep-ocean-mineral-shower-gel-220.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-853', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন', 'tags': ['Body Wash', 'Daily Body Care', 'Deep Ocean Mineral', 'Fresh Skin', 'Glow Skin', 'Hydrating Body Wash', 'Moisturizing Shower Gel', 'Ocean Mineral Care', 'Shower Gel', 'Skincare Routine', 'skino', 'Smooth Skin', 'SoftSkin'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 857, 'name': "skin'O Glow Your Skin Rose Scented Shower Gel", 'slug': 'skino-glow-your-skin-rose-scented-shower-gel', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'Skin’O', 'short': 'Short Description:\n\nSkin’O Glow Your Skin Rose Scented Shower Gel gently cleanses the skin while providing long-lasting rose fragrance. Enriched with a moisturizing formula, it helps keep skin soft, smooth, and refreshed, while adding a natural glow and floral freshness to your daily shower routine.', 'full': '❓ আপনার ত্বক কি গোসলের পরও dry, dull ও fresh feeling হারিয়ে ফেলে?\n\n✔ Skin hydration কমে যায়\n\n✔ ত্বক নিস্তেজ ও ক্লান্ত দেখায়\n\n✔ Soft ও smooth feeling থাকে না\n\n✔ Fragrance খুব দ্রুত চলে যায়\n\nহয়তো আপনার ত্বকের দরকার Rose-এর gentle & romantic care 🌹✨\n\nSkin’O Glow Your Skin Rose Scented Shower Gel ত্বককে গভীরভাবে পরিষ্কার করতে, long-lasting rose fragrance দিতে এবং natural glow ফিরিয়ে আনতে সাহায্য করে। এর gentle formula ত্বককে করে soft, smooth ও refreshed, সাথে দেয় একটি calming floral shower experience।\n\n✨ মূল উপকারিতা:\n\n✅ Deep cleansing করে skin impurities দূর করে\n\n✅ Rose scent দিয়ে long-lasting freshness দেয়\n\n✅ Skin কে soft, smooth ও hydrated রাখে\n\n✅ Dryness ও roughness কমাতে সাহায্য করে\n\n✅ Dull skin-এ natural glow আনে\n\n✅ Shower experience কে refreshing ও relaxing করে', 'price': 250, 'oldPrice': 300, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-glow-your-skin-rose-scented-shower-gel-new.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-857', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, তৈলাক্ত ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, পোরের যত্ন', 'tags': ['BodyWash', 'Floral Fragrance', 'Hydrating BodyWash', 'Moisturizing Shower Gel', 'Rose ScentedBody Wash', 'Rose Shower Gel', 'ShowerGel', 'skino', 'Soft Skin'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 865, 'name': 'Skin’O 100% Pure Castor Oil', 'slug': 'skino-100-pure-castor-oil', 'category': 'haircare', 'categoryBn': 'চুলের যত্ন', 'brand': 'Skin’O', 'short': "Skin'O 100% Pure Castor Oil is a premium organic castor oil designed for healthy hair growth, hair fall control, and deep nourishment. This natural hair care oil helps strengthen hair roots, nourish the scalp, and support thicker-looking eyebrows and eyelashes. Its deeply moisturizing formula also hydrates dry skin, making it an essential organic beauty oil for daily hair and skin care.", 'full': 'Description\n\n❓ আপনার চুল কি পাতলা, দুর্বল ও প্রাণহীন হয়ে যাচ্ছে?\n\n✔ Hair fall বেড়ে গেছে\n\n✔ চুল ধীরে ধীরে পাতলা হয়ে যাচ্ছে\n\n✔ ভ্রু ও চোখের পাপড়ি ঘন দেখায় না\n\n✔ শুষ্ক scalp ও রুক্ষ চুলের সমস্যায় ভুগছেন\n\nহয়তো আপনার চুল ও ত্বকের দরকার Pure Castor Oil-এর natural nourishing care 🌿✨\n\nSkin’O 100% Pure Castor Oil হলো খাঁটি ও প্রাকৃতিক Castor Oil, যা চুল, ভ্রু, চোখের পাপড়ি এবং ত্বকের গভীর পুষ্টি নিশ্চিত করতে সাহায্য করে। এর nutrient-rich formula চুলকে মজবুত, ঘন ও স্বাস্থ্যোজ্জ্বল রাখতে সহায়তা করে এবং শুষ্ক ত্বককে নরম ও ময়েশ্চারাইজড রাখে।\n\n✨ মূল উপকারিতা:\n\n✅ Hair roots nourish করে চুলকে শক্তিশালী করতে সাহায্য করে\n\n✅ Hair fall কমাতে ও healthy hair growth support করে\n\n✅ Eyebrow ও eyelashes ঘন ও সুন্দর দেখাতে সহায়তা করে\n\n✅ Dry scalp-এর শুষ্কতা কমাতে সাহায্য করে\n\n✅ Skin-কে deep moisturization প্রদান করে\n\n✅ Natural glow ও softness বজায় রাখতে সহায়তা করে\n\n✅ 100% Pure Castor Oil – কোনো ক্ষতিকর additives ছাড়া', 'price': 350, 'oldPrice': 400, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-100-pure-castor-oil-100ml.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-865', 'stock': 50, 'skinType': '', 'concern': 'শুষ্ক ত্বক, ডার্ক সার্কেল, মেছতা', 'tags': ['Castor Oil for Eyebrows', 'Castor Oil for Eyelashes', 'Castor Oil for Hair Growth', 'Deep Moisturizing Oil', 'Hair Fall Control Oil', 'Natural Hair Growth Oil', 'Organic Castor Oil', 'Pure Castor Oil', "Skin'O 100% Pure Castor Oil"], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 871, 'name': "skin'O Vitamin E Brigthening Facewash (Milk)", 'slug': 'skino-vitamin-e-brigthening-facewash-milk', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'Skin’O', 'short': "Skin'O Vitamin E Brightening Facewash (Milk) is a nourishing facial cleanser enriched with Vitamin E and Milk Extract to gently remove dirt, excess oil, and impurities. It helps brighten dull skin, maintain moisture, and promote a soft, smooth, and healthy glow. Perfect for daily use and suitable for all skin types.", 'full': "Description\n\n❓ মুখ ধোয়ার পরও কি ত্বক নিস্তেজ, শুষ্ক ও প্রাণহীন দেখায়?\n\n✔ Skin dull ও tired দেখায়\n\n✔ ত্বকের natural glow ধীরে ধীরে কমে যাচ্ছে\n\n✔ Dryness-এর কারণে skin rough অনুভব হয়\n\n✔ Uneven skin tone-এর কারণে মুখ উজ্জ্বল দেখায় না\n\nহয়তো আপনার ত্বকের দরকার gentle cleansing-এর সাথে nourishing brightening care ✨🥛\n\nSkin'O Vitamin E Brightening Facewash (Milk) হলো Vitamin E ও Milk Extract সমৃদ্ধ একটি nourishing facewash, যা ত্বককে আলতোভাবে পরিষ্কার করে এবং হারানো উজ্জ্বলতা ফিরিয়ে আনতে সাহায্য করে। এর creamy formula skin-এর ময়লা, excess oil ও impurities দূর করে ত্বককে করে তোলে পরিষ্কার, নরম ও refreshed।\n\n✨ মূল উপকারিতা:\n\n✅ Skin gently cleanse করতে সাহায্য করে\n\n✅ Dullness কমিয়ে healthy glow আনতে সহায়তা করে\n\n✅ Vitamin E ত্বককে nourish ও moisturize করতে সাহায্য করে\n\n✅ Skin soft, smooth ও supple রাখতে সহায়তা করে\n\n✅ Uneven skin tone-এর appearance উন্নত করতে সাহায্য করে\n\n✅ Daily use-এর জন্য gentle ও skin-friendly formula\n\n✅ Fresh, bright ও healthy-looking skin পেতে সহায়তা করে\n\n🌿 প্রতিদিন নিয়মিত ব্যবহার করুন আরও পরিষ্কার, কোমল ও উজ্জ্বল ত্বকের জন্য।", 'price': 200, 'oldPrice': 250, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-vitamin-e-brigthening-facewash-milk-200.png'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-871', 'stock': 50, 'skinType': 'তৈলাক্ত, মিশ্র', 'concern': 'ব্রণের যত্ন, তৈলাক্ত ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, বয়সের ছাপ প্রতিরোধ, মেছতা', 'tags': ['Brightening Face Wash', 'Daily Face Wash', 'Glowing Skin', 'GlowingskinCare', 'Healthy Glow', 'hydrating cleanser', 'Milk Face wash', 'Milk Facewash', 'Skin care Bangladesh', 'skino', 'Soft Skin', 'Vitamin E Facewash', 'VitaminEFacewash'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 873, 'name': "skin'O Argan Oil with Vitamin E", 'slug': 'skino-argan-oil-with-vitamin-e', 'category': 'haircare', 'categoryBn': 'চুলের যত্ন', 'brand': 'Skin’O', 'short': "Short Description\n\nSkin'O Argan Oil with Vitamin E is a nourishing beauty oil that helps moisturize dry hair and skin while improving softness, shine, and smoothness. Enriched with premium Argan Oil and Vitamin E, it supports healthy-looking hair, reduces frizz, and provides deep hydration for everyday care.", 'full': "skin'O Argan Oil with Vitamin E\n\n❓ আপনার চুল কি শুষ্ক, রুক্ষ ও প্রাণহীন হয়ে যাচ্ছে?\n\n✔ Hair dryness ও frizz বেড়ে যাচ্ছে\n\n✔ চুল সহজেই ভেঙে যাচ্ছে ও split ends দেখা দিচ্ছে\n\n✔ চুলে natural shine ও softness কমে গেছে\n\n✔ Scalp dry ও uncomfortable অনুভব হচ্ছে\n\nহয়তো আপনার চুলের দরকার deep nourishment ও natural moisture-এর কার্যকর সমাধান ✨🌿\n\nSkin'O Argan Oil with Vitamin E হলো চুল ও ত্বকের জন্য একটি পুষ্টিকর beauty oil, যা Argan Oil ও Vitamin E-এর সমন্বয়ে তৈরি। এটি চুলকে গভীরভাবে nourish করতে, dryness কমাতে এবং healthy shine ফিরিয়ে আনতে সাহায্য করে। একই সঙ্গে ত্বককে moisturized ও soft রাখতে সহায়তা করে।\n\n✨ মূল উপকারিতা:\n\n✅ Dry ও damaged hair nourish করতে সাহায্য করে\n\n✅ Hair frizz ও roughness কমাতে সহায়তা করে\n\n✅ চুলে natural shine ও softness ফিরিয়ে আনতে সাহায্য করে\n\n✅ Split ends ও hair breakage কমাতে সহায়তা করে\n\n✅ Scalp moisturized ও healthy রাখতে সাহায্য করে\n\n✅ Skin-কে soft, smooth ও hydrated রাখতে সহায়তা করে\n\n✅ Lightweight ও non-sticky formula\n\n🌿 নিয়মিত ব্যবহারে চুল ও ত্বককে আরও healthy, soft, shiny ও সুন্দর দেখাতে সাহায্য করে।", 'price': 320, 'oldPrice': 380, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-argan-oil-with-vitamin-e.jpeg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-873', 'stock': 50, 'skinType': '', 'concern': 'পোরের যত্ন', 'tags': ['Argan Oil', 'Dry Hair Treatment', 'Frizzy Hair Solution', 'Hair Care Oil', 'Hair Nourishment', 'Healthy Hair', 'Hydrating Oil', 'Natural Hair Care', 'Skin Care Oil', "Skin'O Argan Oil", 'Vitamin E Oil'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 876, 'name': "skin'O Glow Your Skin Strawberry Scented Shower Gel", 'slug': 'skino-glow-your-skin-strawberry-scented-shower-gel', 'category': 'haircare', 'categoryBn': 'চুলের যত্ন', 'brand': 'Skin’O', 'short': 'Skin’O Glow Your Skin Strawberry Scented Shower Gel\n\nSkin’O Glow Your Skin Strawberry Scented Shower Gel is a refreshing body wash that gently cleanses the skin while leaving a long-lasting sweet strawberry fragrance. Its moisturizing formula helps remove dirt and oil without drying the skin, making it soft, smooth, and naturally glowing after every shower. Perfect for daily use, it gives a fresh, energized, and fragrant bathing experience.', 'full': 'Skin’O Glow Your Skin Strawberry Scented Shower Gel – Description ✨🍓\n\n❓ আপনার ত্বক কি রুক্ষ, শুষ্ক ও dull দেখাচ্ছে?\n\n✔ Skin dryness ও roughness বেড়ে যাচ্ছে\n\n✔ Shower-এর পরেও skin tight ও uncomfortable লাগে\n\n✔ Natural glow ও freshness কমে যাচ্ছে\n\n✔ Body odor ও dullness সহজে দূর হচ্ছে না\n\nহয়তো আপনার ত্বকের দরকার একটি refreshing, moisturizing ও glow-boosting shower care solution ✨🌿\n\nSkin’O Glow Your Skin Strawberry Scented Shower Gel হলো একটি refreshing body wash, যা strawberry fragrance-এর সাথে skin-কে পরিষ্কার, soft ও glowing রাখতে সাহায্য করে। এর gentle cleansing formula ত্বকের dirt ও oil দূর করে skin-কে করে fresh, smooth ও energized।\n\n✨ মূল উপকারিতা:\n\n✅ Skin deeply cleanse করে dirt ও excess oil দূর করতে সাহায্য করে\n\n✅ Dryness কমিয়ে skin-কে soft ও hydrated রাখতে সহায়তা করে\n\n✅ Strawberry scent দীর্ঘক্ষণ fresh ও pleasant feeling দেয়\n\n✅ Skin-এর natural glow ও freshness বাড়াতে সাহায্য করে\n\n✅ Rough ও dull skin smooth করতে সহায়তা করে\n\n✅ Daily use-এর জন্য gentle ও safe formula\n\n✅ Refreshing shower experience দেয় সারাদিনের tiredness দূর করতে সাহায্য করে\n\n🌸 নিয়মিত ব্যবহারে skin আরও soft, fresh, glowing ও beautifully scented দেখাতে সাহায্য করে ✨', 'price': 250, 'oldPrice': 300, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-glow-your-skin-strawberry-scented-shower-gel-new.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-876', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন, বয়সের ছাপ প্রতিরোধ, দাগ, খুশকি', 'tags': ['BodyWash', 'GlowSkin', 'HydratingShowerGel', 'MoisturizingBodyWash', 'ShowerGel', 'skino', 'SoftSkin', 'StrawberryShowerGel'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 887, 'name': "Skin'O Refresh Your Skin Mixed Fruit Nourishing Shower Gel", 'slug': 'skino-refresh-your-skin-mixed-fruit-nourishing-shower-gel', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'Skin’O', 'short': "Skin'O Refresh Your Skin Mixed Fruit Nourishing Shower Gel is a refreshing body wash enriched with the goodness of mixed fruit extracts. Its gentle cleansing formula helps remove dirt, excess oil, and impurities while keeping the skin soft, hydrated, and nourished. Enjoy long-lasting freshness, a fruity fragrance, and healthy-looking glowing skin with every shower.", 'full': "Skin'O Refresh Your Skin Mixed Fruit Nourishing Shower Gel – Description ✨🍊🍎🍍\n\n❓ আপনার ত্বক কি ক্লান্ত, রুক্ষ ও প্রাণহীন দেখাচ্ছে?\n\n✔ Skin dull ও lifeless লাগছে\n✔ সারাদিনের ধুলো-ময়লা ও ঘাম সহজে দূর হচ্ছে না\n✔ Shower-এর পরেও skin fresh অনুভূত হয় না\n✔ ত্বকের softness ও natural glow কমে যাচ্ছে\n\nহয়তো আপনার ত্বকের দরকার একটি nourishing, refreshing ও revitalizing shower care solution ✨🌿\n\nSkin'O Refresh Your Skin Mixed Fruit Nourishing Shower Gel হলো একটি nourishing body wash, যা mixed fruit extracts-এর goodness দিয়ে ত্বককে পরিষ্কার, সতেজ ও কোমল রাখতে সাহায্য করে। এর gentle cleansing formula skin-এর dirt, excess oil ও impurities দূর করে এবং ত্বককে করে fresh, smooth ও energized।\n\n✨ মূল উপকারিতা:\n\n✅ Skin deeply cleanse করে dirt ও excess oil দূর করতে সাহায্য করে\n✅ Mixed fruit extracts skin-কে nourish ও refresh রাখতে সহায়তা করে\n✅ Dryness কমিয়ে skin-কে soft ও hydrated রাখতে সাহায্য করে\n✅ Natural freshness ও healthy glow বজায় রাখতে সহায়তা করে\n✅ Daily body odor দূর করে দীর্ঘক্ষণ fresh feeling দেয়\n✅ Skin-কে smooth ও revitalized রাখতে সাহায্য করে\n✅ Daily use-এর জন্য gentle ও skin-friendly formula\n✅ Refreshing shower experience দিয়ে সারাদিন energetic অনুভূতি দেয়\n\n🌸 নিয়মিত ব্যবহারে skin আরও soft, nourished, fresh ও naturally glowing দেখাতে সাহায্য করে। প্রতিটি shower-এ উপভোগ করুন mixed fruits-এর refreshing goodness ও long-lasting freshness ✨🍊🍎🍍।", 'price': 220, 'oldPrice': 260, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/skino-refresh-your-skin-mixed-fruit-nourishing-shower-gel.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-887', 'stock': 50, 'skinType': '', 'concern': '', 'tags': ['#GentleCleanser', '#GlowingSkin', '#HealthySkin', '#HydratedSkin', '#skincareroutine', 'BodyCareRoutine', 'BodyWash', 'DailyBodyCare', 'FreshSkin', 'FruitExtractBodyWash', 'LongLastingFreshness', 'MixedFruitShowerGel', 'NourishingShowerGel', 'RefreshingBodyWash', 'skino', 'SkinOShowerGel', 'SoftSkin'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 890, 'name': 'Skino Refresh Your Skin Tea Tree Soothing Shower Gel 220ml', 'slug': 'skino-refresh-your-skin-tea-tree-soothing-shower-gel-220ml', 'category': 'haircare', 'categoryBn': 'চুলের যত্ন', 'brand': 'Skin’O', 'short': 'Skin’O Tea Tree Soothing Shower Gel gently cleanses the skin, removing impurities while providing a refreshing and soothing feel. Enriched with Tea Tree, it helps calm the skin, maintain hydration, and leave it soft, smooth, and revitalized. Suitable for all skin types, it gives a fresh and clean shower experience every day. 🌿✨', 'full': 'Skin’O Tea Tree Soothing Shower Gel – বর্ণনা ✨🌿\n\nSkin’O Tea Tree Soothing Shower Gel আপনার ত্বককে দেয় একদম সতেজ, পরিষ্কার ও শান্তিদায়ক অনুভূতি। এতে থাকা প্রাকৃতিক Tea Tree এর শক্তিশালী ক্লিনজিং ক্ষমতা ত্বকের ময়লা ও অশুদ্ধতা দূর করে, একই সাথে ত্বককে রাখে হাইড্রেটেড ও কোমল।\n\n🧴 Skin Type:\n\nসব ধরনের ত্বকের জন্য উপযোগী (All Skin Types)\n\n🇧🇩 Made In:\n\nবাংলাদেশ\n\n🌟 উপকারিতা (Benefits):\n\nত্বককে শান্ত ও আরামদায়ক করে\n\nত্বকের স্বচ্ছতা বজায় রাখে\n\nকোমলভাবে পরিষ্কার করে\n\nত্বককে আর্দ্র ও নরম রাখে\n\nশরীরকে সতেজ অনুভূতি দেয়\n\nসব ধরনের ত্বকের জন্য উপযোগী\n\n🧪 উপাদান (Ingredients):\n\nAqua, Sodium Laureth Sulfate, Cocamide DEA, Cocamidopropyl Betaine, Sodium Cocoyl Glycinate, Sorbitol, Sodium PCA, Disodium EDTA, Sodium Chloride, Citric Acid, Melaleuca Alternifolia (Tea Tree) Leaf Oil, Phenoxyethanol, Fragrance Oil, Color.\n\n🧼 ব্যবহারবিধি (User Guideline):\n\nভেজা লুফায় অল্প পরিমাণ শাওয়ার জেল নিন। ফেনা তৈরি করে শরীরে আলতোভাবে ম্যাসাজ করুন, তারপর পানি দিয়ে ভালোভাবে ধুয়ে ফেলুন।\n\n⚠️ সতর্কতা (Caution):\n\nশুধুমাত্র বাহ্যিক ব্যবহারের জন্য\n\nচোখে লাগাবেন না\n\nক্ষতযুক্ত ত্বকে ব্যবহার করবেন না\n\n🧊 সংরক্ষণ (Storage):\n\nঠান্ডা ও শুকনো স্থানে সংরক্ষণ করুন\n\n👍 Do’s (করণীয়):\n\nপ্রতিদিন ব্যবহার করুন সতেজ ও আরামদায়ক শাওয়ারের জন্য\n\nভালোভাবে ধুয়ে নিন যাতে কোনো অবশিষ্ট না থাকে\n\nব্যবহারের পর ঢাকনা ভালোভাবে বন্ধ করুন\n\nসংবেদনশীল ত্বকের ক্ষেত্রে প্রথমে প্যাচ টেস্ট করুন\n\n👎 Don’ts (যা করবেন না):\n\nসরাসরি মুখে ব্যবহার করবেন না\n\nক্ষত বা জ্বালাপোড়া ত্বকে ব্যবহার করবেন না\n\nশক্ত এক্সফোলিয়েটিং প্রোডাক্টের সাথে একসাথে ব্যবহার করবেন না\n\nসরাসরি রোদ বা অতিরিক্ত তাপ থেকে দূরে রাখুন', 'price': 250, 'oldPrice': 300, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/c88a3b2da00a854c06f2e8484af1c000.jpg_720x720q80.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-890', 'stock': 50, 'skinType': '', 'concern': '', 'tags': ['#AllSkinTypes', '#BangladeshProduct', '#BathCare #SkinCareProducts', '#CleanBeauty', '#HealthySkin', '#HydratingBodyWash', '#RefreshingShower', '#SkincareBangladesh', '#SoothingGel', 'BodyCareRoutine', 'BodyWash', 'GlowSkin', 'NaturalSkincare', 'ShowerGel', 'skino', 'TeaTreeOil', 'TeaTreeShowerGel'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 898, 'name': "Skin'O Ultimate Glow Vitamin E Nourishing Body Lotion", 'slug': 'skino-ultimate-glow-vitamin-e-nourishing-body-lotion', 'category': 'bodycare', 'categoryBn': 'বডি কেয়ার', 'brand': 'Skin’O', 'short': "Skin'O Ultimate Glow Vitamin E Nourishing Body Lotion is a deeply moisturizing body lotion enriched with Vitamin E to nourish, soften, and protect the skin. Its lightweight, non-sticky formula helps reduce dryness, improve smoothness, and restore the skin’s natural glow, leaving it soft, healthy, and radiant all day. Perfect for daily use on all skin types.", 'full': 'Skin’O Ultimate Glow Vitamin E Nourishing Body Lotion – Description ✨💛\n\n❓ আপনার ত্বক কি শুষ্ক, রুক্ষ ও প্রাণহীন দেখাচ্ছে?\n\n✔ Skin dryness ও roughness দিন দিন বেড়ে যাচ্ছে\n\n✔ ত্বক টানটান ও uncomfortable লাগে\n\n✔ Natural glow ও softness হারিয়ে যাচ্ছে\n\n✔ Skin dull ও dehydrated দেখাচ্ছে\n\nহয়তো আপনার ত্বকের দরকার একটি deep nourishing ও glow-enhancing body lotion ✨🌿\n\nSkin’O Ultimate Glow Vitamin E Nourishing Body Lotion হলো Vitamin E-enriched moisturizing lotion, যা ত্বককে গভীরভাবে nourish ও hydrate করতে সাহায্য করে। এর lightweight ও non-greasy formula দ্রুত ত্বকে শোষিত হয়ে skin-কে করে soft, smooth ও naturally radiant।\n\n✨ মূল উপকারিতা:\n\n✅ Skin-কে deep hydration দিয়ে dryness কমাতে সাহায্য করে\n\n✅ Vitamin E ত্বককে nourish ও protect করতে সহায়তা করে\n\n✅ Rough skin soft ও smooth করতে সাহায্য করে\n\n✅ Skin-এর natural glow ও brightness বাড়াতে সহায়তা করে\n\n✅ Lightweight formula হওয়ায় sticky feeling দেয় না\n\n✅ Long-lasting moisture প্রদান করে skin-কে healthy রাখতে সাহায্য করে\n\n✅ Daily use-এর জন্য gentle ও suitable\n\n🌸 নিয়মিত ব্যবহারে skin আরও soft, moisturized, healthy-looking ও naturally glowing দেখাতে সাহায্য করে ✨', 'price': 310, 'oldPrice': 350, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/WhatsApp-Image-2026-06-19-at-10.43.02-AM-16.jpeg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-898', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত, মিশ্র', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, তৈলাক্ত ত্বক, মিশ্র ত্বক, ত্বকের উজ্জ্বলতা, ডার্ক সার্কেল, মেছতা', 'tags': ['#BangladeshSkincare', '#BodyLotion', '#DailySkincare #', '#GlowingSkin', '#HealthySkin', '#HydratingLotion', '#MoisturizingBodyLotion', '#NourishingLotion', '#UltimateGlow', '#VitaminEBodyLotion', 'Skincare', 'skino', 'SoftSkin'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 900, 'name': 'Skino Glow Your Skin Rose Scented Shower Gel 220ml', 'slug': 'skino-glow-your-skin-rose-scented-shower-gel-220ml', 'category': 'haircare', 'categoryBn': 'চুলের যত্ন', 'brand': 'Skin’O', 'short': 'Skin’O Glow Your Skin Rose Scented Shower Gel 220ml\n\nSkin’O Glow Your Skin Rose Scented Shower Gel is a refreshing body wash infused with the soothing fragrance of fresh roses. It gently cleanses the skin while removing dirt, excess oil, and impurities without stripping away natural moisture. Its moisturizing formula leaves your skin feeling soft, smooth, refreshed, and beautifully scented after every shower. Suitable for daily use on all skin types.', 'full': 'Description\n\nSkin’O Glow Your Skin Rose Scented Shower Gel – Description\n\n❓ আপনার ত্বক কি সারাদিন ধুলো, ঘাম ও অতিরিক্ত তেলের কারণে নিস্তেজ ও অস্বস্তিকর লাগছে?\n\n✔ Skin dull ও tired দেখাচ্ছে\n\n✔ Dirt, oil ও impurities সহজে দূর হচ্ছে না\n\n✔ Shower-এর পরও skin dry ও rough লাগছে\n\n✔ Long-lasting fresh fragrance পাচ্ছেন না\n\nহয়তো আপনার ত্বকের দরকার একটি gentle cleansing ও moisturizing shower gel!\n\nSkin’O Glow Your Skin Rose Scented Shower Gel হলো rose fragrance-enriched refreshing shower gel, যা ত্বককে আলতোভাবে পরিষ্কার করে এবং skin-এর natural moisture বজায় রাখতে সাহায্য করে। এর rich lather ও lightweight formula ত্বককে করে soft, smooth, refreshed এবং দীর্ঘক্ষণ মনোমুগ্ধকর rose fragrance-এ সতেজ রাখে।\n\n\xa0মূল উপকারিতা:\n\n✅ Skin থেকে dirt, oil ও impurities gently remove করতে সাহায্য করে\n\n✅ Natural moisture বজায় রেখে dryness কমাতে সহায়তা করে\n\n✅ Skin-কে soft, smooth ও refreshed অনুভব করায়\n\n✅ Long-lasting rose fragrance সারাদিন fresh feeling দেয়\n\n✅ Rich foaming formula দিয়ে deep cleansing করতে সাহায্য করে\n\n✅ Lightweight ও non-drying formula, তাই daily use-এর জন্য suitable\n\n✅ সব ধরনের ত্বকের (All Skin Types) জন্য উপযোগী\n\nব্যবহারের নিয়ম:\n\nভেজা ত্বকে পরিমাণমতো Shower Gel নিয়ে ভালোভাবে ফেনা তৈরি করুন। সারা শরীরে আলতোভাবে ম্যাসাজ করে পরিষ্কার পানি দিয়ে ধুয়ে ফেলুন। প্রতিদিন ব্যবহার করলে ত্বক থাকবে পরিষ্কার, কোমল ও সতেজ।', 'price': 250, 'oldPrice': 280, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/f0460748-397c-4516-ad2e-9aae04974f0c.png'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-900', 'stock': 50, 'skinType': '', 'concern': 'ব্রণের যত্ন, পোরের যত্ন, চুল পড়া', 'tags': ['Daily Body Wash', 'Floral Shower Gel', 'Gentle Shower Gel', 'Refreshing Shower Gel', 'Rose Body Wash', 'Rose Scented Shower Gel', 'Skin’O Glow Your Skin Rose Scented Shower Gel', 'Skin’O Rose Shower Gel', 'Soft Skin Body Wash'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 904, 'name': "skin'O Onion Hair Oil With Onion Blackseed Hair Regrowth Oil", 'slug': 'skino-onion-hair-oil-with-onion-blackseed-hair-regrowth-oil', 'category': 'haircare', 'categoryBn': 'চুলের যত্ন', 'brand': 'Skin’O', 'short': 'Skin’O Onion Hair Oil with Onion & Black Seed Hair Regrowth Oil\n\nSkin’O Onion Hair Oil with Onion & Black Seed Hair Regrowth Oil is a nourishing hair oil enriched with Onion Extract and Black Seed Oil to help reduce hair fall, strengthen hair roots, and promote healthy hair growth. Its lightweight, non-greasy formula deeply nourishes the scalp, improves hair texture, and leaves your hair stronger, smoother, and naturally shiny. Suitable for all hair types and ideal for regular use.', 'full': 'Skin’O Onion Hair Oil with Onion & Black Seed Hair Regrowth Oil – Description 🧅🖤✨\n\n❓ চুল কি অতিরিক্ত ঝরে যাচ্ছে? চুল কি পাতলা, দুর্বল ও প্রাণহীন হয়ে পড়েছে?\n\n✔ Excessive hair fall-এর কারণে চুলের ঘনত্ব কমে যাচ্ছে\n\n✔ Hair roots দুর্বল হয়ে সহজেই চুল ভেঙে যাচ্ছে\n\n✔ Hair growth ধীর হয়ে গেছে\n\n✔ Scalp dry ও unhealthy লাগছে\n\n✔ Hair dull, rough ও lifeless দেখাচ্ছে\n\nহয়তো আপনার চুলের দরকার একটি deep nourishing ও hair regrowth supporting oil 🌿✨\n\nSkin’O Onion Hair Oil with Onion & Black Seed Hair Regrowth Oil হলো Onion Extract ও Black Seed Oil-enriched hair oil, যা scalp-কে nourish করতে, hair roots শক্তিশালী করতে এবং healthy hair growth-এ সহায়তা করে। এর lightweight ও non-greasy formula দ্রুত scalp-এ শোষিত হয়ে চুলকে করে stronger, smoother ও naturally shiny।\n\n✨ মূল উপকারিতা:\n\n✅ Hair fall কমাতে সাহায্য করে\n\n✅ Hair roots শক্তিশালী ও nourish করতে সহায়তা করে\n\n✅ Healthy hair growth promote করতে সাহায্য করে\n\n✅ Dry scalp moisturize ও healthy রাখতে সহায়তা করে\n\n✅ Hair-কে soft, smooth ও manageable করে\n\n✅ Natural shine ও healthy-looking hair পেতে সাহায্য করে\n\n✅ Lightweight formula হওয়ায় greasy feeling দেয় না\n\n✅ Regular use-এর জন্য suitable\n\n🌿 নিয়মিত ব্যবহারে চুল আরও strong, healthy, soft, thick-looking ও naturally shiny দেখাতে সাহায্য করে। ✨', 'price': 260, 'oldPrice': 300, 'images': ['https://perbelo.com/wp-content/uploads/2026/06/11111111111111111111111111.jpeg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-904', 'stock': 50, 'skinType': '', 'concern': '', 'tags': ['Bangladesh Hair Care.', 'Hair Growth Solution', 'Hair Loss Care', 'hair oil', 'Hair Root Strengthening', 'Hair Wellness', 'oil', 'Premium Hair Oil', 'skin care', "Skin'O Hair Oil", 'skino', 'skino care', 'skino hair'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 1108, 'name': 'SKIN1004 Madagascar Centella Toning Toner – 30ml', 'slug': 'skin1004-madagascar-centella-toning-toner-30ml', 'category': 'skincare', 'categoryBn': 'ত্বকের যত্ন', 'brand': 'COSRX', 'short': 'SKIN1004 Madagascar Centella Toning Toner একটি মাইল্ড এক্সফোলিয়েটিং ও হাইড্রেটিং টোনার, যা ত্বকের মৃত কোষ দূর করতে, ত্বকের অসমান টেক্সচার উন্নত করতে এবং ত্বকের আর্দ্রতা বজায় রাখতে সাহায্য করে। এতে রয়েছে মাদাগাস্কার থেকে সংগৃহীত Centella Asiatica Extract, যা ত্বককে প্রশান্ত রাখতে এবং জ্বালাপোড়া কমাতে সহায়তা করে। এর হালকা ও নন-স্টিকি ফর্মুলা ত্বককে রাখে সতেজ, কোমল ও মসৃণ।\n\nনিয়মিত ব্যবহারে ত্বক দেখায় আরও সতেজ, পরিষ্কার ও উজ্জ্বল।', 'full': 'SKIN1004 Madagascar Centella Toning Toner is a gentle exfoliating and hydrating toner formulated with Centella Asiatica Extract from Madagascar. It helps remove dead skin cells, improve skin texture, soothe irritation, and maintain skin hydration. Its lightweight formula leaves skin feeling fresh, smooth, and comfortable without a heavy or sticky feeling.', 'price': 750, 'oldPrice': 900, 'images': ['https://perbelo.com/wp-content/uploads/2026/11/WhatsApp-Image-2026-11-29-at-11.35.56-PM.jpeg', 'https://perbelo.com/wp-content/uploads/2026/11/skin1004-madagascar-centella-light-cleansing-oil.webp', 'https://perbelo.com/wp-content/uploads/2026/11/skin1004-madagascar-centella-light-cleansing-oil-k5pf.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-1108', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত, মিশ্র, সংবেদনশীল', 'concern': 'শুষ্ক ত্বক, তৈলাক্ত ত্বক, সংবেদনশীল ত্বক', 'tags': ['30ml', 'Centella Toner', 'Dead Skin Removal', 'Exfoliating Toner', 'Hydrating Toner', 'k beauty', 'korean skincare', 'Madagascar Centella', 'Niacinamide', 'PHA Toner', 'Sensitive Skin', 'Skin Texture', 'SKIN1004', 'Soothing Toner'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 1112, 'name': 'SKIN1004 Madagascar Centella Hyalu-Cica Water-Fit Sun Serum SPF50+ PA++++ – 50ml', 'slug': 'skin1004-madagascar-centella-hyalu-cica-water-fit-sun-serum-spf50-pa-50ml', 'category': 'sunscreen', 'categoryBn': 'সানস্ক্রিন', 'brand': 'Skin’O', 'short': 'SKIN1004 Madagascar Centella Hyalu-Cica Water-Fit Sun Serum একটি হালকা ও ময়েশ্চারাইজিং সানস্ক্রিন, যা ত্বককে সূর্যের ক্ষতিকর UVA ও UVB রশ্মি থেকে সুরক্ষা দিতে সাহায্য করে। এতে রয়েছে Madagascar Centella Asiatica Extract এবং Hyalu-Cica Complex, যা ত্বককে প্রশান্ত রাখতে ও আর্দ্রতা বজায় রাখতে সহায়তা করে।\n\nএর সিরামের মতো হালকা টেক্সচার সহজেই ত্বকে মিশে যায়। ত্বকে ভারী বা অতিরিক্ত চিটচিটে অনুভূতি তৈরি না করে একটি সতেজ ও হাইড্রেটেড ফিনিশ দিতে সাহায্য করে।', 'full': 'SKIN1004 Madagascar Centella Hyalu-Cica Water-Fit Sun Serum SPF50+ PA++++ (50ml) is a lightweight Korean sunscreen that protects skin from harmful UVA and UVB rays while providing hydration. Enriched with Centella Asiatica, Hyaluronic Acid and Niacinamide, it helps soothe, moisturize and maintain healthy-looking skin. Its serum-like texture absorbs quickly without leaving a heavy or sticky feeling.', 'price': 1450, 'oldPrice': 1610, 'images': ['https://perbelo.com/wp-content/uploads/2026/11/WhatsApp-Image-2026-11-29-at-11.35.57-PM.jpeg', 'https://perbelo.com/wp-content/uploads/2026/11/SKIN1004-Centella-Hyalu-Cica-Water-Fit-Sun-Serum3.webp', 'https://perbelo.com/wp-content/uploads/2026/11/SKIN1004-Centella-Hyalu-Cica-Water-Fit-Sun-Serum2.webp', 'https://perbelo.com/wp-content/uploads/2026/11/SKIN1004-Centella-Hyalu-Cica-Water-Fit-Sun-Serum1.webp', 'https://perbelo.com/wp-content/uploads/2026/11/SKIN1004-Centella-Hyalu-Cica-Water-Fit-Sun-Serum.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-1112', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত, মিশ্র, সংবেদনশীল, স্বাভাবিক', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, তৈলাক্ত ত্বক, সংবেদনশীল ত্বক', 'tags': ['50ml', 'Centella Sunscreen', 'Daily Sun Protection', 'Face Sunscreen', 'Hyalu-Cica', 'Hydrating Sunscreen', 'korean skincare', 'Korean Sunscreen', 'Lightweight Sunscreen', 'Madagascar Centella', 'PA++++', 'SKIN1004', 'SPF50+', 'Water-Fit Sun Serum'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 1119, 'name': 'Simple Kind to Skin Refreshing Facial Wash – 150ml', 'slug': 'simple-kind-to-skin-refreshing-facial-wash-150ml', 'category': 'facewash', 'categoryBn': 'ফেসওয়াশ', 'brand': 'Simple', 'short': 'Simple Kind to Skin Refreshing Facial Wash একটি মাইল্ড ও জেন্টল ক্লিনজার, যা ত্বকের ময়লা, অতিরিক্ত তেল এবং অন্যান্য দূষিত উপাদান পরিষ্কার করতে সাহায্য করে। এতে রয়েছে Pro-Vitamin B5, Vitamin E এবং Pro Amino Acids, যা ত্বকের স্বাভাবিক আর্দ্রতা বজায় রাখতে এবং ত্বককে কোমল ও সতেজ রাখতে সহায়তা করে।\n\nএর ১০০% Soap-Free ফর্মুলা ত্বক পরিষ্কার করার পাশাপাশি অতিরিক্ত শুষ্কতা কমাতে সাহায্য করে। এটি সব ধরনের ত্বকের জন্য উপযোগী, এমনকি সংবেদনশীল ত্বকের জন্যও।', 'full': "Simple Kind to Skin Refreshing Facial Wash (150ml) is a gentle, 100% soap-free facial cleanser enriched with Pro-Vitamin B5, Vitamin E, Pro Amino Acids and Glycerin. It effectively removes dirt, excess oil and impurities while helping maintain the skin's natural moisture. Suitable for all skin types, including sensitive skin.", 'price': 699, 'oldPrice': 950, 'images': ['https://perbelo.com/wp-content/uploads/2026/11/WhatsApp-Image-2026-11-29-at-11.35.40-PM.jpeg', 'https://perbelo.com/wp-content/uploads/2026/11/simple-kind-to-skin-refreshing-facial-wash-gel-150-ml-poland-1.webp', 'https://perbelo.com/wp-content/uploads/2026/11/simple-kind-to-skin-refreshing-facial-wash-gel-150-ml-poland-2.webp'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-1119', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত, মিশ্র, স্বাভাবিক', 'concern': 'ব্রণের যত্ন, শুষ্ক ত্বক, তৈলাক্ত ত্বক', 'tags': ['150ml', 'Daily Skincare', 'Face Wash', 'Facial Cleanser', 'Gentle Cleanser', 'Glycerin', 'Pro Amino Acids', 'Refreshing Facial Wash', 'Sensitive Skin', 'Simple', 'Simple Face Wash', 'Soap-Free Cleanser', 'Vitamin B5', 'Vitamin E'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [{'type': 'সাইজ', 'options': ['100 ml', '130ML', '50 ml']}], 'ingredients': '', 'howTo': ''}, {'id': 1134, 'name': 'DABO Black Snail Repair Cream 100g – Hydrating, Brightening & Anti-Aging Moisturizer', 'slug': 'dabo-black-snail-repair-cream-100g-hydrating-brightening-anti-aging-moisturizer', 'category': 'moisturizer', 'categoryBn': 'ময়েশ্চারাইজার', 'brand': 'DABO', 'short': 'DABO Black Snail Repair Cream 100g is a Korean snail mucin moisturizer enriched with Niacinamide and Hyaluronic Acid. It helps deeply hydrate, nourish and improve the appearance of dull, dry and uneven skin while supporting smoother, firmer-looking skin. Suitable for all skin types.', 'full': 'Enriched with 1,000mg Black Snail Secretion Filtrate, Niacinamide, Adenosine and Hyaluronic Acid, DABO Black Snail Repair Cream helps deeply hydrate, nourish and improve the appearance of dull, dry and uneven skin. Its rich moisturizing formula supports skin elasticity and leaves skin feeling soft, smooth and refreshed.\n\nKey Benefits:\n\nDeep hydration and nourishment.\n\nHelps improve uneven skin tone.\n\nSupports skin elasticity and firmness.\n\nHelps reduce the appearance of fine lines.\n\nImproves the look of rough and dull skin.', 'price': 950, 'oldPrice': 1250, 'images': ['https://perbelo.com/wp-content/uploads/2026/12/Dabo-All-In-One-Black-Snail-Repair-Cream-100g-6.jpg', 'https://perbelo.com/wp-content/uploads/2026/12/Dabo-All-In-One-Black-Snail-Repair-Cream-100g-6-1.jpg', 'https://perbelo.com/wp-content/uploads/2026/12/Dabo-All-In-One-Black-Snail-Repair-Cream-600x600-1.jpg', 'https://perbelo.com/wp-content/uploads/2026/12/Dabo-All-In-One-Black-Snail-Repair-Cream-3-600x600-1.jpg', 'https://perbelo.com/wp-content/uploads/2026/12/Dabo-All-In-One-Black-Snail-Repair-Cream-100g-1-600x600-1.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-1134', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত, মিশ্র, সংবেদনশীল', 'concern': 'সংবেদনশীল ত্বক', 'tags': ['Black Snail Cream', 'dabo cream', 'Dry Skin Moisturize', 'Hydrating Face Cream', 'Skin Barrier Care', 'Snail Mucin Cream'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}, {'id': 1242, 'name': 'Dabo Rice Pdrn Nmn Skin Barrier Cream 50 ml', 'slug': 'dabo-rice-pdrn-nmn-skin-barrier-cream-50-ml', 'category': 'moisturizer', 'categoryBn': 'ময়েশ্চারাইজার', 'brand': 'DABO', 'short': 'DABO Rice PDRN NMN Skin Barrier Cream 50ml is a nourishing Korean skincare moisturizer formulated with Rice Extract, PDRN and NMN to help hydrate, strengthen and support the skin barrier. It helps improve the appearance of dull, dry and tired-looking skin while promoting a smoother, healthier and more radiant-looking complexion. Suitable for all skin types.', 'full': "Enriched with Rice Extract, PDRN and NMN, DABO Rice PDRN NMN Skin Barrier Cream helps provide lasting hydration and nourishment while supporting the skin's natural moisture barrier. Its moisturizing formula helps improve the appearance of dryness, dullness and rough skin texture, leaving skin feeling soft, smooth and refreshed.\n\nKey Benefits:\n\n- Provides deep hydration and nourishment.\n\n- Helps support and strengthen the skin barrier.\n\n- Improves the appearance of dull and tired-looking skin.\n\n- Helps maintain skin moisture and softness.\n\n- Supports smoother and healthier-looking skin.\n\n- Helps improve the appearance of uneven skin texture.", 'price': 950, 'oldPrice': 1250, 'images': ['https://perbelo.com/wp-content/uploads/2026/12/Dabo-Rice-Pdrn-Nmn-Skin-Barrier-Cream-50-ml-5-1.jpg', 'https://perbelo.com/wp-content/uploads/2026/12/Dabo-Rice-Pdrn-Nmn-Skin-Barrier-Cream-50-ml-3-1-600x600-1.jpg', 'https://perbelo.com/wp-content/uploads/2026/12/Dabo-Rice-Pdrn-Nmn-Skin-Barrier-Cream-50-ml-2-1-600x600-1.jpg', 'https://perbelo.com/wp-content/uploads/2026/12/Dabo-Rice-Pdrn-Nmn-Skin-Barrier-Cream-50-ml-1-1-600x600-1.jpg'], 'rating': None, 'reviewCount': 0, 'sku': 'PB-1242', 'stock': 50, 'skinType': 'শুষ্ক, তৈলাক্ত, মিশ্র, সংবেদনশীল, স্বাভাবিক', 'concern': 'সংবেদনশীল ত্বক', 'tags': ['DABO Skincare', 'Moisturizer', 'Rice PDRN Cream'], 'featured': False, 'bestSeller': False, 'new': False, 'sale': True, 'variants': [], 'ingredients': '', 'howTo': ''}]
products = PRODUCTS_REAL
BRANDS = sorted({p["brand"] for p in products if p["brand"]})
CONCERNS = sorted({c.strip() for p in products for c in p["concern"].split(",") if c.strip()})
SKIN_OPTS = [("শুষ্ক", "শুষ্ক ত্বক"), ("তৈলাক্ত", "তৈলাক্ত ত্বক"), ("মিশ্র", "মিশ্র ত্বক"), ("সংবেদনশীল", "সংবেদনশীল ত্বক"), ("স্বাভাবিক", "স্বাভাবিক ত্বক")]
BRAND_RADIOS = "".join(f'<label><input type="radio" name="brandf" data-filter="brand" value="{b}"> {b}</label>' for b in BRANDS)
CONCERN_OPTIONS = "".join(f'<option value="{c}">{c}</option>' for c in CONCERNS)
SKIN_OPTIONS = "".join(f'<option value="{v}">{d}</option>' for v, d in SKIN_OPTS)
prod_js = "/* সিগনোরা পণ্য ক্যাটালগ — লোকাল ফলব্যাক ডেটা। সার্ভার (Strapi, 127.0.0.1:1337) চালু থাকলে API-এর আসল দাম/স্টক ব্যবহৃত হয়; সার্ভার না পেলে এই ডেটায় শুধু ব্রাউজ করা যায়, অর্ডার করা যায় না। */\nwindow.SG_CATEGORIES=" + json.dumps(CATS, ensure_ascii=False) + ";\nwindow.SG_PRODUCTS=" + json.dumps(products, ensure_ascii=False, indent=1) + ";\n"
w('assets/js/products.js', prod_js)
print("products", len(products))

API_JS = r'''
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
'''
w('assets/js/api.js', API_JS)

# ---------- common.js ----------
COMMON = r"""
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
"""
w('assets/js/common.js', COMMON)
print("common done")

# ---------- page JS ----------
w('assets/js/app.js', r"""
/* Homepage rendering */
window.renderHomeGrids=function(){
  var P = window.SG_PRODUCTS||[];
  function grid(el, list){ var n=document.getElementById(el); if(n) n.innerHTML=list.map(function(p){ return '<div class="col-6 col-md-4 col-lg-3">'+productCard(p)+'</div>'; }).join(''); }
  function topDisc(list,n){ return list.slice().sort(function(a,b){ return ((b.oldPrice-b.price)/Math.max(1,b.oldPrice||b.price))-((a.oldPrice-a.price)/Math.max(1,a.oldPrice||a.price)); }).slice(0,n); }
  var best=P.filter(function(p){return p.bestSeller;}); if(!best.length) best=topDisc(P,8); grid('bestGrid', best.slice(0,8));
  var nw=P.filter(function(p){return p.new;}); if(!nw.length) nw=P.slice().sort(function(a,b){return b.id-a.id;}).slice(0,4); grid('newGrid', nw.slice(0,4));
  grid('saleGrid', topDisc(P.filter(function(p){return p.sale;}),8));
  grid('freqGrid', P.slice(0,4));
  var cg=document.getElementById('catGrid');
  if(cg){ var imgs={skincare:0,facewash:1,serum:5,moisturizer:3,sunscreen:4,makeup:8,lipstick:7,foundation:9,bodycare:13,haircare:14,perfume:18};
    cg.innerHTML=Object.keys(SG_CATEGORIES).map(function(k){ var ps=P.filter(function(p){return p.category===k;}); return '<div class="col-6 col-md-4 col-lg-3"><a class="cat-card d-block" href="category.html?cat='+k+'"><img loading="lazy" src="'+(ps[0]?ps[0].images[0]:FALLBACK_IMG)+'" alt="'+SG_CATEGORIES[k]+'"><h3>'+SG_CATEGORIES[k]+'</h3><p>'+bn(ps.length)+'টি পণ্য</p></a></div>'; }).join(''); }
  var rg=document.getElementById('recentGrid');
  if(rg && SG.recent.length){ rg.innerHTML=SG.recent.map(function(id){ var p=getProduct(id); return p?'<div class="col-6 col-md-3">'+productCard(p)+'</div>':''; }).join(''); document.getElementById('recentSec').style.display='block'; }
  if(window.Swiper && document.querySelector('.heroSwiper') && !window._swiperInit){ window._swiperInit=true; new Swiper('.heroSwiper',{loop:true,autoplay:{delay:5000},pagination:{el:'.swiper-pagination',clickable:true}}); }
};
document.addEventListener('DOMContentLoaded', function(){ renderHomeGrids(); });
""")
w('assets/js/shop.js', r"""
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
""")
w('assets/js/product.js', r"""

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


""")
w('assets/js/cart.js', r"""

/* Cart page — discounts come ONLY from the server (coupon validated via API);
   delivery charges come from the site settings loaded from the API. */
function totals(){ var sub=cartSubtotal(); var disc=(SG.coupon && typeof SG.coupon==='object') ? (SG.coupon.discount||0) : 0; return {sub:sub, disc:disc}; }
window.renderCartPage=function(){
  var box=document.getElementById('cartItems'); if(!box) return;
  var cart=SG.cart;
  if(!cart.length){ box.innerHTML='<div class="empty"><div class="ic"><i class="fa-solid fa-bag-shopping"></i></div><h3>আপনার কার্ট খালি</h3><p>পছন্দের পণ্য যোগ করে কেনাকাটা শুরু করুন।</p><a class="btn btn-primary" href="shop.html">কেনাকাটা করুন</a></div>'; }
  else { box.innerHTML=cart.map(function(c){ var p=getProduct(c.id); if(!p) return ''; return '<div class="row align-items-center border-bottom py-3"><div class="col-3 col-md-2"><img src="'+p.images[0]+'" class="rounded w-100" style="height:80px;object-fit:cover" alt="'+p.name+'"></div><div class="col-9 col-md-4"><a href="product.html?id='+p.id+'"><strong>'+p.name+'</strong></a>'+(c.variant?'<div style="font-size:.88rem;color:var(--muted)">'+c.variant+'</div>':'')+'<div>'+fmt(unitPrice(p,c))+'</div></div><div class="col-6 col-md-3 mt-2 mt-md-0"><span class="qty"><button onclick="chCartQty('+p.id+',\''+(c.variant||'').replace(/\'/g,'')+'\',-1)" aria-label="কমিয়ে দিন"><i class="fa-solid fa-minus"></i></button><input value="'+bn(c.qty)+'" readonly><button onclick="chCartQty('+p.id+',\''+(c.variant||'').replace(/\'/g,'')+'\',1)" aria-label="বাড়িয়ে দিন"><i class="fa-solid fa-plus"></i></button></span></div><div class="col-4 col-md-2 mt-2 mt-md-0"><strong>'+fmt(unitPrice(p,c)*c.qty)+'</strong></div><div class="col-2 col-md-1 text-end"><button class="btn btn-sm btn-outline" onclick="removeFromCart('+p.id+',\''+(c.variant||'').replace(/\'/g,'')+'\')" aria-label="সরান"><i class="fa-solid fa-xmark"></i></button></div></div>'; }).join(''); }
  var t=totals(); var ship=0;
  var area=document.querySelector('input[name="shipArea"]:checked'); if(area && cart.length){ ship = area.value==='inside'? SIGNORA_CONFIG.delivery.insideDhaka : SIGNORA_CONFIG.delivery.outsideDhaka; if(t.sub-t.disc >= SIGNORA_CONFIG.delivery.freeAbove) ship=0; }
  document.getElementById('ctSub').textContent=fmt(t.sub);
  document.getElementById('ctDisc').textContent='− '+fmt(t.disc);
  document.getElementById('ctShip').textContent=cart.length? fmt(ship) : fmt(0);
  document.getElementById('ctTotal').textContent=fmt(t.sub - t.disc + (cart.length?ship:0));
  var cp=document.getElementById('couponMsg'); if(cp && SG.coupon && SG.coupon.code) cp.textContent='কুপন প্রযোজ্য: '+SG.coupon.code+' (− '+fmt(SG.coupon.discount||0)+')';
};
window.chCartQty=function(id,variant,d){ var cart=SG.cart; var it=cart.find(function(c){ return c.id===Number(id)&&(c.variant||'')===(variant||''); }); if(!it) return; it.qty+=d; if(it.qty<1) it.qty=1; if(it.qty>10) it.qty=10; SG.cart=cart; updateBadges(); renderMiniCart(); renderCartPage(); };
window.applyCoupon=function(e){
  e.preventDefault();
  var code=document.getElementById('couponInput').value.trim().toUpperCase();
  var m=document.getElementById('couponMsg');
  if(!code){ SG.coupon=null; m.textContent='কুপন মুছে ফেলা হয়েছে।'; m.style.color='var(--muted)'; renderCartPage(); return; }
  m.textContent='যাচাই করা হচ্ছে…'; m.style.color='var(--muted)';
  if(!window.SG_API){ m.textContent='সার্ভারের সাথে সংযোগ নেই — কুপন যাচাই করা যাচ্ছে না।'; m.style.color='var(--red)'; return; }
  SG_API.ready.then(function(ok){
    if(!ok){ m.textContent='সার্ভারের সাথে সংযোগ নেই — কুপন যাচাই করা যাচ্ছে না।'; m.style.color='var(--red)'; return null; }
    return SG_API.validateCoupon(code, cartSubtotal());
  }).then(function(res){
    if(!res) return;
    if(res.valid){ SG.coupon={ code: code, discount: res.discount||0 }; m.textContent='কুপন প্রযোজ্য হয়েছে: '+code+' (− '+fmt(res.discount||0)+')'; m.style.color='var(--green)'; toast('কুপন প্রযোজ্য হয়েছে'); }
    else { SG.coupon=null; m.textContent=res.message || 'দুঃখিত, কুপন কোডটি সঠিক নয়।'; m.style.color='var(--red)'; }
    renderCartPage();
  }).catch(function(err){
    SG.coupon=null;
    m.textContent=(err && err.message) || 'কুপন যাচাই করা যায়নি — আবার চেষ্টা করুন।'; m.style.color='var(--red)';
    renderCartPage();
  });
};
document.addEventListener('DOMContentLoaded', function(){ renderCartPage(); document.querySelectorAll('input[name="shipArea"]').forEach(function(el){ el.addEventListener('change', renderCartPage); }); });


""")
w('assets/js/checkout.js', r"""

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


""")
w('assets/js/account.js', r"""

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


""")
print("page js done")

# ---------- HTML ----------
HEAD = """<!DOCTYPE html><html lang="bn"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | সিগনোরা শপ — SIGNORA SHOP</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Noto+Sans+Bengali:wght@400;600;700&family=Noto+Serif+Bengali:wght@500;600;700;800&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.css" rel="stylesheet">
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css"><link rel="stylesheet" href="assets/css/responsive.css"><link rel="stylesheet" href="assets/css/animations.css">
</head><body><div id="site-header"></div><main>{body}</main><div id="site-footer"></div>
<script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.js"></script>
<script src="assets/js/config.js"></script><script src="assets/js/products.js"></script><script src="assets/js/api.js"></script><script src="assets/js/common.js"></script>
{extra}
</body></html>"""
def page(name, title, desc, body, extra=""):
    w(name, HEAD.format(title=title, desc=desc, body=body, extra=extra))
def H(img): return f"https://images.unsplash.com/photo-{img}?auto=format&fit=crop&w=1200&q=80"
def blog_card(i, t, d, s=''):
    link = f'blog-details.html?slug={s}' if s else 'blog-details.html'
    return f'''<div class="col-md-4"><article class="blog-card reveal"><img loading="lazy" src="{H(POOL[(i*3)%len(POOL)])}" alt="{t}"><div class="body"><small style="color:var(--muted)">{d}</small><h3 style="font-size:1.1rem;margin-top:6px">{t}</h3><a href="{link}" class="fw-bold" style="color:var(--maroon)">আরও পড়ুন <i class="fa-solid fa-arrow-right"></i></a></div></article></div>'''

# INDEX
index_body = f"""
<section class="hero"><div class="container py-5"><div class="row align-items-center g-4">
<div class="col-lg-6"><p class="eyebrow text-start"><i class="fa-solid fa-sparkles"></i> প্রিমিয়াম বিউটি কেয়ার</p><h1>আপনার রূপের যত্নে<br><span>সেরা প্রসাধনী,</span><br>এখন এক ঠিকানায়</h1>
<p class="lead" style="color:var(--muted)">ত্বকের যত্ন, মেকআপ, চুলের যত্ন ও পারফিউম — মানসম্মত পণ্য, সহজ অর্ডার এবং সারা দেশে ক্যাশ অন ডেলিভারি।</p>
<div class="d-flex gap-2 flex-wrap"><a class="btn btn-primary" href="shop.html">এখনই কেনাকাটা করুন</a><a class="btn btn-outline" href="shop.html?filter=sale">বিশেষ ছাড় দেখুন</a></div>
<div class="d-flex gap-4 mt-4"><div><strong style="font-size:1.3rem">৫৫+</strong><br><small style="color:var(--muted)">মানসম্মত পণ্য</small></div><div><strong style="font-size:1.3rem">ক্যাশ অন ডেলিভারি</strong><br><small style="color:var(--muted)">সারা দেশে</small></div><div><strong style="font-size:1.3rem">৬৪ জেলা</strong><br><small style="color:var(--muted)">ডেলিভারি</small></div></div></div>
<div class="col-lg-6 position-relative"><img class="hero-img" src="{H('1596462502278-27bfdc403348')}" alt="সিগনোরা শপ প্রিমিয়াম প্রসাধনী পণ্য"><div class="hero-card"><img src="https://perbelo.com/wp-content/uploads/2026/05/Forest-Vita-C-Tangerine-Toning-Serum-50-ml-3-1250.jpg" alt="ভিটা-সি টোনিং সিরাম"><div><strong>ভিটা-সি টোনিং সিরাম</strong><br><span style="color:var(--maroon);font-weight:700">৳১২৫০</span> <del style="color:var(--muted)">৳১৪৫০</del></div><a class="btn btn-primary btn-sm ms-2" href="product.html?id=435">কিনুন</a></div></div>
</div></div></section>


<section class="section"><div class="container"><p class="eyebrow">ক্যাটাগরি</p><h2 class="section-title">ক্যাটাগরি অনুযায়ী কেনাকাটা করুন</h2><div class="row g-4" id="catGrid"></div></div></section>

<section class="section pt-0"><div class="container"><p class="eyebrow">সেরা বিক্রিত</p><h2 class="section-title">সেরা বিক্রিত পণ্য</h2><div class="row g-4" id="bestGrid"></div><div class="text-center mt-4"><a class="btn btn-outline" href="shop.html?filter=best">সব সেরা বিক্রিত দেখুন</a></div></div></section>

<section class="section pt-0"><div class="container"><div class="promo reveal"><div class="row align-items-center"><div class="col-lg-7"><p style="color:#F3D9A4;font-weight:700">সীমিত সময়ের অফার</p><h2>২০০০ টাকার বেশি অর্ডারে ফ্রি ডেলিভারি!</h2><p>সারা দেশে ক্যাশ অন ডেলিভারি — পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।</p><a class="btn mt-2" href="shop.html">অফারটি নিন</a></div><div class="col-lg-5 text-center"><img src="{H('1596462502278-27bfdc403348')}" class="rounded-4 mt-3 mt-lg-0" style="height:220px;width:100%;object-fit:cover" alt="বিশেষ ছাড়"></div></div></div></div></section>

<section class="section pt-0"><div class="container"><p class="eyebrow">ত্বকের সমস্যা অনুযায়ী</p><h2 class="section-title">ত্বকের যত্ন, সমস্যা অনুযায়ী</h2><div class="row g-4">
<div class="col-6 col-md-4"><a class="concern-card" href="shop.html" style="height:190px"><img src="{H('1556228720-195a672e8a03')}" alt="ব্রণের যত্ন"><span>ব্রণের যত্ন</span></a></div>
<div class="col-6 col-md-4"><a class="concern-card" href="shop.html" style="height:190px"><img src="{H('1556228720-195a672e8a03')}" alt="শুষ্ক ত্বক"><span>শুষ্ক ত্বক</span></a></div>
<div class="col-6 col-md-4"><a class="concern-card" href="shop.html" style="height:190px"><img src="{H('1571781926291-c477ebfd024b')}" alt="তৈলাক্ত ত্বক"><span>তৈলাক্ত ত্বক</span></a></div>
<div class="col-6 col-md-4"><a class="concern-card" href="shop.html" style="height:190px"><img src="{H('1586495777744-4413f21062fa')}" alt="ত্বকের উজ্জ্বলতা"><span>ত্বকের উজ্জ্বলতা</span></a></div>
<div class="col-6 col-md-4"><a class="concern-card" href="shop.html" style="height:190px"><img src="{H('1608248543803-ba4f8c70ae0b')}" alt="ত্বকের আর্দ্রতা"><span>ত্বকের আর্দ্রতা</span></a></div>
<div class="col-6 col-md-4"><a class="concern-card" href="shop.html?filter=new" style="height:190px"><img src="{H('1522335789203-aabd1fc54bc9')}" alt="নতুন পণ্য"><span>নতুন পণ্য দেখুন</span></a></div>
</div></div></section>

<section class="section pt-0"><div class="container"><p class="eyebrow">বিশেষ ছাড়</p><h2 class="section-title">বিশেষ ছাড়ের পণ্য</h2><div class="row g-4" id="saleGrid"></div></div></section>

<section class="section pt-0"><div class="container"><p class="eyebrow">নতুন পণ্য</p><h2 class="section-title">নতুন আগত পণ্য</h2><div class="row g-4" id="newGrid"></div>
<div class="row g-4 mt-4"><div class="col-md-4"><a href="category.html?cat=skincare" class="concern-card" style="height:220px"><img src="{H('1556228578-8c89e6adf883')}" alt="স্কিনকেয়ার কালেকশন"><span>স্কিনকেয়ার কালেকশন</span></a></div><div class="col-md-4"><a href="category.html?cat=makeup" class="concern-card" style="height:220px"><img src="{H('1512496015851-a90fb38ba796')}" alt="মেকআপ কালেকশন"><span>মেকআপ কালেকশন</span></a></div><div class="col-md-4"><a href="category.html?cat=perfume" class="concern-card" style="height:220px"><img src="{H('1541643600914-78b084683601')}" alt="পারফিউম কালেকশন"><span>পারফিউম কালেকশন</span></a></div></div></div></section>

<section class="section pt-0" id="recentSec" style="display:none"><div class="container"><h2 class="section-title">সম্প্রতি দেখা পণ্য</h2><div class="row g-4" id="recentGrid"></div></div></section>

<section class="section pt-0"><div class="container"><p class="eyebrow">গ্রাহকের মতামত</p><h2 class="section-title">গ্রাহকরা যা বলছেন</h2><div class="row g-4">
<div class="col-md-4"><div class="testi reveal"><div class="stars"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div><p>“পণ্যের মান খুব ভালো, প্যাকেজিংও যত্নে করা। ডেলিভারি পেয়েছি দুই দিনে।”</p><strong>— তানিয়া আহমেদ, ঢাকা</strong></div></div>
<div class="col-md-4"><div class="testi reveal"><div class="stars"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div><p>“সিরামটা আমার ত্বকে দারুণ মানিয়েছে। ক্যাশ অন ডেলিভারি থাকায় নিশ্চিন্তে অর্ডার করেছি।”</p><strong>— নুসরাত জাহান, চট্টগ্রাম</strong></div></div>
<div class="col-md-4"><div class="testi reveal"><div class="stars"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-regular fa-star"></i></div><p>“দাম অনুযায়ী মান ভালো। গ্রাহক সেবা থেকে দ্রুত উত্তর পেয়েছি।”</p><strong>— ফারহানা রহমান, সিলেট</strong></div></div>
</div></div></section>

<section class="section pt-0"><div class="container"><p class="eyebrow">বিউটি টিপস</p><h2 class="section-title">বিউটি টিপস ও ব্লগ</h2><div class="row g-4" id="homeBlogGrid">
{blog_card(1,'শীতকালে ত্বকের যত্নের সহজ রুটিন','৭ ডিসেম্বর, ২০২৬','shitkale-toker-jotno')}
{blog_card(4,'ভিটামিন সি সিরাম ব্যবহারের সঠিক নিয়ম','৫ ডিসেম্বর, ২০২৬','vitamin-c-serum-niyom')}
{blog_card(7,'প্রতিদিনের মেকআপে যে ভুলগুলো এড়াবেন','২ ডিসেম্বর, ২০২৬','makeup-bhul-eraben')}
</div></div></section>
<script>document.addEventListener('DOMContentLoaded',function(){{ if(!window.SG_API) return; SG_API.ready.then(function(ok){{ if(!ok) return null; return SG_API.getBlogPosts(); }}).then(function(res){{ if(!res||!res.data||!res.data.length) return; var g=document.getElementById('homeBlogGrid'); if(!g) return; g.innerHTML=res.data.slice(0,3).map(function(p){{ return SG_API.blogCardHTML(p); }}).join(''); }}).catch(function(){{}}); }});</script>


<section class="section pt-0"><div class="container"><div class="newsletter reveal"><h2>নতুন অফার ও পণ্যের খবর পান</h2><form class="d-flex gap-2 justify-content-center flex-wrap" onsubmit="newsletterSubmit(event,this)"><input class="form-control" style="max-width:340px" type="email" required placeholder="আপনার ইমেইল ঠিকানা"><button class="btn btn-primary">সাবস্ক্রাইব করুন</button></form></div></div></section>
"""
page('index.html','হোম — প্রিমিয়াম প্রসাধনী অনলাইন শপ','সিগনোরা শপ — বাংলাদেশের প্রিমিয়াম প্রসাধনী অনলাইন শপ। ত্বকের যত্ন, মেকআপ, চুলের যত্ন ও পারফিউম।', index_body, '<script src="assets/js/app.js"></script>')

# SHOP (shared layout used by shop/category/search)
def shop_layout(title_id='shopTitle', show_search=False):
    return f"""
<section class="page-hero"><div class="container"><nav aria-label="ব্রেডক্রাম্ব"><ol class="breadcrumb justify-content-center"><li class="breadcrumb-item"><a href="index.html">হোম</a></li><li class="breadcrumb-item active" aria-current="page">শপ</li></ol></nav><h1 id="{title_id}">সকল পণ্য</h1>{'<p style="color:var(--muted)"><span id="searchKeyword"></span></p>' if show_search else ''}</div></section>
<section class="section"><div class="container"><div class="row">
<div class="col-lg-3"><button class="btn btn-outline w-100 d-lg-none mb-3" onclick="document.getElementById('filterPanel').classList.toggle('d-none')"><i class=\"fa-solid fa-filter\"></i> ফিল্টার দেখুন / লুকান</button><div id="filterPanel">
<div class="filter-box"><h3>ক্যাটাগরি</h3><div id="catList"></div></div>
<div class="filter-box"><h3>দাম</h3><div class="d-flex gap-2"><input id="minPrice" type="number" class="form-control" placeholder="সর্বনিম্ন" value="0"><input id="maxPrice" type="number" class="form-control" placeholder="সর্বোচ্চ" value="5000"></div><small style="color:var(--muted)">টাকায় দামের সীমা দিন।</small></div>
<div class="filter-box"><h3>ব্র্যান্ড</h3><label><input type="radio" name="brandf" data-filter="brand" value=""> সব ব্র্যান্ড</label>{BRAND_RADIOS}</div>
<div class="filter-box"><h3>ত্বকের ধরন</h3><select class="form-select" data-filter="skin"><option value="">সব ধরন</option>{SKIN_OPTIONS}</select></div>
<div class="filter-box"><h3>ত্বকের সমস্যা</h3><select class="form-select" data-filter="concern"><option value="">সব সমস্যা</option>{CONCERN_OPTIONS}</select></div>
<div class="filter-box"><h3>অন্যান্য</h3><label><input type="checkbox" id="discountChk" data-filter="discount"> শুধু ছাড়ের পণ্য</label><label>রেটিং: <select data-filter="rating" class="form-select d-inline-block" style="width:auto"><option value="0">সব</option><option value="4">৪ ও বেশি</option><option value="4.5">৪.৫ ও বেশি</option></select></label><label>স্টক: <select data-filter="avail" class="form-select d-inline-block" style="width:auto"><option value="">সব</option><option value="in">স্টকে আছে</option><option value="out">স্টক শেষ</option></select></label></div>
<button class="btn btn-outline w-100" onclick="clearFilters()">সব ফিল্টার মুছুন</button>
</div></div>
<div class="col-lg-9"><div class="price-top"><div class="d-flex flex-wrap align-items-end gap-3"><div><label class="form-label mb-1">দামের সীমা (৳)</label><div class="d-flex align-items-center gap-2"><input id="tpMin" type="number" class="form-control" style="width:110px" value="0" min="0" max="5000"><span>—</span><input id="tpMax" type="number" class="form-control" style="width:110px" value="5000" min="0" max="5000"></div></div><div class="flex-grow-1" style="min-width:200px"><input id="tpRange" type="range" class="form-range w-100" min="0" max="5000" step="50" value="5000" aria-label="সর্বোচ্চ দাম"><div class="d-flex justify-content-between" style="color:var(--muted);font-size:.85rem"><span>৳০</span><span id="tpLabel">সর্বোচ্চ ৳৫,০০০</span><span>৳৫,০০০</span></div></div><button class="btn btn-primary" id="tpApply" type="button">দাম প্রয়োগ করুন</button></div></div>
<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3"><span id="prodCount" style="font-weight:600"></span><select id="sortSel" class="form-select" style="width:auto"><option value="popular">জনপ্রিয়তা অনুযায়ী</option><option value="low">দাম: কম থেকে বেশি</option><option value="high">দাম: বেশি থেকে কম</option><option value="rating">রেটিং অনুযায়ী</option><option value="newest">নতুন আগে</option></select></div>
<div id="activeChips" class="d-flex flex-wrap gap-2 mb-3"></div>
<div class="row g-4" id="shopGrid"></div>
<div class="text-center mt-4"><button class="btn btn-primary" id="loadMore">আরও পণ্য দেখুন</button></div></div>
</div></div></section>
"""
page('shop.html','শপ — সকল পণ্য','সিগনোরা শপের সব প্রসাধনী পণ্য — ফিল্টার, সাজানো ও ছাড়সহ।', shop_layout(), '<script src="assets/js/shop.js"></script>')
page('category.html','ক্যাটাগরি','ক্যাটাগরি অনুযায়ী সিগনোরা শপের পণ্য।', shop_layout(), '<script src="assets/js/shop.js"></script>')
page('search.html','খুঁজুন','সিগনোরা শপে পণ্য খুঁজুন।', shop_layout(show_search=True), '<script src="assets/js/shop.js"></script>')
for slug, bn in [('skincare','ত্বকের যত্ন'),('makeup','মেকআপ'),('haircare','চুলের যত্ন'),('bodycare','বডি কেয়ার'),('perfume','পারফিউম')]:
    page(f'{slug}.html', f'{bn} — সিগনোরা শপ', f'সিগনোরা শপের {bn} পণ্য।', shop_layout(), f'<script>window.__PRESET_CAT="{slug}";</script><script src="assets/js/shop.js"></script>')

# PRODUCT
prod_body = """
<section class="section"><div class="container"><nav aria-label="ব্রেডক্রাম্ব"><ol class="breadcrumb"><li class="breadcrumb-item"><a href="index.html">হোম</a></li><li class="breadcrumb-item"><a href="shop.html">শপ</a></li><li class="breadcrumb-item active" aria-current="page">পণ্যের বিস্তারিত</li></ol></nav>
<div class="row g-4 mt-1"><div class="col-lg-6"><img id="pMain" class="gallery-main" src="" alt=""><div class="d-flex gap-2 mt-2 flex-wrap" id="pThumbs"></div></div>
<div class="col-lg-6"><span id="pCat" style="color:var(--muted)"></span><h1 id="pName" class="mt-1"></h1><div id="pStars" class="stars"></div><small id="pSku" style="color:var(--muted)"></small><div id="pPrice" class="my-3"></div><p id="pShort"></p><div id="pStock" class="mb-3"></div>
<div id="variantBox" class="mb-3"></div><p id="selVariant" style="color:var(--muted);font-size:.9rem"></p>
<div class="d-flex gap-2 align-items-center flex-wrap mb-3"><span class="qty"><button onclick="chQty(-1)" aria-label="কমিয়ে দিন"><i class="fa-solid fa-minus"></i></button><span id="qtyVal" style="min-width:42px;text-align:center;font-weight:700">১</span><button onclick="chQty(1)" aria-label="বাড়িয়ে দিন"><i class="fa-solid fa-plus"></i></button></span><button id="addBtn" class="btn btn-primary flex-grow-1">কার্টে যোগ করুন</button><button id="buyBtn" class="btn btn-rose flex-grow-1">এখনই কিনুন</button><button id="wishBtn" class="wish-btn" style="position:static" aria-label="পছন্দের তালিকা"><i class="fa-regular fa-heart"></i></button></div>
<div class="border rounded p-3" style="background:#fff"><strong>ডেলিভারি ও পেমেন্ট</strong><ul class="mb-0 mt-2" style="color:#5b4a45"><li>ঢাকার ভিতরে ডেলিভারি চার্জ ৳৬০, ঢাকার বাইরে ৳১২০। ২০০০ টাকার বেশি অর্ডারে ফ্রি ডেলিভারি।</li><li>পেমেন্ট শুধু ক্যাশ অন ডেলিভারি — পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।</li></ul></div></div></div>
<div class="mt-5"><div class="border-bottom"><button class="tab-btn active" onclick="showTab(event,'tabDesc')">বিবরণ</button><button class="tab-btn" onclick="showTab(event,'tabIng')">উপাদান</button><button class="tab-btn" onclick="showTab(event,'tabHow')">ব্যবহারবিধি</button><button class="tab-btn" onclick="showTab(event,'tabRev')">মতামত</button></div>
<div id="tabDesc" class="tab-pane py-3"><p id="pDesc"></p></div><div id="tabIng" class="tab-pane py-3" style="display:none"><p id="pIng"></p></div><div id="tabHow" class="tab-pane py-3" style="display:none"><p id="pHow"></p><p style="color:var(--muted)">কোনো চিকিৎসা দাবি করা হয় না; ত্বকে অস্বস্তি হলে ব্যবহার বন্ধ করুন।</p></div>
<div id="tabRev" class="tab-pane py-3" style="display:none"><div id="reviewList"></div><form onsubmit="submitReview(event)" class="border rounded p-3 mt-3" style="background:#fff"><h3 style="font-size:1.1rem">আপনার মতামত লিখুন</h3><input id="rvName" class="form-control mb-2" placeholder="আপনার নাম"><input id="rvEmail" type="email" class="form-control mb-2" placeholder="ইমেইল (ঐচ্ছিক)"><select id="rvRating" class="form-select mb-2"><option value="5">৫ তারকা</option><option value="4">৪ তারকা</option><option value="3">৩ তারকা</option><option value="2">২ তারকা</option><option value="1">১ তারকা</option></select><textarea id="rvText" class="form-control mb-2" rows="3" placeholder="পণ্যটি সম্পর্কে আপনার অভিজ্ঞতা লিখুন"></textarea><button class="btn btn-primary btn-sm">মতামত জমা দিন</button><small style="color:var(--muted)">মতামত যাচাইয়ের পর প্রকাশ করা হবে।</small></form></div></div>
<h2 class="section-title mt-5">একসাথে কেনা হয়</h2><div class="row g-4" id="fbtGrid"></div>
<h2 class="section-title mt-5">সম্পর্কিত পণ্য</h2><div class="row g-4" id="relGrid"></div>
</div></section>
<div class="sticky-mobile-cta"><button class="btn btn-outline" onclick="document.getElementById('addBtn').click()">কার্টে যোগ করুন</button><button class="btn btn-primary" onclick="document.getElementById('buyBtn').click()">এখনই কিনুন</button></div>
<script>function showTab(e,id){document.querySelectorAll('.tab-pane').forEach(function(p){p.style.display='none';});document.getElementById(id).style.display='block';document.querySelectorAll('.tab-btn').forEach(function(b){b.classList.remove('active');});e.target.classList.add('active');}</script>
"""
page('product.html','পণ্যের বিস্তারিত','সিগনোরা শপের পণ্যের বিস্তারিত বিবরণ, দাম ও মতামত।', prod_body, '<script src="assets/js/product.js"></script>')

# CART
cart_body = """
<section class="page-hero"><div class="container"><h1>শপিং ব্যাগ</h1></div></section>
<section class="section"><div class="container"><div class="row g-4"><div class="col-lg-8"><div id="cartItems"></div>
<div class="mt-4"><h3 style="font-size:1.1rem">ডেলিভারি এলাকা</h3><label class="me-3"><input type="radio" name="shipArea" value="inside" checked> ঢাকার ভিতরে (৳৬০)</label><label><input type="radio" name="shipArea" value="outside"> ঢাকার বাইরে (৳১২০)</label></div>
<div class="mt-3"><a class="btn btn-outline" href="shop.html"><i class="fa-solid fa-arrow-left"></i> কেনাকাটা চালিয়ে যান</a></div></div>
<div class="col-lg-4"><div class="filter-box"><h3>অর্ডার সারাংশ</h3>
<form onsubmit="applyCoupon(event)" class="d-flex gap-2 mb-2"><input id="couponInput" class="form-control" placeholder="কুপন কোড লিখুন"><button class="btn btn-outline btn-sm">প্রয়োগ</button></form><small id="couponMsg" style="color:var(--muted)">কুপন কোড থাকলে লিখুন — সার্ভার থেকে যাচাই করা হবে।</small>
<hr><div class="d-flex justify-content-between py-1"><span>সাবটোটাল</span><span id="ctSub">৳০</span></div><div class="d-flex justify-content-between py-1"><span>ছাড়</span><span id="ctDisc">৳০</span></div><div class="d-flex justify-content-between py-1"><span>ডেলিভারি</span><span id="ctShip">৳০</span></div><hr><div class="d-flex justify-content-between"><strong>সর্বমোট</strong><strong id="ctTotal">৳০</strong></div>
<a class="btn btn-primary w-100 mt-3" href="checkout.html">অর্ডার সম্পন্ন করুন</a></div></div></div>
<h2 class="section-title mt-5">আপনার পছন্দ হতে পারে</h2><div class="row g-4" id="suggGrid"></div></div></section>
<script>document.addEventListener('DOMContentLoaded',function(){var n=document.getElementById('suggGrid');if(n)n.innerHTML=SG_PRODUCTS.slice(8,12).map(function(p){return '<div class="col-6 col-md-3">'+productCard(p)+'</div>';}).join('');});</script>
"""
page('cart.html','শপিং ব্যাগ','আপনার কার্ট — পরিমাণ, ছাড় ও ডেলিভারি হিসাব।', cart_body, '<script src="assets/js/cart.js"></script>')

# CHECKOUT
chk_body = """
<section class="page-hero"><div class="container"><h1>অর্ডার সম্পন্ন করুন</h1><p style="color:var(--muted)">তথ্য দিন — অর্ডারটি সরাসরি আমাদের সার্ভারে পাঠানো হবে। পেমেন্ট শুধু ক্যাশ অন ডেলিভারি।</p></div></section>
<section class="section"><div class="container"><form onsubmit="submitOrder(event)" novalidate><div class="row g-4">
<div class="col-lg-7"><div class="filter-box"><h3>গ্রাহকের তথ্য</h3>
<div class="mb-3"><label class="form-label">পূর্ণ নাম *</label><input id="fName" class="form-control" placeholder="যেমন: আয়েশা সিদ্দিকা"><small class="invalid-feedback" id="eName"></small></div>
<div class="row"><div class="col-md-6 mb-3"><label class="form-label">মোবাইল নম্বর *</label><input id="fMobile" class="form-control" placeholder="০১XXXXXXXXX" inputmode="tel"><small class="invalid-feedback" id="eMobile"></small></div>
<div class="col-md-6 mb-3"><label class="form-label">ইমেইল (ঐচ্ছিক)</label><input id="fEmail" type="email" class="form-control" placeholder="you@example.com"></div></div>
<div class="mb-3"><label class="form-label">বিস্তারিত ঠিকানা *</label><textarea id="fAddress" class="form-control" rows="2" placeholder="বাড়ি/ফ্ল্যাট, রাস্তা, এলাকা"></textarea><small class="invalid-feedback" id="eAddress"></small></div>
<div class="row"><div class="col-md-4 mb-3"><label class="form-label">বিভাগ</label><select id="fDivision" class="form-select"><option>ঢাকা</option><option>চট্টগ্রাম</option><option>সিলেট</option><option>খুলনা</option><option>রাজশাহী</option><option>বরিশাল</option><option>রংপুর</option><option>ময়মনসিংহ</option></select></div>
<div class="col-md-4 mb-3"><label class="form-label">জেলা *</label><input id="fDistrict" class="form-control" placeholder="যেমন: ঢাকা"><small class="invalid-feedback" id="eDistrict"></small></div>
<div class="col-md-4 mb-3"><label class="form-label">এলাকা / থানা *</label><input id="fThana" class="form-control" placeholder="যেমন: ধানমন্ডি"><small class="invalid-feedback" id="eThana"></small></div></div></div>
<div class="filter-box"><h3>ডেলিভারি</h3><label class="d-block"><input type="radio" name="delivery" value="inside" checked> ঢাকার ভিতরে — ৳৬০</label><label class="d-block"><input type="radio" name="delivery" value="outside"> ঢাকার বাইরে — ৳১২০</label><small style="color:var(--muted)">২০০০ টাকার বেশি অর্ডারে ডেলিভারি ফ্রি।</small></div>
<div class="filter-box"><h3>পেমেন্ট মাধ্যম</h3>
<label class="d-block"><input type="radio" name="payment" value="cod" checked> ক্যাশ অন ডেলিভারি</label>
<div class="cod-note mt-3">পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।</div></div></div>
<div class="col-lg-5"><div class="filter-box"><h3>অর্ডার সারাংশ</h3><div id="orderItems"></div><hr>
<div class="d-flex justify-content-between py-1"><span>সাবটোটাল</span><span id="coSub">৳০</span></div><div class="d-flex justify-content-between py-1"><span>ছাড়</span><span id="coDisc">৳০</span></div><div class="d-flex justify-content-between py-1"><span>ডেলিভারি</span><span id="coShip">৳০</span></div><hr><div class="d-flex justify-content-between"><strong>সর্বমোট</strong><strong id="coTotal">৳০</strong></div>
<div id="coError" class="alert alert-danger mt-3" style="display:none" role="alert"></div><button id="coSubmit" class="btn btn-primary w-100 mt-3" type="submit">অর্ডারটি সম্পন্ন করুন</button><a class="btn btn-outline w-100 mt-2" href="cart.html">কার্টে ফিরে যান</a></div></div>
</div></form></div></section>
"""
page('checkout.html','অর্ডার সম্পন্ন করুন','সিগনোরা শপ চেকআউট — ক্যাশ অন ডেলিভারি।', chk_body, '<script src="assets/js/checkout.js"></script>')

# ORDER SUCCESS / WISHLIST / TRACK
succ_body = """
<section class="section"><div class="container text-center"><div style="font-size:64px;color:var(--green)"><i class="fa-regular fa-circle-check"></i></div><h1>অর্ডারটি সফল হয়েছে!</h1><p style="color:var(--muted)">ধন্যবাদ! আপনার অর্ডারটি গৃহীত হয়েছে। পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।</p>
<div class="filter-box mx-auto text-start" style="max-width:560px"><h3>অর্ডারের বিবরণ</h3><p>অর্ডার নম্বর: <strong id="ordId">—</strong></p><div id="ordSummary"></div><p id="ordAddr" style="color:var(--muted)"></p></div>
<div class="d-flex gap-2 justify-content-center flex-wrap mt-3"><a class="btn btn-primary" href="shop.html">কেনাকাটা চালিয়ে যান</a><a class="btn btn-outline" id="trackLink" href="track-order.html">অর্ডার ট্র্যাক করুন</a></div></div></section>
<script>document.addEventListener('DOMContentLoaded',function(){var id=new URLSearchParams(location.search).get('id')||localStorage.getItem('sg_last_order');var o=(SG.orders||[]).find(function(x){return x.id===id;});if(!o){document.getElementById('ordId').textContent=id||'—';return;}document.getElementById('ordId').textContent=o.id;document.getElementById('ordSummary').innerHTML=o.items.map(function(c){var p=getProduct(c.id);return p?'<div class="d-flex justify-content-between py-1"><span>'+p.name+' × '+bn(c.qty)+'</span><span>'+fmt(unitPrice(p,c)*c.qty)+'</span></div>':'';}).join('')+'<hr><div class="d-flex justify-content-between"><strong>সর্বমোট</strong><strong>'+fmt(o.total)+'</strong></div>';document.getElementById('ordAddr').textContent='ডেলিভারি: '+o.address+' • পেমেন্ট: ক্যাশ অন ডেলিভারি — পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।';document.getElementById('trackLink').href='track-order.html?id='+o.id;});</script>
"""
page('order-success.html','অর্ডার সফল হয়েছে','আপনার অর্ডারটি সফলভাবে গৃহীত হয়েছে।', succ_body)
wish_body = """
<section class="page-hero"><div class="container"><h1>পছন্দের তালিকা</h1></div></section>
<section class="section"><div class="container"><div class="row g-4" id="wishGrid"></div></div></section>
<script>window.renderWishlistPage=function(){var g=document.getElementById('wishGrid');if(!g)return;if(!SG.wish.length){g.innerHTML='<div class="col-12"><div class="empty"><div class="ic"><i class="fa-regular fa-heart"></i></div><h3>পছন্দের তালিকা খালি</h3><p>হার্ট আইকনে ক্লিক করে পণ্য সংরক্ষণ করুন।</p><a class="btn btn-primary" href="shop.html">পণ্য দেখুন</a></div></div>';return;}g.innerHTML=SG.wish.map(function(id){var p=getProduct(id);return p?'<div class="col-6 col-md-3">'+productCard(p)+'</div>':'';}).join('');};document.addEventListener('DOMContentLoaded',renderWishlistPage);</script>
"""
page('wishlist.html','পছন্দের তালিকা','আপনার পছন্দের পণ্যের তালিকা।', wish_body)
track_body = """

<section class="page-hero"><div class="container"><h1>অর্ডার ট্র্যাক করুন</h1></div></section>
<section class="section"><div class="container" style="max-width:640px"><div id="myOrders" class="mb-4"></div><form class="filter-box" onsubmit="trackSubmit(event)"><label class="form-label">অর্ডার নম্বর</label><input id="tId" class="form-control mb-3" placeholder="যেমন: SG-20261207-1234"><label class="form-label">মোবাইল নম্বর</label><input id="tMob" class="form-control mb-3" placeholder="০১XXXXXXXXX"><button class="btn btn-primary w-100">খুঁজুন</button></form>
<div id="trackResult" class="mt-4"></div></div></section>
<script>
function renderTrack(d, mob){
  var box=document.getElementById('trackResult');
  var steps=['received','confirmed','processing','shipped','delivered'];
  var hist=d.statusHistory||[];
  var curIdx=steps.indexOf(d.status);
  var tl='';
  if(hist.length){
    tl=hist.map(function(h){
      return '<li class="done"><strong>'+orderStatusBn(h.status)+'</strong><br><small style="color:var(--muted)">'+(h.note||'')+' '+(h.changedAt?('— '+new Date(h.changedAt).toLocaleString('bn-BD',{day:'numeric',month:'long',year:'numeric',hour:'2-digit',minute:'2-digit'})):'')+'</small></li>';
    }).join('');
  } else {
    tl=steps.map(function(s,i){ return '<li class="'+(i<=curIdx?'done':'')+'"><strong>'+orderStatusBn(s)+'</strong><br><small style="color:var(--muted)">'+(i<=curIdx?'সম্পন্ন':'অপেক্ষমাণ')+'</small></li>'; }).join('');
  }
  var items=(d.items||[]).map(function(it){
    return '<div class="d-flex justify-content-between py-1"><span>'+it.productName+' × '+bn(it.quantity)+'</span><span>'+fmt(it.lineTotal)+'</span></div>';
  }).join('');
  var canCancel=(d.status!=='cancelled' && d.status!=='delivered');
  box.innerHTML='<div class="filter-box"><h3>'+d.orderNumber+'</h3><p>অবস্থা: <strong>'+orderStatusBn(d.status)+'</strong></p><ul class="timeline">'+tl+'</ul><hr>'+items
    +'<div class="d-flex justify-content-between py-1"><span>সাবটোটাল</span><span>'+fmt(d.subtotal)+'</span></div>'
    +'<div class="d-flex justify-content-between py-1"><span>ছাড়</span><span>− '+fmt(d.discount||0)+'</span></div>'
    +'<div class="d-flex justify-content-between py-1"><span>ডেলিভারি</span><span>'+fmt(d.deliveryCharge||0)+'</span></div><hr>'
    +'<div class="d-flex justify-content-between"><strong>সর্বমোট</strong><strong>'+fmt(d.total)+'</strong></div>'
    +'<p class="cod-note mt-3">'+(d.paymentNote||SG_API.COD_NOTE)+'</p>'
    +(canCancel?'<button class="btn btn-outline mt-2" onclick="cancelTrackedOrder(\''+d.orderNumber+'\',\''+mob+'\')">অর্ডার বাতিল করুন</button>':'')
    +'</div>';
}
function trackSubmit(e){
  e.preventDefault();
  var id=document.getElementById('tId').value.trim();
  var mob=document.getElementById('tMob').value.trim().replace(/[^0-9]/g,'');
  var box=document.getElementById('trackResult');
  if(!id||!mob){ box.innerHTML='<div class="alert alert-warning">অর্ডার নম্বর ও মোবাইল নম্বর দিন।</div>'; return; }
  box.innerHTML='<p style="color:var(--muted)">খোঁজা হচ্ছে…</p>';
  if(!window.SG_API){ box.innerHTML='<div class="alert alert-danger">সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না — পরে আবার চেষ্টা করুন।</div>'; return; }
  SG_API.ready.then(function(ok){
    if(!ok){ box.innerHTML='<div class="alert alert-danger">সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না — পরে আবার চেষ্টা করুন।</div>'; return null; }
    return SG_API.trackOrder(id, mob);
  }).then(function(res){
    if(!res) return;
    renderTrack(res.data, mob);
  }).catch(function(){
    box.innerHTML='<div class="alert alert-warning">অর্ডার পাওয়া যায়নি।</div>';
  });
}
function cancelTrackedOrder(num, mob){
  if(!confirm('অর্ডারটি বাতিল করতে চান?')) return;
  SG_API.cancelOrder(num, mob).then(function(res){
    toast('অর্ডারটি বাতিল করা হয়েছে');
    renderTrack(res.data, mob);
  }).catch(function(err){ toast(err && err.message ? err.message : 'বাতিল করা যায়নি — আবার চেষ্টা করুন।'); });
}
document.addEventListener('DOMContentLoaded',function(){
  if(window.renderMyOrders) renderMyOrders();
  var id=new URLSearchParams(location.search).get('id');
  if(id){ document.getElementById('tId').value=id; }
});
</script>


"""
page('track-order.html','অর্ডার ট্র্যাক করুন','আপনার অর্ডারের অবস্থা জানুন।', track_body, '<script src="assets/js/account.js"></script>')

# ACCOUNT pages
login_body = """

<section class="section"><div class="container" style="max-width:480px"><div class="filter-box" id="loginFormBox"><h1 style="font-size:1.5rem">লগইন করুন</h1><p style="color:var(--muted)">আপনার অ্যাকাউন্টে লগইন করে আগের অর্ডারগুলো দেখুন।</p>
<form onsubmit="realLogin(event)"><label class="form-label">ইমেইল</label><input id="lEmail" type="email" class="form-control mb-3" placeholder="you@example.com"><label class="form-label">পাসওয়ার্ড</label><input id="lPass" type="password" class="form-control mb-3" placeholder="কমপক্ষে ৬ অক্ষর"><button class="btn btn-primary w-100">লগইন করুন</button></form>
<p class="mt-3">অ্যাকাউন্ট নেই? <a href="register.html" style="color:var(--maroon);font-weight:700">রেজিস্টার করুন</a></p></div>
<div class="filter-box mt-3" id="loggedInBox" style="display:none"><h2 style="font-size:1.2rem">আপনি লগইন করেছেন</h2><p><span id="liEmail"></span></p><div class="d-flex gap-2"><a class="btn btn-primary btn-sm" href="track-order.html">আমার অর্ডার দেখুন</a><button class="btn btn-outline btn-sm" onclick="SG_logout()">লগআউট</button></div></div>
<div id="myOrdersBox" class="mt-3" style="display:none"></div></div></section>


"""
page('login.html','লগইন','সিগনোরা শপে লগইন করুন।', login_body, '<script src="assets/js/account.js"></script>')
reg_body = """

<section class="section"><div class="container" style="max-width:480px"><div class="filter-box"><h1 style="font-size:1.5rem">রেজিস্টার করুন</h1><p style="color:var(--muted)">নতুন অ্যাকাউন্ট খুলুন — আপনার অর্ডারের ইতিহাস সংরক্ষিত থাকবে।</p>
<form onsubmit="realRegister(event)"><label class="form-label">পূর্ণ নাম</label><input id="rName" class="form-control mb-3" placeholder="আপনার নাম"><label class="form-label">ইমেইল</label><input id="rEmail" type="email" class="form-control mb-3" placeholder="you@example.com"><label class="form-label">পাসওয়ার্ড</label><input id="rPass" type="password" class="form-control mb-3" placeholder="কমপক্ষে ৬ অক্ষর"><button class="btn btn-primary w-100">অ্যাকাউন্ট তৈরি করুন</button></form>
<p class="mt-3">ইতিমধ্যে অ্যাকাউন্ট আছে? <a href="login.html" style="color:var(--maroon);font-weight:700">লগইন করুন</a></p></div></div></section>


"""
page('register.html','রেজিস্টার','সিগনোরা শপে নতুন অ্যাকাউন্ট খুলুন।', reg_body, '<script src="assets/js/account.js"></script>')

# INFO pages
def info_page(name,title,desc,body): page(name,title,desc,f'<section class="page-hero"><div class="container"><h1>{title}</h1></div></section><section class="section"><div class="container" style="max-width:820px"><div class="filter-box">{body}</div></div></section>')
info_page('about.html','আমাদের সম্পর্কে','সিগনোরা শপের গল্প ও মূল্যবোধ।','<img src="assets/images/logo-signora.jpg" class="img-fluid rounded-4 mb-3" style="max-width:420px;width:100%" alt="সিগনোরা শপ — SIGNORA SHOP লোগো"><p>সিগনোরা শপ একটি প্রিমিয়াম প্রসাধনী ব্র্যান্ড — আমাদের লক্ষ্য মানসম্মত পণ্য, স্বচ্ছ তথ্য এবং সহজ অনলাইন কেনাকাটা।</p><h3>আমাদের লক্ষ্য</h3><p>প্রতিটি গ্রাহকের দৈনন্দিন রূপচর্চা সহজ ও আনন্দময় করা।</p><h3>আমাদের মূল্যবোধ</h3><ul><li>মানসম্মত পণ্য বাছাই</li><li>গ্রাহককে প্রথমে রাখা</li><li>স্বচ্ছ দাম ও ডেলিভারি তথ্য</li><li>সহজ রিটার্ন প্রক্রিয়া</li></ul>')
info_page('faq.html','সচরাচর জিজ্ঞাসা','অর্ডার, পেমেন্ট ও ডেলিভারি সম্পর্কে প্রশ্নোত্তর।',''.join([f'<div class="faq-item"><button class="faq-q" onclick="this.parentElement.classList.toggle(\'open\')">{q}<span><i class=\"fa-solid fa-plus\"></i></span></button><div class="faq-a">{a}</div></div>' for q,a in [('কীভাবে অর্ডার করবেন?','পণ্য বেছে কার্টে যোগ করুন, তারপর চেকআউটে নাম, মোবাইল ও ঠিকানা দিয়ে অর্ডার সম্পন্ন করুন।'),('কীভাবে পেমেন্ট করবেন?','শুধু ক্যাশ অন ডেলিভারি — পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।'),('ডেলিভারি কত দিনে হবে?','ঢাকার ভিতরে সাধারণত ১–২ দিন, ঢাকার বাইরে ২–৪ দিন।'),('অর্ডার বাতিল করা যাবে কি?','পণ্য পাঠানোর আগে অর্ডার বাতিলের অনুরোধ করা যায় — যোগাযোগ পাতা থেকে জানান।'),('রিটার্ন পলিসি কী?','ভুল বা ক্ষতিগ্রস্ত পণ্য পেলে ডেলিভারির ৭ দিনের মধ্যে জানান (বিস্তারিত: ডেলিভারি ও রিটার্ন পাতা)।'),('পণ্য ব্যবহারের নিয়ম কী?','প্রতিটি পণ্যের পাতায় ব্যবহারবিধি দেওয়া আছে; প্যাকেজিংয়ের নির্দেশনা অনুসরণ করুন।')]]))
info_page('shipping-return.html','ডেলিভারি ও রিটার্ন','ডেলিভারি চার্জ, সময় ও রিটার্ন নীতি।','<h3>ডেলিভারি চার্জ</h3><p>ঢাকার ভিতরে ৳৬০, ঢাকার বাইরে ৳১২০। ২০০০ টাকার বেশি অর্ডারে ফ্রি ডেলিভারি।</p><h3>ডেলিভারির সময়</h3><p>ঢাকার ভিতরে ১–২ দিন, ঢাকার বাইরে ২–৪ দিন।</p><h3>রিটার্ন</h3><p>ভুল বা ক্ষতিগ্রস্ত পণ্য পেলে ৭ দিনের মধ্যে যোগাযোগ করুন। খোলা বা ব্যবহৃত পণ্য রিটার্ন নেওয়া হয় না।</p>')
info_page('privacy-policy.html','গোপনীয়তা নীতি','আপনার তথ্য কীভাবে ব্যবহৃত হয়।','<p>আপনার অর্ডারের তথ্য (নাম, মোবাইল, ঠিকানা) অর্ডার প্রক্রিয়াকরণের জন্য আমাদের সার্ভারে পাঠানো হয়। কার্ট ও পছন্দের তালিকা আপনার ব্রাউজারের localStorage-এ সংরক্ষিত হয়।</p><p>আপনার তথ্য তৃতীয় পক্ষের কাছে বিক্রি করা হয় না।</p>')
info_page('terms-conditions.html','শর্তাবলি','সিগনোরা ব্যবহারের শর্তাবলি।','<p>এই সাইটে দেখানো দাম ও স্টক সার্ভার থেকে যাচাই করা হয়।</p><p>পেমেন্ট শুধু ক্যাশ অন ডেলিভারি — পণ্য হাতে পাওয়ার পর ডেলিভারি কর্মীকে টাকা পরিশোধ করুন। অর্ডার, পেমেন্ট ও ডেলিভারি সংক্রান্ত চূড়ান্ত শর্ত সিগনোরা শপের নীতিমালা অনুযায়ী নির্ধারিত হবে।</p>')
info_page('404.html','পাতা পাওয়া যায়নি','দুঃখিত, পাতাটি পাওয়া যায়নি।','<div class="text-center"><h2 style="font-size:3rem">৪০৪</h2><p>দুঃখিত, আপনি যে পাতাটি খুঁজছেন তা পাওয়া যায়নি।</p><a class="btn btn-primary" href="index.html">হোমে ফিরে যান</a> <a class="btn btn-outline" href="shop.html">শপ দেখুন</a></div>')

contact_body = """
<section class="page-hero"><div class="container"><h1>যোগাযোগ করুন</h1><p style="color:var(--muted)">আমরা সাহায্য করতে প্রস্তুত — সকাল ৯টা থেকে রাত ৯টা।</p></div></section>
<section class="section"><div class="container"><div class="row g-4"><div class="col-lg-5"><div class="filter-box"><h3>যোগাযোগের তথ্য</h3><p><i class="fa-solid fa-phone"></i> <span id="ctPhone">০১৭০০-০০০০০০</span><br><i class="fa-solid fa-envelope"></i> hello@signora.com.bd<br><i class="fa-solid fa-location-dot"></i> ঢাকা, বাংলাদেশ<br><i class="fa-regular fa-clock"></i> সকাল ৯টা — রাত ৯টা (প্রতিদিন)</p><p style="color:var(--muted)">ফেসবুক / ইনস্টাগ্রাম লিংক config.js-এ বদলানো যায়।</p></div></div>
<div class="col-lg-7"><div class="filter-box"><h3>বার্তা পাঠান</h3><form onsubmit="contactSubmit(event)"><div class="row"><div class="col-md-6 mb-3"><label class="form-label">নাম *</label><input id="cName" class="form-control"></div><div class="col-md-6 mb-3"><label class="form-label">মোবাইল *</label><input id="cMob" class="form-control" placeholder="০১XXXXXXXXX"></div></div><div class="mb-3"><label class="form-label">ইমেইল</label><input id="cEmail" type="email" class="form-control"></div><div class="mb-3"><label class="form-label">বিষয়</label><input id="cSub" class="form-control" placeholder="যেমন: অর্ডার সম্পর্কে জানতে চাই"></div><div class="mb-3"><label class="form-label">বার্তা *</label><textarea id="cMsg" class="form-control" rows="4"></textarea></div><button class="btn btn-primary">বার্তা পাঠান</button><p id="cNote" class="mt-2" style="color:var(--muted)"></p></form></div></div></div></div></section>
<script>function contactSubmit(e){e.preventDefault();var f=e.target;var n=document.getElementById('cName').value.trim(),m=document.getElementById('cMob').value.trim(),em=document.getElementById('cEmail').value.trim(),s=document.getElementById('cSub').value.trim(),t=document.getElementById('cMsg').value.trim();if(!n||!m||!t){toast('নাম, মোবাইল ও বার্তা লিখুন');return;}var msg=(s?s+' — ':'')+t;if(!window.SG_API){document.getElementById('cNote').textContent='সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।';return;}var payload={name:n,mobile:m,message:msg};if(em)payload.email=em;SG_API.ready.then(function(ok){if(!ok){document.getElementById('cNote').textContent='সার্ভারের সাথে সংযোগ নেই — পরে আবার চেষ্টা করুন।';return null;}return SG_API.sendContact(payload);}).then(function(res){if(!res)return;document.getElementById('cNote').textContent='ধন্যবাদ! আপনার বার্তা পাঠানো হয়েছে — আমরা শীঘ্রই যোগাযোগ করব।';toast('বার্তা পাঠানো হয়েছে');f.reset();}).catch(function(err){document.getElementById('cNote').textContent=(err&&err.message)||'বার্তা পাঠানো যায়নি — আবার চেষ্টা করুন।';});}</script>
"""
page('contact.html','যোগাযোগ','সিগনোরা শপের সাথে যোগাযোগ করুন।', contact_body)

blog_body = f"""
<section class="page-hero"><div class="container"><h1>বিউটি ব্লগ</h1></div></section>
<section class="section"><div class="container"><div class="row g-4" id="blogGrid">
{blog_card(1,'শীতকালে ত্বকের যত্নের সহজ রুটিন','৭ ডিসেম্বর, ২০২৬','shitkale-toker-jotno')}
{blog_card(4,'ভিটামিন সি সিরাম ব্যবহারের সঠিক নিয়ম','৫ ডিসেম্বর, ২০২৬','vitamin-c-serum-niyom')}
{blog_card(7,'প্রতিদিনের মেকআপে যে ভুলগুলো এড়াবেন','২ ডিসেম্বর, ২০২৬','makeup-bhul-eraben')}
{blog_card(10,'সানস্ক্রিন কেন প্রতিদিন দরকার?','২৮ নভেম্বর, ২০২৬','sunscreen-protidin')}
{blog_card(13,'চুলের যত্নে হেয়ার অয়েলের ব্যবহার','২৫ নভেম্বর, ২০২৬','hair-oil-bebohar')}
{blog_card(16,'তৈলাক্ত ত্বকের জন্য সঠিক ময়েশ্চারাইজার','২০ নভেম্বর, ২০২৬','toilakto-toker-moisturizer')}
</div></div></section>
<script>document.addEventListener('DOMContentLoaded',function(){{ if(!window.SG_API) return; SG_API.ready.then(function(ok){{ if(!ok) return null; return SG_API.getBlogPosts(); }}).then(function(res){{ if(!res||!res.data||!res.data.length) return; var g=document.getElementById('blogGrid'); if(!g) return; g.innerHTML=res.data.map(function(p){{ return SG_API.blogCardHTML(p); }}).join(''); }}).catch(function(){{}}); }});</script>
"""
page('blog.html','বিউটি ব্লগ','ত্বকের যত্ন, মেকআপ ও বিউটি টিপস।', blog_body)
blog_details_body = """
<section class="page-hero"><div class="container"><h1 id="bdTitle">শীতকালে ত্বকের যত্নের সহজ রুটিন</h1><p id="bdMeta" style="color:var(--muted)">৭ ডিসেম্বর, ২০২৬</p></div></section>
<section class="section"><div class="container" style="max-width:820px"><div class="filter-box" id="bdBody">
<p>শীতকালে বাতাস শুষ্ক থাকে, তাই ত্বক সহজে আর্দ্রতা হারায়। সকালে হালকা ফেসওয়াশ, তারপর টোনার ও ময়েশ্চারাইজার ব্যবহার করুন; বাইরে গেলে সানস্ক্রিন লাগান।</p><p>রাতে পরিষ্কার ত্বকে ময়েশ্চারাইজার লাগিয়ে ঘুমান। পর্যাপ্ত পানি পান করুন।</p><p style="color:var(--muted)">এটি সাধারণ যত্নের পরামর্শ, চিকিৎসা পরামর্শ নয়।</p><a class="btn btn-outline" href="blog.html"><i class="fa-solid fa-arrow-left"></i> সব ব্লগ দেখুন</a>
</div></div></section>
<script>document.addEventListener('DOMContentLoaded',function(){
  function esc(s){ return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
  var m = location.search.match(/[?&]slug=([^&]+)/);
  if(!m || !window.SG_API) return;
  var slug = decodeURIComponent(m[1]);
  SG_API.ready.then(function(ok){
    if(!ok) return null;
    return SG_API.getBlogPostBySlug(slug);
  }).then(function(res){
    if(!res || !res.data || !res.data.length) return;
    var p = res.data[0];
    var t = document.getElementById('bdTitle'); if(t && p.title) t.textContent = p.title;
    var meta = document.getElementById('bdMeta');
    if(meta) meta.textContent = SG_API.blogDate(p) + (p.author ? ' • ' + p.author : '') + (p.category ? ' • ' + p.category : '');
    var body = document.getElementById('bdBody'); if(!body) return;
    var html = '';
    if(p.featuredImage) html += '<p><img src="' + esc(SG_API.blogImg(p)) + '" alt="' + esc(p.title || '') + '" class="img-fluid rounded-4 mb-3"></p>';
    if(p.summary) html += '<p class="lead">' + esc(p.summary) + '</p>';
    html += SG_API.richtextToHTML(p.content);
    html += '<p style="color:var(--muted)">এটি সাধারণ যত্নের পরামর্শ, চিকিৎসা পরামর্শ নয়।</p>';
    html += '<a class="btn btn-outline" href="blog.html"><i class="fa-solid fa-arrow-left"></i> সব ব্লগ দেখুন</a>';
    body.innerHTML = html;
    document.title = (p.seoTitle || p.title || 'ব্লগ') + ' | সিগনোরা শপ — SIGNORA SHOP';
  }).catch(function(){});
});</script>
"""
page('blog-details.html','ব্লগ | সিগনোরা শপ — SIGNORA SHOP','সিগনোরা শপ বিউটি ব্লগ — ত্বকের যত্ন, মেকআপ ও বিউটি টিপস।', blog_details_body)

# README
README = """# সিগনোরা শপ (SIGNORA SHOP) — প্রিমিয়াম প্রসাধনী ই-কমার্স (ফ্রন্টএন্ড + লোকাল Strapi ব্যাকএন্ড)

বাংলাদেশ-ভিত্তিক প্রিমিয়াম প্রসাধনী অনলাইন শপ। সব কাস্টমার-মুখী লেখা বাংলায়।
ফ্রন্টএন্ড স্ট্যাটিক (HTML/CSS/JS/jQuery); অর্ডার, পণ্য, কুপন, রিভিউ, নিউজলেটার,
যোগাযোগ ও অ্যাকাউন্ট চলে লোকাল Strapi 5 ব্যাকএন্ডে (~/workspace/signora-backend/)।

## চালানো (দুটো সার্ভারই লাগবে)
```bash
# ১) ব্যাকএন্ড — Strapi, http://127.0.0.1:1337 (আগে থেকে চলছে; থামাবেন না)
# ২) ফ্রন্টএন্ড — এই ফোল্ডার থেকে, পোর্ট 8000-ই ব্যবহার করুন (CORS শুধু 8000-কে অনুমতি দেয়)
cd signora-shop
python3 -m http.server 8000
# তারপর ব্রাউজারে: http://127.0.0.1:8000/
```
`file://` দিয়ে খুললে API কাজ করবে না (CORS) — তখন শুধু ডেমো ডেটায় ব্রাউজ করা যাবে।

## কীভাবে কাজ করে
- `assets/js/api.js` — Strapi API ক্লায়েন্ট (base http://127.0.0.1:1337/api, ৮ সেকেন্ড টাইমআউট)।
  পাতা লোডে পণ্য (৩৬), ক্যাটাগরি (১১) ও সাইট সেটিং (ডেলিভারি চার্জ, অ্যানাউন্সমেন্ট)
  API থেকে এনে `window.SG_PRODUCTS` / `window.SG_CATEGORIES` / `SIGNORA_CONFIG`-এ বসায়।
  পণ্যের ছবি Strapi আপলোড (`/uploads/...`) থেকে আসে, না থাকলে Unsplash ফলব্যাক।
- সার্ভার না পেলে: উপরে লাল ব্যানার দেখায় ("সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না — দাম ও স্টক
  যাচাই করা হয়নি"), লোকাল `products.js` ডেটায় শুধু ব্রাউজ করা যায়, চেকআউট বন্ধ থাকে।
- দাম/স্টক/ছাড়/মোট — সব হিসাব সার্ভারের; ব্রাউজার থেকে আসা হিসাবে অর্ডার হয় না।
- পেমেন্ট শুধু ক্যাশ অন ডেলিভারি (COD)। অর্ডার সফল হলে দেখায়: "পণ্য হাতে পাওয়ার পর
  ডেলিভারি কর্মীকে টাকা পরিশোধ করুন।"
- কুপন সার্ভার থেকে যাচাই করা হয় (`POST /api/coupons/validate`); SIGNORA10/WELCOME50/RUPMAYA20
  ব্যাকএন্ডে INACTIVE, তাই যাচাইয়ে বাতিল হয়।
- অর্ডার `POST /api/orders` (idempotency key সহ — একই চেকআউট দুবার পাঠালে একই অর্ডার ফেরত আসে)।
  ট্র্যাকিং `GET /api/orders/track` (অর্ডার নম্বর + মোবাইল), বাতিল `POST /api/orders/:n/cancel`।
- রিভিউ `POST /api/reviews` — মডারেশন-পরবর্তী (অনুমোদিত মতামতই দেখায়)।
- লগইন/রেজিস্টার আসল Strapi auth (`/api/auth/local`); JWT `sg_token`-এ থাকে; "আমার অর্ডার"
  `GET /api/orders/mine` থেকে আসে। ডেমো লগইন (demo@signora.com.bd/demo1234) আর কাজ করে না।
- ব্লগ: হোম ও ব্লগ পাতা Strapi-র `GET /api/blog-posts` থেকে পোস্ট দেখায়; API খালি/বন্ধ থাকলে হার্ডকোড করা কার্ডগুলো ফলব্যাক হিসেবে থাকে। ব্লগ-বিস্তারিত পাতা `?slug=` দিয়ে Strapi থেকে পোস্ট পড়ে।

## পাতা (২৬টি)
index, shop, category (?cat=), skincare, makeup, haircare, bodycare, perfume,
product (?id=), cart, checkout, order-success, wishlist, search (?q=),
login, register, track-order, about, contact, faq,
shipping-return, privacy-policy, terms-conditions, blog, blog-details, 404

## যা কাজ করে
- কার্ট যোগ/মুছুন/পরিমাণ বদল, মিনি-কার্ট ড্রয়ার, localStorage-এ সংরক্ষণ
- পছন্দের তালিকা (localStorage), কুইক ভিউ মোডাল, প্রোডাক্ট গ্যালারি + লাইটবক্স
- ভ্যারিয়েন্ট (শেড/সাইজ) নির্বাচন — ভ্যারিয়েন্টের দাম/স্টক সার্ভারের; স্টক শেষ হলে যোগ করা যায় না
- সার্চ + অটোকমপ্লিট, ফিল্টার (ক্যাটাগরি/ব্র্যান্ড/ত্বকের ধরন/সমস্যা/দাম/রেটিং/স্টক/ছাড়), সাজানো, Load More
- কুপন (সার্ভার-যাচাই), ডেলিভারি হিসাব (ঢাকা ৳৬০ / বাইরে ৳১২০ / ৳২০০০+ ফ্রি), চেকআউট ভ্যালিডেশন
- আসল অর্ডার তৈরি (SG-YYYYMMDD-XXXX), অর্ডার সাকসেস, ট্র্যাকিং (আসল স্ট্যাটাস + ইতিহাস), অর্ডার বাতিল
- আসল লগইন/রেজিস্টার, আমার অর্ডার, সম্প্রতি দেখা পণ্য, মতামত জমা (মডারেশন-পরবর্তী),
  FAQ অ্যাকর্ডিয়ন, নিউজলেটার, টোস্ট, ব্যাক-টু-টপ, মোবাইল ড্রয়ার, মেগা মেনু
- লোগো: আসল সিগনোরা লোগো (assets/images/logo-signora.jpg — ফুটার/অ্যাবাউট, logo-header.jpg — হেডার); আইকন সব Font Awesome 6; শিরোনামে Noto Serif Bengali, বডিতে Hind Siliguri

## ব্র্যান্ড / দাম / যোগাযোগ বদলাতে
- সার্ভার চালু থাকলে দাম/স্টক/ডেলিভারি চার্জ Strapi অ্যাডমিন থেকে বদলান — ফ্রন্টএন্ড নিজে থেকে তুলে নেবে।
- `assets/js/config.js` — ব্র্যান্ড নাম, রঙ, যোগাযোগ (ফলব্যাক মান); `assets/js/products.js` — ৩৬টি পণ্যের
  লোকাল ফলব্যাক ডেটা (সার্ভার ডাউন থাকলে শুধু ব্রাউজের জন্য)।
- ছবি: Strapi আপলোড + Unsplash CDN ফলব্যাক; কোনো ছবি না খুললে স্বয়ংক্রিয় ফলব্যাক ছবি দেখায়।

## সীমাবদ্ধতা (জেনে রাখুন)
- লোকাল-মাত্র: ব্যাকএন্ড 127.0.0.1:1337-এ চলে; এই ফ্রন্টএন্ড কোথাও ডেপ্লয় করা হয়নি।
- পেমেন্ট শুধু COD — বিকাশ/নগদ/রকেট/কার্ড নেই।
- রেটিং: ব্যাকএন্ডে রেটিং null — পণ্যের কার্ডে "মতামত নেই" দেখায়; অনুমোদিত রিভিউ থাকলে তবেই মতামত দেখায়।
- ব্লগ পোস্ট Strapi-তে থাকে — নতুন পোস্ট অ্যাডমিন প্যানেল থেকে যোগ করুন (বা `scripts/seed-blog.js` দিয়ে শুরুর ৬টি পোস্ট বসান)।
- সিড ডেটার অসঙ্গতি (ব্যাকএন্ডের দিকে): p11 (ওয়াটারপ্রুফ আইলাইনার) ও p33 (ময়েশ্চারাইজার — জেল)-এর
  পণ্য-স্টক 0 কিন্তু ভ্যারিয়েন্ট-স্টক ৫০; অর্ডার এন্ডপয়েন্ট ভ্যারিয়েন্ট থাকলে শুধু ভ্যারিয়েন্ট-স্টকই
  যাচাই করে। ফ্রন্টএন্ড পণ্য-স্টক 0 হলে "স্টক শেষ" দেখায় (আগের ক্যাটালগের মতো)।

## পরীক্ষার ফলাফল (২০২৬-১২-০৮, jsdom-এ আসল ফ্রন্টএন্ড JS চালিয়ে + curl)
- সব JS ফাইল `node --check` পাস (১০টি ফাইল)।
- লোকাল সার্ভারে (8000) মূল পাতাগুলো HTTP 200; কোনো পাতায় বিকাশ/নগদ/রকেট/ডেমো-অর্ডার কোড নেই।
- API লোড: ৩৬ পণ্য, ১১ ক্যাটাগরি, ডেলিভারি ৬০/১২০/২০০০ (সাইট সেটিং থেকে); ছবি Strapi `/uploads/` থেকে।
- আসল অর্ডার (ফ্রন্টএন্ডের `submitOrder` দিয়ে): SG-20261207-0012 — ভিটামিন সি সিরাম (সাইজ: ৫০ মি.লি.) ৳৮৯০
  + ম্যাট লিপস্টিক (শেড: ন্যাচারাল) ৳৫২০ = সাবটোটাল ৳১,৪১০ + ডেলিভারি ৳৬০ = মোট ৳১,৪৭০, COD।
  p2 ভ্যারিয়েন্ট স্টক ৫০ → ৪৯; বাতিলের পর আবার ৫০। ভুল মোবাইলে ট্র্যাক → 404 "অর্ডার পাওয়া যায়নি।"
- কুপন SIGNORA10 যাচাইয়ে বাতিল ("কুপনটি বন্ধ আছে।")। নিউজলেটার সাবস্ক্রাইব, যোগাযোগ বার্তা (201),
  রিভিউ জমা (isApproved:false — অনুমোদিত তালিকায় দেখায় না) — সব API দিয়ে যাচাই।
- রেজিস্টার/লগইন (frontend-test-20261208@example.com) ও `/api/orders/mine` (০টি) যাচাই; ভুল পাসওয়ার্ডে 400।
- অফলাইন মোড (ব্যাকএন্ডের পোর্ট বদলে পরীক্ষা): লাল ব্যানার দেখায়, ফলব্যাক ৩৬ পণ্যে ব্রাউজ চলে,
  চেকআউট বোতাম নিষ্ক্রিয় + "সার্ভারের সাথে সংযোগ পাওয়া যাচ্ছে না" বার্তা — ডেমো অর্ডার তৈরি হয় না।
- পণ্য পাতা: নাম/দাম/ছাড়, "মতামত নেই", ভ্যারিয়েন্ট নির্বাচনে দাম/স্টক আপডেট; p11/p33 "স্টক শেষ"।
  শপ: ৩৬টি পণ্য; হোম: সেরা বিক্রিত ৮, ক্যাটাগরি ১১, ছাড় ৮।
- লাইভ-ব্রাউজার ক্লিক-থ্রু হয়নি (এই এজেন্টের ব্রাউজার নেই) — হেমালের ব্রাউজারে যাচাই বাকি:
  আসল চেকআউট → অর্ডার → ট্র্যাকিং, মোবাইল ৩৯০px ভিউ, বটম ন্যাভিগেশন।

## ডিজাইন রেফারেন্স
Unimart Cosmetics Beauty Three ডেমোর ভিজ্যুয়াল হায়ারার্কি (মেগা মেনু, প্রোডাক্ট কার্ড, গ্যালারি, কার্ট/চেকআউট) থেকে অনুপ্রাণিত; কোড ও অ্যাসেট সম্পূর্ণ মৌলিক।
"""
w('README.md', README)
print("pages done")
