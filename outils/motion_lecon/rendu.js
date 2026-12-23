#!/usr/bin/env node
/*
 * Générique animé des leçons (motion design, 100 % code, aucune génération payante).
 *
 * Usage :
 *   node outils/motion_lecon/rendu.js --lecon 2.3
 *       -> lit le module, le titre et la leçon suivante dans formation/01_PROGRAMME.md
 *   node outils/motion_lecon/rendu.js --module 2 --lecon 2.3 --titre "..." --suivante "..." [--suivante-num 2.4]
 *       -> valeurs forcées (prioritaires sur le programme)
 *   Options : --mode intro|fin|les-deux (défaut les-deux), --sortie DOSSIER (défaut formation/montage/lecons),
 *             --fps 30
 *
 * Sortie : lecon_<X-Y>_intro.mp4 (4 s) et lecon_<X-Y>_fin.mp4 (3 s), 1920x1080, H.264, 30 i/s,
 *          piste son AAC muette (pour coller sans souci aux leçons dans CapCut).
 */
const fs = require("fs");
const path = require("path");
const os = require("os");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright");

const RACINE = path.resolve(__dirname, "..", "..");
const PROGRAMME = path.join(RACINE, "formation", "01_PROGRAMME.md");
const GABARIT = path.join(__dirname, "gabarit.html");

function args() {
  const a = process.argv.slice(2), o = {};
  for (let i = 0; i < a.length; i++) {
    if (a[i].startsWith("--")) { o[a[i].slice(2)] = a[i + 1]; i++; }
  }
  return o;
}

// Lit les modules et leçons du programme : "## Module 2 : Titre (41 min)" / "- 2.3 Titre (14 min)"
function lireProgramme() {
  const txt = fs.readFileSync(PROGRAMME, "utf8");
  const titreFormation = (txt.match(/^# Formation : «\s*(.+?)\s*»/m) || [])[1] || "Monte tes vidéos avec l'IA dans CapCut";
  const modules = {}, lecons = [];
  let modCour = null;
  for (const ligne of txt.split("\n")) {
    let m = ligne.match(/^## Module (\d+) : (.+?)\s*(\(\d+ min\))?\s*(⭐.*)?$/);
    if (m) { modCour = m[1]; modules[modCour] = m[2].trim(); continue; }
    m = ligne.match(/^- (\d+)\.(\d+) (.+?)\s*\(\d+ min\)\s*$/);
    if (m && modCour !== null) lecons.push({ num: `${m[1]}.${m[2]}`, module: m[1], titre: m[3].trim() });
  }
  return { titreFormation, modules, lecons };
}

async function main() {
  const o = args();
  if (!o.lecon) { console.error("Indique au moins --lecon X.Y"); process.exit(1); }
  const prog = lireProgramme();
  const i = prog.lecons.findIndex((l) => l.num === o.lecon);
  const lec = prog.lecons[i] || {};
  const suiv = i >= 0 ? prog.lecons[i + 1] : null;
  const module = o.module || lec.module || o.lecon.split(".")[0];
  const P = {
    module,
    moduleTitre: o["module-titre"] || prog.modules[module] || "",
    lecon: o.lecon,
    titre: o.titre || lec.titre,
    suivante: o.suivante || (suiv ? suiv.titre : "Fin de la formation : à toi de publier !"),
    suivanteNum: o["suivante-num"] || (suiv ? suiv.num : ""),
    formation: o.formation || prog.titreFormation,
  };
  if (!P.titre) { console.error(`Leçon ${o.lecon} introuvable dans le programme : donne --titre`); process.exit(1); }

  const sortie = path.resolve(o.sortie || path.join(RACINE, "formation", "montage", "lecons"));
  fs.mkdirSync(sortie, { recursive: true });
  const fps = +(o.fps || 30);
  const modes = (o.mode && o.mode !== "les-deux") ? [o.mode] : ["intro", "fin"];

  const navigateur = await chromium.launch();
  try {
    for (const mode of modes) {
      const page = await navigateur.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
      await page.addInitScript((p) => { window.PARAMS = p; }, { ...P, mode });
      await page.goto("file://" + GABARIT);
      await page.evaluate(() => window.pret);
      const duree = await page.evaluate(() => window.DUREE);
      const n = Math.round(duree * fps);
      const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "motion_lecon_"));
      for (let f = 0; f < n; f++) {
        await page.evaluate((t) => window.render(t), f / fps);
        await page.screenshot({ path: path.join(tmp, `f_${String(f).padStart(4, "0")}.png`) });
      }
      await page.close();
      const nom = path.join(sortie, `lecon_${P.lecon.replace(".", "-")}_${mode}.mp4`);
      execFileSync("ffmpeg", [
        "-y", "-loglevel", "error",
        "-framerate", String(fps), "-i", path.join(tmp, "f_%04d.png"),
        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
        "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
        "-r", String(fps), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", nom,
      ]);
      fs.rmSync(tmp, { recursive: true, force: true });
      console.log(`OK ${nom} (${duree} s, ${n} images)`);
    }
  } finally {
    await navigateur.close();
  }
}

main().catch((e) => { console.error(e); process.exit(1); });
