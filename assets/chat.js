/* Sripath Foods chat assistant. It answers only from the site's own facts (assets/chat-data.js, written by src/build.py).
   It runs in the visitor's browser: no outside service, no key, no monthly cost. Shares $, box, store and bump with site.js. */
{
const base = document.body.dataset.base, CK = 'sf-chat', NK = 'sf-note', href = p => /^(\/|https?:|tel:|mailto:)/.test(p) ? p : base + p;
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
const ses = { get: k => { try { return JSON.parse(sessionStorage.getItem(k)); } catch { return null; } }, set: (k, v) => { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch { } } };
let D, log = ses.get(CK) || [], step = null, busy = 0;

/* ---- the button and the window ---- */
const open = el('button', 'chat-b'), win = el('section', 'chat'); open.type = 'button'; open.setAttribute('aria-expanded', 'false'); open.setAttribute('aria-controls', 'chat');
open.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.500h16v11H11l-4.500 3.500v-3.500H4z"/></svg><span>Ask a question</span>';
win.id = 'chat'; win.hidden = true; win.setAttribute('role', 'dialog'); win.setAttribute('aria-labelledby', 'chat-t');
win.innerHTML = `<header><div><h2 id="chat-t" tabindex="-1">Ask Sripath Foods</h2><p>Automatic answers from our product pages</p></div><button type="button" class="chat-r">Start again</button><button type="button" class="chat-x" aria-label="Close chat"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg></button></header><div class="chat-l" role="log" aria-live="polite" tabindex="0" aria-label="Conversation"></div><form><label class="chat-i"><span>Your question</span><input name="q" autocomplete="off" maxlength="200" enterkeyhint="send" placeholder="Try: casing for snack sticks"></label><button type="submit" aria-label="Send"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5.500M6 11l6-6 6 6"/></svg></button></form>`;
const waB = $('.wa-b'); document.body.append(open, win); const list = $('.chat-l', win), ask = $('form', win), inp = ask.q;

function line(m, live) {
  const r = el('div', 'msg ' + m.w); r.append(el('p', '', m.t));
  if (m.links?.length || m.add?.length) { const a = el('div', 'msg-a');
    for (const n of m.add || []) { const b = el('button', 'msg-add'); b.type = 'button'; const p = () => { const y = box.includes(n); b.textContent = y ? n + ' is in your sample box' : 'Add ' + n + ' to samples'; b.classList.toggle('on', y); }; p(); b.onclick = () => { if (!box.includes(n)) { box = [...box, n]; store(); bump(); } p(); }; a.append(b); }
    for (const [t, u] of m.links || []) { const k = el('a', '', t); k.href = href(u); if (/^https?:/.test(u)) { k.target = '_blank'; k.rel = 'noopener'; } k.onclick = e => { if (u.includes('#contact')) { note(); const c = $('#contact'); if (c) { e.preventDefault(); shut(); history.replaceState(null, '', '#contact'); $('[data-form]').scrollIntoView({ block: 'center', behavior: calm ? 'auto' : 'smooth' }); $('[data-form] input').focus({ preventScroll: true }); } } }; a.append(k); } r.append(a); }
  if (m.opts && live) { const o = el('div', 'msg-o'); m.opts.forEach(t => { const b = el('button', '', t); b.type = 'button'; b.onclick = () => said(t); o.append(b); }); r.append(o); }
  list.append(r); return r;
}
const down = r => { const y = r.offsetTop - 14; list.scrollTo({ top: list.scrollHeight - y > list.clientHeight ? y : list.scrollHeight, behavior: calm ? 'auto' : 'smooth' }); };
function add(m) { $$('.msg-o', list).forEach(o => o.remove()); log.push(m); if (log.length > 60) log = log.slice(-60); ses.set(CK, log); down(line(m, true)); }
async function bot(m) { const id = ++busy, d = el('div', 'msg bot wait'); d.innerHTML = '<p><i></i><i></i><i></i></p>'; d.setAttribute('aria-hidden', 'true'); list.append(d); down(d); await wait(calm ? 0 : 420); d.remove(); if (id === busy) add({ w: 'bot', ...m }); }
const START = ['Find the right casing', 'Fix a batch problem', 'Dried ingredients', 'Orders and samples', 'Talk to a person'];
const hello = () => bot({ t: 'Hello. I can match a casing to your product, suggest a formulation for a batch problem, or answer questions about ordering. What do you need?', opts: START });
async function load() { if (D) return; await new Promise((ok, no) => { const s = el('script'); s.src = base + 'assets/chat-data.js'; s.onload = ok; s.onerror = no; document.head.append(s); }); D = window.SF_CHAT; index(); }
async function show() { win.hidden = false; open.hidden = true; if (waB) waB.hidden = true; open.setAttribute('aria-expanded', 'true'); if (!list.childElementCount && log.length) { log.forEach((m, i) => line(m, i === log.length - 1)); list.scrollTop = list.scrollHeight; step = ses.get(CK + '-s'); }
  (fine ? inp : $('#chat-t')).focus({ preventScroll: true }); try { await load(); if (!log.length) hello(); } catch { line({ w: 'bot', t: `The answers did not load. Check your connection, or write to ${EMAIL}.` }); } }
function shut() { win.hidden = true; open.hidden = false; if (waB) waB.hidden = false; open.setAttribute('aria-expanded', 'false'); open.focus({ preventScroll: true }); }
open.onclick = show; $('.chat-x', win).onclick = shut; win.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); shut(); } });
$('.chat-r', win).onclick = () => { log = []; step = null; ses.set(CK, log); ses.set(CK + '-s', null); list.replaceChildren(); D ? hello() : 0; inp.focus(); };
ask.addEventListener('submit', e => { e.preventDefault(); const t = inp.value.trim(); if (!t || !D) return; inp.value = ''; said(t); });
if (window.visualViewport) { const fit = () => { win.style.setProperty('--vh', visualViewport.height + 'px'); win.style.setProperty('--kb', Math.max(0, innerHeight - visualViewport.height - visualViewport.offsetTop) + 'px'); }; visualViewport.addEventListener('resize', fit); visualViewport.addEventListener('scroll', fit); fit(); }
/* leave exact room for the WhatsApp button beside this one */
const room = () => open.offsetWidth && document.documentElement.style.setProperty('--chat-w', open.offsetWidth + 'px'); room(); addEventListener('resize', room); document.fonts?.ready.then(room);
/* the form has its own WhatsApp button, so the floating buttons step aside while it is on screen */
const fm = $('[data-form]'); if (fm) new IntersectionObserver(es => [open, waB].forEach(b => b?.classList.toggle('away', es.at(-1).isIntersecting)), { rootMargin: '-35% 0px -20% 0px' }).observe(fm);

