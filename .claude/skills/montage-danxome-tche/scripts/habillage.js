// Génère les images d'habillage (PNG transparents 1080×1920) à partir de projet.json.
// Usage : node habillage.js <projet.json> <dossier_sortie>
// Sorties : habillage.png, legende_<clé>.png (une par légende), fin.png
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const MARQUE = {
  compte: '@danxometche',
  slogan: 'Le Bénin qui&nbsp;<b>avance</b>, vu de l’intérieur',
  reseaux: 'Facebook · TikTok · Instagram · YouTube',
  logo: path.join(__dirname, '..', 'assets', 'danxome-logo-sans-slogan.png'),
  logoFin: path.join(__dirname, '..', 'assets', 'danxome-logo-original.png'),
};

const [cfgPath, out] = process.argv.slice(2);
const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
const base = path.dirname(path.resolve(cfgPath));
const abs = p => (p ? 'file://' + path.resolve(base, p) : null);
const H = cfg.habillage;
fs.mkdirSync(out, { recursive: true });

const FONTES = ['Light:300', 'Medium:500', 'Bold:700', 'ExtraBold:800', 'Black:900'].map(s => {
  const [n, w] = s.split(':');
  return `@font-face{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-${n}.otf);font-weight:${w}}`;
}).join('\n');
const BASE = `${FONTES}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:I,system-ui,sans-serif}`;
const CONTOUR = 'filter:drop-shadow(0 0 1.5px #fff) drop-shadow(0 0 1.5px #fff) drop-shadow(0 0 1px #fff) drop-shadow(0 6px 10px rgba(0,0,0,.45))';

const ICONES = `
<svg viewBox="0 0 24 24"><path fill="#fff" d="M16.6 3c.4 2 1.7 3.4 3.7 3.6v3a7 7 0 0 1-3.7-1.2v6.4A5.7 5.7 0 1 1 11 9.2v3.1a2.6 2.6 0 1 0 2.5 2.6V3z"/></svg>
<svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="4" fill="#fff"/><path d="M10 9v6l5-3z" fill="#2a0f17"/></svg>
<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1" fill="#fff" stroke="none"/></svg>
<svg viewBox="0 0 24 24"><path fill="#fff" d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.4-4 4.1v2.4H7.6V14h2.8v8z"/></svg>`;

const evenement = H.logo_evenement
  ? `<img class="kal" src="${abs(H.logo_evenement)}">`
  : (H.texte_evenement ? `<div class="ed">${H.texte_evenement}</div>` : '');

