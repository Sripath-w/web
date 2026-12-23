/* Sripath Foods. To receive the form directly, paste your form service address (for example Web3Forms or Formspree) below.
   While it is empty, the form opens the visitor's own email app with everything filled in. */
const FORM_ENDPOINT = '';
const EMAIL = 'enquiry@sripathfoods.com';
const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches, fine = matchMedia('(hover:hover) and (pointer:fine)').matches;
const root = document.documentElement; root.classList.add('js');
const vw = () => root.style.setProperty('--vw', root.clientWidth + 'px'); vw(); addEventListener('resize', vw);
const wait = ms => new Promise(r => setTimeout(r, ms));

/* hero: the photos open out once, when they are first seen */
const hero = $('.hero');
if (hero) {
  if (!calm && scrollY < 200) { hero.classList.add('pre'); hero.getBoundingClientRect(); new IntersectionObserver((es, io) => { if (!es.some(e => e.isIntersecting)) return; io.disconnect(); hero.classList.add('land'); hero.classList.remove('pre'); setTimeout(() => hero.classList.remove('land'), 2200); }, { threshold: .25 }).observe($('.hero-s')); }
}

/* 1. Tab pill glide */
function pills(box, onPick) {
  const g = document.createElement('i'); g.className = 'glide'; box.prepend(g); const bs = $$('button', box);
  const move = jump => { const b = $('[aria-checked=true]', box); if (jump) g.style.transition = 'none'; g.style.width = b.offsetWidth + 'px'; g.style.height = b.offsetHeight + 'px'; g.style.transform = `translate(${b.offsetLeft}px,${b.offsetTop}px)`; if (jump) { g.offsetWidth; g.style.transition = ''; } };
  const pick = b => { bs.forEach(x => { const on = x === b; x.setAttribute('aria-checked', on); x.tabIndex = on ? 0 : -1; }); move(); onPick(b.dataset.v); };
  bs.forEach((b, i) => { b.addEventListener('click', () => pick(b)); b.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (d) { e.preventDefault(); const n = bs[(i + d + bs.length) % bs.length]; n.focus(); pick(n); } }); });
  move(true); new ResizeObserver(() => move(true)).observe(box); document.fonts?.ready.then(() => move(true));
}
const on = (name, fn) => { const b = $(`[data-pills=${name}]`); if (b) pills(b, fn); };
$$('.shot').forEach(s => s.addEventListener('click', () => $(`[data-pills=layer] [data-v=${s.dataset.shot}]`).click()));
on('layer', v => { hero.dataset.layer = v; let n = 1; $$('.shot').forEach(s => s.dataset.slot = s.dataset.shot === v ? 0 : n++); $$('.layer-n span').forEach(s => s.hidden = s.dataset.for !== v); });

/* 2. Skeleton handoff: images load on demand, then cross-fade in place */
const seen = new IntersectionObserver(es => es.forEach(async e => {
  if (!e.isIntersecting) return; seen.unobserve(e.target); const im = e.target; const t = performance.now(); im.src = im.dataset.src;
  try { await im.decode(); } catch { } const held = performance.now() - t; if (held > 60 && held < 320) await wait(320 - held); im.closest('.pic').classList.add('ok');
}), { rootMargin: '0px 200px 160px 200px' });
$$('img[data-src]').forEach(i => seen.observe(i));