/* carry the visitor's questions into the enquiry form */
const asked = () => [...new Set(log.filter(m => m.w === 'me' && !START.includes(m.t)).map(m => m.t))].slice(-6);
function note() { const q = asked(); if (!q.length) return; ses.set(NK, 'I asked the website assistant about: ' + q.join('; ') + '.\n'); put(); }
function put() { const n = ses.get(NK), a = $('[data-form] textarea'); if (n && a && !a.value.trim()) { a.value = n; ses.set(NK, null); } } put();

/* ---- understanding a question ---- */
const STOP = new Set('a an and are as at be by can could do does for from give has have hello hi how i if in is it its me my need of on or our please provide some supply tell that the there this to u us use used want was we what when where which who will with would you your sell buy get know about any like make making made offer available got looking'.split(' '));
const SYN = { moq: 'minimum', min: 'minimum', least: 'minimum', smallest: 'minimum', qty: 'quantity', cost: 'price', rate: 'price', pricing: 'price', quote: 'price', quotation: 'price', shipping: 'delivery', ship: 'delivery', dispatch: 'delivery', transport: 'delivery', courier: 'delivery', lead: 'delivery', hotdog: 'frankfurter', wiener: 'frankfurter', frank: 'frankfurter', trial: 'sample', test: 'sample', certificate: 'certified', certification: 'certified', expiry: 'shelf', expire: 'shelf', size: 'diameter', caliber: 'calibre', color: 'colour', packaging: 'packed', packing: 'packed', package: 'packed', bag: 'packed', chili: 'chilli', chile: 'chilli', fibre: 'fibrous', nitrite: 'nitral', msg: 'glutamate', print: 'printed', printing: 'printed', located: 'address', location: 'address', office: 'address', manufacturer: 'maker', manufacture: 'maker', store: 'storage', stored: 'storage' };
const stem = w => w.length > 4 ? w.replace(/(sses)$/, 'ss').replace(/ies$/, 'y').replace(/([^s])s$/, '$1') : w;
const plain = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
const words = s => plain(s).split(' ').filter(w => w && !STOP.has(w)).map(w => { const x = stem(w); return stem(SYN[w] || SYN[x] || x); });
/* one slip of the finger is forgiven in words of five letters or more */
const near = (a, b) => { if (a === b) return 1; if (a.length < 5 || b.length < 5 || Math.abs(a.length - b.length) > 1) return 0; let i = 0; while (i < a.length && a[i] === b[i]) i++; const s = a.slice(i), t = b.slice(i); return s.slice(1) === t.slice(1) || s.slice(1) === t || s === t.slice(1) || (s[0] === t[1] && s[1] === t[0] && s.slice(2) === t.slice(2)) ? .85 : 0; };
let df = {}, N = 0; const GEN = new Set(['powder', 'flake', 'leaf', 'leave', 'dried', 'dry', 'red', 'white', 'green', 'whole', 'seed', 'black', 'raw', 'sweet', 'spray', 'dehydrated', 'juice', 'sauce'].map(stem));
function index() { for (const e of D.kb) { e.Q = [...new Set(words(e.q))]; e.K = [...new Set(words(e.k || ''))]; e.A = [...new Set(words(e.a))]; new Set([...e.Q, ...e.K, ...e.A]).forEach(w => df[w] = (df[w] || 0) + 1); } N = D.kb.length; for (const i of D.ing) i.W = words(i.n); }
const idf = w => Math.log(1 + N / ((df[w] || .5)));
function best(ws) { let top = null, s0 = 0; const tot = ws.reduce((a, w) => a + idf(w), 0) || 1; for (const e of D.kb) { let s = 0; for (const w of ws) { const m = l => l.reduce((a, x) => Math.max(a, near(w, x)), 0); s += idf(w) * Math.max(m(e.Q), m(e.K) * .9, m(e.A) * .5); } s = s / tot + .12 * s / tot * (ws.filter(w => e.Q.includes(w)).length / (e.Q.length || 1)); if (s > s0) { s0 = s; top = e; } } return [top, s0]; }

