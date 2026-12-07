
/* Demo account */
function demoLogin(e){ e.preventDefault(); var em=document.getElementById('lEmail').value.trim(), pw=document.getElementById('lPass').value; if(!em.includes('@')||pw.length<4){ toast('সঠিক ইমেইল ও পাসওয়ার্ড দিন'); return; } SG.user={name:em.split('@')[0], email:em}; toast('স্বাগতম! লগইন সম্পন্ন হয়েছে (ডেমো)'); location.href='index.html'; }
function demoRegister(e){ e.preventDefault(); var n=document.getElementById('rName').value.trim(), em=document.getElementById('rEmail').value.trim(), pw=document.getElementById('rPass').value; if(n.length<3||!em.includes('@')||pw.length<4){ toast('সব ঘর সঠিকভাবে পূরণ করুন'); return; } SG.user={name:n, email:em}; toast('অ্যাকাউন্ট তৈরি হয়েছে (ডেমো)'); location.href='index.html'; }
document.addEventListener('DOMContentLoaded', function(){});