/* 3. Liquid heart + the sample box it fills */
const KEY = 'sf-samples'; let box = []; try { box = JSON.parse(localStorage.getItem(KEY)) || []; } catch { }
const store = () => { try { localStorage.setItem(KEY, JSON.stringify(box)); } catch { } paint(); };
function paint() {
  $$('[data-save]').forEach(b => { const y = box.includes(b.dataset.save); b.setAttribute('aria-pressed', y); });
  $$('[data-count]').forEach(c => c.textContent = box.length); $$('.box').forEach(b => { b.classList.toggle('full', box.length > 0); b.style.setProperty('--lvl', Math.max(-10, 14 - box.length * 5) + 'px'); b.setAttribute('aria-label', `Sample box, ${box.length} ${box.length === 1 ? 'item' : 'items'}`); });
  const ul = $('[data-box]'); if (ul) { ul.replaceChildren(...box.map(n => { const li = document.createElement('li'), x = document.createElement('button'); li.textContent = n; x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', 'Remove ' + n); x.onclick = () => { box = box.filter(b => b !== n); store(); }; li.append(x); return li; })); $$('[data-empty]').forEach(e => e.hidden = box.length > 0); $('[data-hold]').hidden = !box.length; }
  $$('button[data-add]:not(.chip)').forEach(b => b.textContent = box.includes(b.dataset.add) ? 'In your sample box' : 'Add to sample box');
}
const bump = () => $$('.box').forEach(b => { b.classList.remove('bump'); b.offsetWidth; b.classList.add('bump'); });
document.addEventListener('click', e => {
  const s = e.target.closest('[data-save]'); if (s) { e.preventDefault(); const n = s.dataset.save, has = box.includes(n); box = has ? box.filter(b => b !== n) : [...box, n]; store(); s.classList.remove('pop'); s.offsetWidth; if (!has) { s.classList.add('pop'); bump(); } return; }
  const a = e.target.closest('[data-add]'); if (a && !box.includes(a.dataset.add)) { box.push(a.dataset.add); store(); bump(); }
});
addEventListener('storage', e => { if (e.key === KEY) { box = JSON.parse(e.newValue || '[]'); paint(); } }); paint();

/* 4. Hold to confirm */
const hold = $('[data-hold]');
if (hold) { let t; const down = () => { if (t) return; hold.classList.add('down'); t = setTimeout(() => { up(); box = []; store(); $('#samples').scrollIntoView({ block: 'nearest' }); $('.starter button').focus({ preventScroll: true }); }, 1100); }, up = () => { clearTimeout(t); t = 0; hold.classList.remove('down'); };
  hold.addEventListener('pointerdown', down); ['pointerup', 'pointerleave', 'pointercancel', 'blur'].forEach(n => hold.addEventListener(n, up)); hold.addEventListener('contextmenu', e => e.preventDefault());
  hold.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); down(); } }); hold.addEventListener('keyup', up); }

/* 5. Magnetic button */
if (fine && !calm) $$('.magnet').forEach(b => { let x = 0, y = 0, tx = 0, ty = 0, raf; const s = $('span', b);
  const run = () => { x += (tx - x) * .16; y += (ty - y) * .16; b.style.transform = `translate(${x}px,${y}px)`; s.style.transform = `translate(${x * .35}px,${y * .35}px)`; raf = Math.abs(tx - x) + Math.abs(ty - y) > .1 ? requestAnimationFrame(run) : 0; };
  addEventListener('pointermove', e => { const r = b.getBoundingClientRect(); if (r.bottom < -90 || r.top > innerHeight + 90) return; const dx = e.clientX - (r.left - x + r.width / 2), dy = e.clientY - (r.top - y + r.height / 2); const near = Math.abs(dx) < r.width / 2 + 56 && Math.abs(dy) < r.height / 2 + 56; const nx = near ? dx * .26 : 0, ny = near ? dy * .32 : 0; if (nx === tx && ny === ty) return; tx = nx; ty = ny; raf ||= requestAnimationFrame(run); }, { passive: true }); });

/* 6. Origin aware menu */
$$('[data-menu]').forEach(b => { const m = $('#' + b.getAttribute('aria-controls')); let t;
  const open = () => { clearTimeout(t); m.hidden = false; const r = b.getBoundingClientRect(), q = m.offsetParent.getBoundingClientRect(); m.style.setProperty('--ox', r.left + r.width / 2 - (q.left + m.offsetLeft) + 'px'); m.style.setProperty('--oy', r.bottom - (q.top + m.offsetTop) + 'px'); m.offsetWidth; m.classList.add('in'); b.setAttribute('aria-expanded', true); };
  const shut = () => { m.classList.remove('in'); b.setAttribute('aria-expanded', false); clearTimeout(t); t = setTimeout(() => m.hidden = true, 260); };
  b.addEventListener('click', () => b.getAttribute('aria-expanded') === 'true' ? shut() : open());
  document.addEventListener('click', e => { if (!b.parentElement.contains(e.target)) shut(); }); b.parentElement.addEventListener('keydown', e => { if (e.key === 'Escape') { shut(); b.focus(); } }); b.parentElement.addEventListener('focusout', e => { if (e.relatedTarget && !b.parentElement.contains(e.relatedTarget)) shut(); }); });