const waHref = () => { const q = asked(); return `https://wa.me/${D.wa}?text=` + encodeURIComponent('Hello Sripath Foods. ' + (q.length ? 'I asked your website about: ' + q.join('; ') : 'I have a question about your products.')); };
const person = t => ({ t, links: [...(D.wa ? [['Message us on WhatsApp', waHref()]] : []), ['Call ' + D.phone, 'tel:' + D.tel], ['Email us', 'mailto:' + EMAIL], ['Open the enquiry form', D.contact]] });
const PROD = [[/white.?mou?ld/, 3], [/frank|hot ?dog|wiener|skinless/, 0], [/snack|stick|mini salami/, 4], [/salami|pepperoni|chorizo/, 2], [/pate|liver/, 6], [/cheese|butter/, 7], [/\bham\b|luncheon|mortadella/, 5], [/fresh|breakfast|link|bratwurst|raw sausage/, 1]];
const FAULT = [[/weight|cook.?(out|loss)|yield|shrink|juic|dry (sausage|meat)|water (loss|holding|retention)/, 0], [/spoil|mou?ldy?\b|yeast|bacteria|preserv|goes? (bad|off)|shelf life of (meat|sausage)/, 1], [/crumbl|weep|slice|texture|gel|firm|soft/, 2], [/colou?r (turn|chang|fad|loss)|fad(e|ing)|rancid|oxid|stale|brown/, 3], [/less salt|low.?salt|sodium|reduce|low.?fat|less fat|\bmsg\b|glutamate/, 4]];
const asks = { casing: () => { step = { k: 'prod' }; return { t: 'What are you making?', opts: D.finder.map(f => f.n) }; }, fault: () => { step = { k: 'fault' }; return { t: 'What is going wrong with the batch?', opts: D.faults.map(f => f.q) }; }, ing: () => { step = { k: 'ing' }; return { t: `We list ${D.ing.length} dried vegetables, herbs, spices and fruit powders. Type a name, such as onion or curry leaves, or look through the full list.`, links: [['See all ingredients', D.list]], opts: ['Garlic', 'Onion', 'Chilli', 'Tomato'] }; } };
function product(i) { const f = D.finder[i]; if (!f.eat) { step = null; return pickCasing(f.peel, f.n); } step = { k: 'skin', i }; return { t: `${f.n}: will people eat the skin, or is it peeled off?`, opts: ['The skin is eaten', 'It is peeled off'] }; }
const pickCasing = (p, n) => ({ t: `For ${n.toLowerCase()}, look at ${p.v}, a ${p.c.toLowerCase()}. ${p.w} A free 50 g sample lets you check it on your own line.`, add: [p.c], links: [['See the specification', p.u]], opts: ['Find another casing', 'What sizes does it come in?', 'Talk to a person'], c: p.c });
const fault = i => { const f = D.faults[i]; step = null; return { t: `${f.d}\n\n${f.p.map(p => `${p[0]}: ${p[1]}`).join('\n')}`, add: f.p.map(p => 'Chemital ' + p[0]), links: [['See all formulations', D.chem]], opts: ['Another problem', 'Talk to a person'] }; };
const FACT = /minimum|price|delivery|shelf|packed|certified|halal|kosher|storage|sample|address|order|mesh/;

