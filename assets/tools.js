// Clothing size converter and try-on photo checklist (no data leaves the browser).
(function () {
  var s = document.querySelector('[data-sizes]');
  if (s) {
    var D = JSON.parse(s.querySelector('.sz-data').textContent);
    var cat = s.querySelector('[data-cat]'), sys = s.querySelector('[data-sys]'), size = s.querySelector('[data-size]'), so = s.querySelector('[data-out]');
    function fill(sel, items) { sel.innerHTML = ''; items.forEach(function (v, i) { var o = document.createElement('option'); o.value = i; o.textContent = v; sel.appendChild(o); }); }
    function setCat() {
      var d = D[cat.value]; fill(sys, d.cols); setSys();
      s.querySelectorAll('[data-tbl]').forEach(function (t) { t.hidden = t.dataset.tbl !== cat.value; });
    }
    function setSys() { var d = D[cat.value], c = +sys.value; fill(size, d.rows.map(function (r) { return r[c]; })); size.selectedIndex = Math.min(3, d.rows.length - 1); show(); }
    function show() {
      var d = D[cat.value], r = d.rows[+size.value], c = +sys.value;
      so.innerHTML = d.cols.map(function (h, i) { return '<div class="' + (i === c ? 'on' : '') + '"><span>' + h + '</span><b>' + r[i] + '</b></div>'; }).join('');
      s.querySelectorAll('[data-tbl="' + cat.value + '"] tbody tr').forEach(function (tr, i) { tr.classList.toggle('hl', i === +size.value); });
    }
    cat.addEventListener('change', setCat); sys.addEventListener('change', setSys); size.addEventListener('change', show);
    setCat();
  }
  var k = document.querySelector('[data-check]');
  if (k) {
    var d = JSON.parse(k.querySelector('.chk-data').textContent), out = k.querySelector('[data-out]');
    var esc = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    k.querySelector('[data-go]').addEventListener('click', function () {
      var score = 0, miss = [];
      Object.keys(d.tips).forEach(function (q) {
        var r = k.querySelector('input[name="' + q + '"]:checked');
        if (r && r.value === '1') score++; else miss.push(d.tips[q]);
      });
      var lv = d.levels.filter(function (l) { return score >= l[0]; })[0];
      out.hidden = false;
      out.innerHTML = '<div>' + esc(d.result) + '</div><div class="score">' + score + '/' + d.n + '</div><div class="lvl" style="margin-top:6px">' +
        esc(lv[1]) + '</div><p style="margin-top:6px">' + esc(lv[2]) + '</p>' +
        (miss.length ? '<ul>' + miss.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>' : '');
      out.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  }
})();