const burger = $('.burger'), nav = $('#nav'); const closeNav = () => { burger.setAttribute('aria-expanded', false); nav.classList.remove('open'); };
burger.addEventListener('click', () => { const o = burger.getAttribute('aria-expanded') !== 'true'; burger.setAttribute('aria-expanded', o); nav.classList.toggle('open', o); }); $$('a', nav).forEach(a => a.addEventListener('click', closeNav));
addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { closeNav(); burger.focus(); } });

/* 7. Search expand */
$$('[data-search]').forEach(f => { const b = $('button', f), i = $('input', f), h = $('.hits', f); let cur = -1;
  const open = () => { f.classList.add('open'); b.setAttribute('aria-expanded', true); i.tabIndex = 0; i.focus(); }, shut = () => { f.classList.remove('open'); b.setAttribute('aria-expanded', false); i.tabIndex = -1; i.value = ''; h.hidden = true; };
  b.addEventListener('click', () => { if (f.classList.contains('open')) { shut(); b.focus(); } else { closeNav(); open(); } });
  i.addEventListener('input', () => { const q = i.value.trim().toLowerCase(); cur = -1; if (!q) { h.hidden = true; return; } const w = q.split(/\s+/); const res = (window.SF_INDEX || []).map(x => { const t = x.t.toLowerCase(), a = (t + ' ' + x.s + ' ' + x.k).toLowerCase(); return w.every(p => a.includes(p)) ? [t.startsWith(q) ? 0 : t.includes(q) ? 1 : 2, x] : 0; }).filter(Boolean).sort((a, b) => a[0] - b[0]).slice(0, 8);
    h.replaceChildren(...(res.length ? res.map(([, x]) => { const a = document.createElement('a'), s = document.createElement('small'); a.href = document.body.dataset.base.replace(/^\/$/, '') + x.u; a.textContent = x.t; s.textContent = x.s; a.append(s); return a; }) : [Object.assign(document.createElement('p'), { textContent: 'Nothing found. Try a shorter word, or ask us for it.' })])); h.hidden = false; });
  f.addEventListener('keydown', e => { const as = $$('a', h); if (e.key === 'Escape') { shut(); b.focus(); } else if (/ArrowDown|ArrowUp/.test(e.key) && as.length) { e.preventDefault(); cur = (cur + (e.key === 'ArrowDown' ? 1 : -1) + as.length) % as.length; as.forEach((a, n) => a.classList.toggle('cur', n === cur)); as[cur].scrollIntoView({ block: 'nearest' }); } });
  f.addEventListener('submit', e => { e.preventDefault(); const a = $('a.cur', h) || $('a', h); if (a) a.click(); }); document.addEventListener('click', e => { if (!f.contains(e.target) && f.classList.contains('open')) shut(); }); });

/* casing chain */
const chain = $('[data-chain]');
if (chain) $$('.link', chain).forEach(l => { const set = () => $$('.link', chain).forEach(x => x.classList.toggle('on', x === l)); l.addEventListener('pointerenter', e => e.pointerType === 'mouse' && set()); l.addEventListener('focusin', set); l.addEventListener('click', e => { if (!e.target.closest('a')) $('a', l).click(); }); });