const habillage = `<!doctype html><html><head><meta charset="utf-8"><style>${BASE}
body{background:transparent}
.grad{position:absolute;left:0;right:0;bottom:0;height:940px;background:linear-gradient(to bottom,rgba(42,15,23,0) 0%,rgba(42,15,23,.6) 42%,rgba(30,10,16,.93) 100%)}
.topgrad{position:absolute;left:0;right:0;top:0;height:380px;background:linear-gradient(to bottom,rgba(0,0,0,.5),rgba(0,0,0,0))}
.logo{position:absolute;top:110px;left:55px;width:410px;${CONTOUR}}
.kal{position:absolute;top:120px;right:78px;width:400px;max-height:230px;object-fit:contain;object-position:right top;${CONTOUR}}
.ed{position:absolute;top:150px;right:80px;text-align:right;color:#fff;font-weight:900;font-size:50px;line-height:1.05;color:#F2B544;text-shadow:0 2px 8px rgba(0,0,0,.6);max-width:420px}
.side{position:absolute;right:22px;top:430px;bottom:180px;width:44px;display:flex;flex-direction:column;align-items:center;gap:16px}
.line{width:3px;background:rgba(255,255,255,.9);flex:1}
.handle{writing-mode:vertical-rl;transform:rotate(180deg);color:#fff;font-weight:500;font-size:30px;text-shadow:0 2px 6px rgba(0,0,0,.6)}
.icons{display:flex;flex-direction:column;gap:12px}.icons svg{width:36px;height:36px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.5))}
.title{position:absolute;left:40px;right:40px;bottom:330px;text-align:center;color:#fff}
.t1{font-weight:300;font-size:66px;text-shadow:0 3px 12px rgba(0,0,0,.5)}
.t2{font-weight:900;font-size:98px;line-height:1.05;margin-top:6px;letter-spacing:-1px;text-shadow:0 4px 14px rgba(0,0,0,.5)}
.chip{display:inline-block;margin-top:16px;background:#7B1C2C;color:#F2B544;font-weight:900;font-size:82px;padding:4px 26px 10px;border-radius:10px;letter-spacing:-1px;box-shadow:0 6px 18px rgba(0,0,0,.35)}
.info{position:absolute;left:0;right:0;bottom:205px;display:flex;justify-content:center;gap:34px;color:#fff;font-weight:500;font-size:33px;text-shadow:0 2px 8px rgba(0,0,0,.6)}
.info>span{display:flex;align-items:center;gap:12px}
.ico{width:40px;height:40px;background:#F2B544;border-radius:8px;display:grid;place-items:center}
sup{font-size:.6em;line-height:0}
.foot{position:absolute;left:0;right:0;bottom:0;height:120px;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:500;font-size:36px;color:#2a1a12}
.foot b{color:#D8922A;font-weight:700}
</style></head><body>
<div class="topgrad"></div><div class="grad"></div>
<img class="logo" src="file://${MARQUE.logo}">
${evenement}
<div class="side"><div class="line"></div><div class="handle">${MARQUE.compte}</div><div class="icons">${ICONES}</div><div class="line" style="flex:.6"></div></div>
<div class="title">${H.surtitre ? `<div class="t1">${H.surtitre}</div>` : ''}<div class="t2" id="t2">${H.titre}</div>${H.etiquette ? `<div class="chip" id="chip">${H.etiquette}</div>` : ''}</div>
<div class="info">
${H.date ? `<span><span class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#7B1C2C" stroke-width="2.6"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></span><span>${H.date}</span></span>` : ''}
${H.lieu ? `<span><span class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="#7B1C2C"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg></span><span>${H.lieu}</span></span>` : ''}
</div>
<div class="foot">${MARQUE.slogan}</div>
<script>
// Réduit le titre et l'étiquette s'ils dépassent la largeur.
for (const id of ['t2','chip']) { const e = document.getElementById(id); if (!e) continue;
  let s = parseFloat(getComputedStyle(e).fontSize);
  while (e.scrollWidth > 1000 && s > 40) { s -= 2; e.style.fontSize = s + 'px'; } }
</script>
</body></html>`;

const legende = l => `<!doctype html><html><head><meta charset="utf-8"><style>${BASE}
body{background:transparent}
.box{position:absolute;left:70px;top:1010px;display:flex;flex-direction:column;align-items:flex-start;max-width:900px}
.a{background:#7B1C2C;color:#fff;font-weight:800;font-size:40px;padding:8px 18px}
.b{background:#fff;color:#7B1C2C;font-weight:800;font-size:44px;padding:10px 18px;line-height:1.2}
</style></head><body><div class="box"><div class="a">${l.etiquette}</div><div class="b">${l.texte}</div></div></body></html>`;

const F = cfg.fin || {};
const fin = `<!doctype html><html><head><meta charset="utf-8"><style>${BASE}
body{background:#fff;text-align:center;color:#2a1a12}
.w{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.l{width:120px;height:6px;background:#D8922A;border-radius:3px;margin:60px 0 50px}
.d{font-weight:500;font-size:38px;line-height:1.5;margin-top:10px}
.k{font-weight:900;font-size:56px;color:#7B1C2C}
sup{font-size:.6em;line-height:0}
.s{position:absolute;bottom:90px;left:0;right:0;font-weight:500;font-size:34px;color:#7B1C2C}
</style></head><body><div class="w">
<img src="file://${MARQUE.logoFin}" style="width:1000px;margin:-200px 0 -230px">
<div class="l"></div>
${F.logo_evenement ? `<img src="${abs(F.logo_evenement)}" style="width:620px;max-height:360px;object-fit:contain">` : (F.titre ? `<div class="k">${F.titre}</div>` : '')}
${(F.lignes || []).map(t => `<div class="d">${t}</div>`).join('')}
</div><div class="s">${MARQUE.compte} · ${MARQUE.reseaux}</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const jobs = [['habillage', habillage, true], ['fin', fin, false]];
  for (const [k, l] of Object.entries(cfg.legendes || {})) jobs.push(['legende_' + k, legende(l), true]);
  for (const [nom, html, transparent] of jobs) {
    const f = path.join(out, nom + '.html');
    fs.writeFileSync(f, html);
    await p.goto('file://' + f);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(out, nom + '.png'), omitBackground: transparent });
    console.log('→', path.join(out, nom + '.png'));
  }
  await b.close();
})();