function reply(t) {
  const p = plain(t), ws = words(t), last = [...log].reverse().find(m => m.c), i = D.finder.findIndex(f => plain(f.n) === p), j = D.faults.findIndex(f => plain(f.q) === p), s = step; step = null;
  /* buttons and the running conversation */
  if (i >= 0) return product(i); if (j >= 0) return fault(j);
  if (/^(find (the right|another|a|my) casing|casings?|which casing)$/.test(p)) return asks.casing(); if (/^(fix a batch problem|another problem|formulations?|chemital)$/.test(p)) return asks.fault(); if (/^(dried )?ingredients?$|^spices?$/.test(p)) return asks.ing();
  if (p === 'orders and samples') return { t: 'Ask about any of these:', opts: ['What is the minimum order?', 'Can I test a casing first?', 'How long does delivery take?', 'What does it cost?', 'Are the casings Halal certified?'] };
  if (s?.k === 'skin') { const f = D.finder[s.i]; if (/peel|not eat|remove|no\b|off/.test(p)) return pickCasing(f.peel, f.n); if (/eat|yes|edible|on\b/.test(p)) return pickCasing(f.eat, f.n); }
  if (/\b(person|human|someone|staff|call|phone|whatsapp|contact|email|speak|talk)\b/.test(p)) return person('Our team in Coimbatore can help. Call, write, or open the form: your questions here will be carried into it.');
  if (/^(hi|hello|hey|vanakkam|namaste|good (morning|afternoon|evening))\b/.test(p) && ws.length < 2) return { t: 'Hello. What do you need help with?', opts: START };
  if (/^(thanks?|thank you|ok thanks|great|ok|okay)\b/.test(p) && ws.length < 3) return { t: 'You are welcome. Ask me anything else, or send your sample box to us when you are ready.', links: box.length ? [['Send my sample box', D.contact]] : [], opts: START.slice(0, 4) };
  if (/^(bye|goodbye)\b/.test(p)) return { t: 'Goodbye. This conversation stays in your browser until you close the tab.' };
  if (/\b(price|cost|rate|quote|quotation|how much|expensive|cheap|discount)\b/.test(p)) return person('Prices depend on the type, size and quantity, so we do not list them here. Tell us what you make and roughly how much you need, and we will send a quote.');
  if (/(size|diameter|calib)/.test(p) && last && !/collagen|cellulose|fibrous|plastic/.test(p)) { const e = D.kb.find(e => e.s === last.c); if (e) return { t: e.a, links: e.l ? [e.l] : [], opts: ['Find another casing', 'Talk to a person'], c: last.c }; }
  /* a named ingredient */
  const casing = /casing|skin|collagen|cellulose|fibrous|plastic|sausage|salami|nippi|fibran|nova|wienie/.test(p), hit = casing ? [] : D.ing.map(x => { const g = ws.filter(w => !GEN.has(w)); const m = g.reduce((a, w) => a + x.W.reduce((b, v) => Math.max(b, GEN.has(v) ? 0 : near(w, v)), 0), 0); return m ? [m + ws.filter(w => GEN.has(w) && x.W.includes(w)).length * .5, x] : null; }).filter(Boolean).sort((a, b) => b[0] - a[0]);
  if (hit.length && !FACT.test(ws.join(' '))) { const l = hit.filter(h => h[0] >= hit[0][0] - .01).slice(0, 6).map(h => h[1].n); return { t: `Yes, we supply ${l.length > 1 ? l.slice(0, -1).join(', ') + ' and ' + l.at(-1) : l[0]}. The minimum is 10 kg per product, packed in 10 to 25 kg lined bags, with a 12-month shelf life.`, add: l.slice(0, 3), links: [['See all ingredients', D.list]], opts: ['What does it cost?', 'How long does delivery take?'] }; }
  if (s?.k === 'ing') return { t: `I could not find "${t}" in our list. We may still be able to source it, so ask us.`, links: [['See all ingredients', D.list], ['Open the enquiry form', D.contact]] };
  /* a product to make, or a fault in the batch */
  const f = FAULT.find(x => x[0].test(p)), m = PROD.find(x => x[0].test(p)), [e, sc] = best(ws);
  if (f && !/casing|specification/.test(p) && (s?.k === 'fault' || sc < .8)) return fault(f[1]);
  if (m && (ws.length <= 2 || /casing|which|suit|best|recommend|making|make|skin|for\b/.test(p)) && !FACT.test(ws.join(' ')) && !/difference|colou?r|print|what is/.test(p)) return product(m[1]);
  if (e && ws.length && sc >= .5) return { t: e.a, links: e.l ? [e.l] : [], add: e.add ? [e.add] : [], opts: e.o || ['Find the right casing', 'Talk to a person'], c: e.c };
  if (/casing/.test(p)) return asks.casing();
  return { ...person('I do not have an answer to that on our pages, and I would rather not guess. Our team can answer it.'), opts: START.slice(0, 4) };
}
function said(t) { add({ w: 'me', t }); let r; try { r = reply(t); } catch { r = person('Something went wrong on my side. Our team can answer that.'); } ses.set(CK + '-s', step); bot(r); }
window.SF_REPLY = async t => { await load(); return reply(t); };
}