/* casing finder, with 8. toggle squash */
const fin = $('#finder');
if (fin) { const D = JSON.parse(fin.dataset.finder), C = JSON.parse(fin.dataset.casings), eat = $('[data-eat]', fin), thumb = $('.thumb', fin), an = $('.answer', fin); let k = 0;
  const show = () => { const d = D[k], r = eat.checked ? d.eat : d.peel, c = C[(r || d.peel)[0]];
    $('.answer-n b', an).textContent = r ? r[1] : 'This one is peeled'; $('.answer-n span', an).textContent = r ? c.n : `${d.n}: use ${d.peel[1]}`; $('.answer-w', an).textContent = r ? r[2] : `We do not supply an edible casing for this product. ${d.peel[2]}`;
    const im = $('img', an); if (!im.src.endsWith(c.i.split('/').pop())) { im.src = c.i; } if (!calm) im.animate([{ transform: 'scale(1.14) rotate(5deg)', opacity: .3 }, { transform: 'none', opacity: 1 }], { duration: 480, easing: 'cubic-bezier(.2,.8,.2,1)' });
    $('a', an).href = c.u; $('[data-add]', an).dataset.add = c.n; paint(); };
  on('product', v => { k = +v; show(); });
  eat.addEventListener('change', () => { show(); if (!calm) thumb.animate([{ scale: '1 1' }, { scale: '1.55 .72', offset: .35 }, { scale: '.86 1.12', offset: .7 }, { scale: '1 1' }], { duration: 440, easing: 'ease-out' }); }); }

/* 9. Velocity tilt on the ingredient row */
const strip = $('[data-strip]');
if (strip) { let last = 0, v = 0, raf, drag = null, moved = 0, glide = 0;
  const run = () => { const d = strip.scrollLeft - last; last = strip.scrollLeft; if (!drag && Math.abs(glide) > .4) { strip.scrollLeft -= glide; glide *= .94; } v += (d - v) * .18; const c = Math.max(-1, Math.min(1, v / 34)); strip.style.setProperty('--ty', c * 24 + 'deg'); strip.style.setProperty('--sk', c * -5 + 'deg'); raf = Math.abs(v) > .05 || drag || Math.abs(glide) > .4 ? requestAnimationFrame(run) : (strip.style.setProperty('--ty', '0deg'), strip.style.setProperty('--sk', '0deg'), 0); };
  const go = () => { if (!calm && !raf) raf = requestAnimationFrame(run); };
  strip.addEventListener('scroll', go, { passive: true });
  strip.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse' || e.target.closest('button')) return; drag = { x: e.clientX, s: strip.scrollLeft, l: e.clientX }; glide = 0; moved = 0; });
  addEventListener('pointermove', e => { if (!drag) return; strip.classList.add('drag'); moved = e.clientX - drag.l; drag.l = e.clientX; strip.scrollLeft = drag.s - (e.clientX - drag.x); go(); });
  addEventListener('pointerup', () => { if (drag) { drag = null; glide = calm ? 0 : moved; strip.classList.remove('drag'); go(); } });
  strip.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); strip.scrollBy({ left: d * 300, behavior: calm ? 'auto' : 'smooth' }); } });
  const cat = c => { $$('.tile', strip).forEach(t => t.hidden = t.dataset.cat !== c); strip.scrollLeft = last = 0; }; cat('vegetables'); on('cat', cat); }

/* catalogue filter */
const fil = $('[data-filter]'); if (fil) fil.addEventListener('input', () => { const q = fil.value.trim().toLowerCase(); let any = 0; $$('[data-group]').forEach(g => { let n = 0; $$('.tile,[data-name]', g).forEach(t => { const y = t.textContent.toLowerCase().includes(q); t.hidden = !y; n += y; }); g.hidden = !n; any += n; }); $('[data-none]').hidden = any > 0; });

