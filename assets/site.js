/* 遷居 HK2UK Property — concept by UX CIRCLES */
(function(){
  var zh = document.documentElement.lang.indexOf('zh') === 0;
  var T = zh ? {
    gbp: '£', bands: '稅階', rate: '稅率', tax: '稅款',
    eff: function(p){ return '實際稅率 ' + p + '%'; },
    ftbOver: '樓價超過 £500,000，首次置業寬減不適用，已按一般稅率計算。',
    ftbNote: '首次置業：你及共同買家從未在香港或世界任何地方擁有過住宅物業。',
    extraNote: '仍持有香港（或任何地方）的住宅？英國計算附加稅時，全球物業都計算在內，所以每個稅階要加 5%。如屬更換主要住所，之後賣出舊居可能可以申請退回，請向律師確認。',
    nonres: '非英國居民附加 2%：購買前 12 個月內在英國少於 183 日，一般適用。',
    empty: '輸入樓價就會即時計算',
    wa: 'WhatsApp 發送', mail: '電郵發送',
    need: '請填寫', badPhone: '請輸入電話或 WhatsApp 號碼',
    msgHead: '你好，我喺遷居網站查詢：',
    f: {name:'姓名', contact:'電話／WhatsApp', email:'電郵', service:'服務', area:'地區／預算', msg:'內容'}
  } : {
    gbp: '£', bands: 'Band', rate: 'Rate', tax: 'Tax',
    eff: function(p){ return 'Effective rate ' + p + '%'; },
    ftbOver: 'Over £500,000 the first-time buyer relief does not apply, so standard rates are used.',
    ftbNote: 'First-time buyer: nobody buying with you has ever owned a home anywhere in the world, Hong Kong included.',
    extraNote: 'Still own a flat in Hong Kong (or anywhere)? Homes abroad count, so 5% is added to every band. If you are replacing your main home you may be able to claim it back; ask your solicitor.',
    nonres: 'Non-UK resident surcharge of 2%: usually applies if you spent fewer than 183 days in the UK in the 12 months before buying.',
    empty: 'Enter a price to see the estimate',
    wa: 'Send on WhatsApp', mail: 'Send by email',
    need: 'Please fill in', badPhone: 'Please enter a phone or WhatsApp number',
    msgHead: 'Hello, I am enquiring via the HK2UK Property website:',
    f: {name:'Name', contact:'Phone / WhatsApp', email:'Email', service:'Service', area:'Area / budget', msg:'Message'}
  };

  /* ---------- header shadow ---------- */
  var hdr = document.querySelector('.hdr');
  function onScroll(){ if(hdr) hdr.classList.toggle('scrolled', window.scrollY > 40); }
  window.addEventListener('scroll', onScroll, {passive:true}); onScroll();

  /* ---------- menu ---------- */
  var btn = document.querySelector('.menu-btn');
  if (btn) {
    btn.addEventListener('click', function(){
      var dr = document.getElementById('drawer');
      if (dr && hdr) dr.style.top = Math.max(0, hdr.getBoundingClientRect().bottom) + 'px';
      var open = document.body.classList.toggle('menu-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.drawer a').forEach(function(a){
      a.addEventListener('click', function(){ document.body.classList.remove('menu-open'); btn.setAttribute('aria-expanded','false'); });
    });
    document.addEventListener('keydown', function(e){ if(e.key === 'Escape'){ document.body.classList.remove('menu-open'); btn.setAttribute('aria-expanded','false'); }});
  }

  /* ---------- HK / UK clocks ---------- */
  function hm(tz){
    try { return new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:tz}).format(new Date()); }
    catch(e){ return '--:--'; }
  }
  function tickClock(){
    document.querySelectorAll('[data-tz]').forEach(function(el){ el.textContent = hm(el.getAttribute('data-tz')); });
  }
  tickClock(); setInterval(tickClock, 15000);

  /* ---------- running timecode (25 fps) ---------- */
  var tcEls = document.querySelectorAll('[data-timecode]');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (tcEls.length) {
    var t0 = performance.now() - 6*60*1000 - 44*1000; /* starts at 00:06:44, the length of their first tour */
    var pad = function(n){ return (n < 10 ? '0' : '') + n; };
    var draw = function(){
      var ms = performance.now() - t0, f = Math.floor(ms/40) % 25, s = Math.floor(ms/1000);
      var txt = pad(Math.floor(s/3600)) + ':' + pad(Math.floor(s/60)%60) + ':' + pad(s%60) + ':' + pad(f);
      tcEls.forEach(function(el){ el.textContent = txt; });
    };
    draw();
    if (!reduce) setInterval(draw, 40);
  }

  /* ---------- Stamp Duty estimate (England & NI, rates from 1 April 2025) ---------- */
  var sd = document.getElementById('sdlt');
  if (sd) {
    var price = sd.querySelector('#price'), out = document.getElementById('sdlt-out');
    var fmt = function(n){ return '£' + Math.round(n).toLocaleString('en-GB'); };
    var STD = [[125000,0],[250000,.02],[925000,.05],[1500000,.10],[Infinity,.12]];
    var FTB = [[300000,0],[500000,.05]];
    var calc = function(){
      var p = parseInt(String(price.value).replace(/[^0-9]/g,''), 10) || 0;
      var who = (sd.querySelector('input[name=who]:checked') || {}).value || 'home';
      var nonres = sd.querySelector('#nonres').checked;
      var notes = [];
      var bands = STD;
      if (who === 'ftb') { if (p <= 500000) bands = FTB; else notes.push(T.ftbOver); notes.push(T.ftbNote); }
      var extra = 0;
      if (who === 'extra' && p >= 40000) { extra += .05; notes.push(T.extraNote); }
      if (nonres) { extra += .02; notes.push(T.nonres); }
      var rows = [], total = 0, lo = 0;
      for (var i = 0; i < bands.length; i++) {
        var hi = bands[i][0], r = bands[i][1] + extra;
        if (p > lo) {
          var part = Math.min(p, hi) - lo, tax = part * r;
          total += tax;
          rows.push('<tr><td>' + fmt(lo) + (hi === Infinity ? '+' : ' – ' + fmt(hi)) + '</td><td>' + (Math.round(r*1000)/10) + '%</td><td>' + fmt(tax) + '</td></tr>');
        }
        lo = hi;
      }
      out.querySelector('.total').textContent = p ? fmt(total) : '£0';
      out.querySelector('.eff').textContent = p ? T.eff((total/p*100).toFixed(2)) : T.empty;
      out.querySelector('tbody').innerHTML = rows.join('');
      var c = out.querySelector('.callout');
      c.hidden = !notes.length;
      c.innerHTML = notes.map(function(n){ return '<p>' + n + '</p>'; }).join('');
    };
    price.addEventListener('input', function(){
      var digits = price.value.replace(/[^0-9]/g,'');
      price.value = digits ? parseInt(digits,10).toLocaleString('en-GB') : '';
      calc();
    });
    sd.addEventListener('change', calc);
    sd.addEventListener('submit', function(e){ e.preventDefault(); calc(); });
    sd.querySelectorAll('[data-price]').forEach(function(b){
      b.addEventListener('click', function(){ price.value = parseInt(b.getAttribute('data-price'),10).toLocaleString('en-GB'); calc(); });
    });
    calc();
  }

  /* ---------- enquiry form: opens WhatsApp or email, stores nothing ---------- */
  var form = document.getElementById('enquiry');
  if (form) {
    var send = function(via){
      var ok = true, data = {};
      form.querySelectorAll('[name]').forEach(function(el){ data[el.name] = el.value.trim(); });
      form.querySelectorAll('[data-req]').forEach(function(w){
        var el = w.querySelector('input,select,textarea');
        var bad = !el.value.trim() || (el.name === 'contact' && el.value.replace(/[^0-9]/g,'').length < 7);
        w.classList.toggle('bad', bad);
        if (bad && ok) { el.focus(); }
        if (bad) ok = false;
      });
      if (!ok) return;
      var lines = [T.msgHead, ''];
      ['name','contact','email','service','area','msg'].forEach(function(k){ if (data[k]) lines.push(T.f[k] + ': ' + data[k]); });
      var text = lines.join('\n');
      if (via === 'wa') window.open('https://wa.me/447469720107?text=' + encodeURIComponent(text), '_blank', 'noopener');
      else location.href = 'mailto:info@hk2ukproperty.com?subject=' + encodeURIComponent(zh ? '網站查詢' : 'Website enquiry') + '&body=' + encodeURIComponent(text);
    };
    form.addEventListener('submit', function(e){ e.preventDefault(); send('wa'); });
    var m = form.querySelector('[data-mail]');
    if (m) m.addEventListener('click', function(){ send('mail'); });
    form.querySelectorAll('[data-req] input,[data-req] select').forEach(function(el){
      el.addEventListener('input', function(){ el.closest('[data-req]').classList.remove('bad'); });
    });
  }

  /* ---------- map: load only when near the screen ---------- */
  var mapEl = document.getElementById('map');
  if (mapEl && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(es){
      if (!es.some(function(e){ return e.isIntersecting; })) return;
      io.disconnect();
      var v = mapEl.getAttribute('data-v') || '1';
      var root = mapEl.getAttribute('data-root') || '';
      var css = document.createElement('link'); css.rel = 'stylesheet'; css.href = root + 'assets/vendor/maplibre/maplibre-gl.css'; document.head.appendChild(css);
      var s1 = document.createElement('script'); s1.src = root + 'assets/vendor/maplibre/maplibre-gl.js';
      s1.onload = function(){ var s2 = document.createElement('script'); s2.src = root + 'assets/map.js?v=' + v; document.body.appendChild(s2); };
      document.body.appendChild(s1);
    }, {rootMargin: '600px'});
    io.observe(mapEl);
  }
})();