/* 10. Button to progress */
const form = $('[data-form]');
if (form) { const btn = $('.progress', form), out = $('.form-s', form); const say = t => out.textContent = t;
  const check = i => { const bad = !i.value.trim() ? 'Please fill this in.' : i.type === 'email' && !/^\S+@\S+\.\S+$/.test(i.value) ? 'Enter an email like name@company.com.' : ''; let e = i.parentElement.querySelector('.err'); if (bad && !e) { e = document.createElement('span'); e.className = 'err'; e.id = 'e-' + i.name; i.after(e); } if (e) { e.textContent = bad; if (!bad) e.remove(); } i.setAttribute('aria-invalid', !!bad); bad ? i.setAttribute('aria-describedby', 'e-' + i.name) : i.removeAttribute('aria-describedby'); return !bad; };
  const req = $$('[required]', form); req.forEach(i => i.addEventListener('input', () => i.getAttribute('aria-invalid') === 'true' && check(i)));
  form.addEventListener('submit', async e => { e.preventDefault(); if (form.website.value || btn.classList.contains('run')) return; const bad = req.filter(i => !check(i)); if (bad.length) { bad[0].focus(); return; }
    const v = n => form.elements[n].value.trim(), text = `Name: ${v('name')}\nCompany: ${v('company')}\nEmail: ${v('email')}\nPhone: ${v('phone')}\nSamples: ${box.join(', ') || 'none chosen'}\n\n${v('message')}`; say(''); btn.classList.remove('done'); btn.classList.add('run'); const p = n => btn.style.setProperty('--p', n); p(.08);
    try { if (FORM_ENDPOINT) { await new Promise((ok, no) => { const x = new XMLHttpRequest(); x.open('POST', FORM_ENDPOINT); x.setRequestHeader('Content-Type', 'application/json'); x.setRequestHeader('Accept', 'application/json'); x.timeout = 20000; x.upload.onprogress = a => p(.1 + .6 * a.loaded / (a.total || 1)); x.onload = () => x.status < 300 ? ok() : no(); x.onerror = x.ontimeout = no; x.send(JSON.stringify({ subject: 'Website enquiry from ' + v('company'), name: v('name'), email: v('email'), message: text })); }); p(1); await wait(280); say('Sent. We will reply by email or phone.'); box = []; store(); form.reset(); }
      else { p(.6); await wait(260); p(1); await wait(300); location.href = `mailto:${EMAIL}?subject=${encodeURIComponent('Sample request from ' + v('company'))}&body=${encodeURIComponent(text)}`; say(`Your email app should open with the request filled in. Press send there to finish. If nothing opened, write to ${EMAIL}.`); }
      btn.classList.remove('run'); btn.classList.add('done'); await wait(2200); btn.classList.remove('done'); p(0);
    } catch { btn.classList.remove('run'); p(0); say(`That did not go through. Check your connection and try again, or write to ${EMAIL}.`); } }); }

/* WhatsApp: links carry the sample box; the form button sends what has been typed */
document.addEventListener('click', e => { const a = e.target.closest('a[data-wa]'); if (!a) return; a.dataset.t ||= new URL(a.href).searchParams.get('text'); a.href = a.href.split('?')[0] + '?text=' + encodeURIComponent(a.dataset.t + (box.length ? '\nSamples: ' + box.join(', ') : '')); }, true);
const waf = $('[data-wa-form]'); if (waf) waf.addEventListener('click', () => { const f = waf.form, n = f.elements.name; if (!n.value.trim()) { n.focus(); $('.form-s', f).textContent = 'Add your name first, so we know who is writing.'; return; }
  const l = [['Name', 'name'], ['Company', 'company'], ['Email', 'email'], ['Phone', 'phone']].map(([t, k]) => [t, f.elements[k].value.trim()]).filter(x => x[1]).map(x => x.join(': ')); if (box.length) l.push('Samples: ' + box.join(', ')); const m = f.elements.message.value.trim();
  $('.form-s', f).textContent = 'WhatsApp should open with your message filled in. Press send there to finish.'; window.open(`https://wa.me/${waf.dataset.waForm}?text=` + encodeURIComponent('Hello Sripath Foods.\n' + l.join('\n') + (m ? '\n\n' + m : '')), '_blank', 'noopener'); });

/* article contents: mark the section being read */
const toc = $$('.toc a'); if (toc.length) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) toc.forEach(a => a.classList.toggle('cur', a.hash === '#' + e.target.id)); }), { rootMargin: '-90px 0px -65% 0px' }); $$('.art h2[id]').forEach(h => io.observe(h)); }
