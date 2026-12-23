#!/usr/bin/env python3
"""Construit livrable/index.html à partir des documents de formation/."""
import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
F = ROOT / "formation"
OUT = ROOT / "livrable" / "index.html"


def read(p):
    return (F / p).read_text(encoding="utf-8")


# ---------------------------------------------------------------- Markdown
def prep(md):
    """Ajoute les lignes vides que Python-Markdown exige avant listes et tableaux."""
    out, in_code, prev = [], False, ""
    for line in md.split("\n"):
        s = line.lstrip()
        if s.startswith("```"):
            if not in_code and prev.strip():
                out.append("")
            in_code = not in_code
            out.append(line)
            prev = line
            continue
        if not in_code:
            is_list = bool(re.match(r"([-*+]|\d+\.)\s", s)) and line == s
            is_table = s.startswith("|")
            p = prev.lstrip()
            prev_list = bool(re.match(r"([-*+]|\d+\.)\s", p)) or prev.startswith(" ")
            if is_list and prev.strip() and not prev_list:
                out.append("")
            if is_table and prev.strip() and not p.startswith("|"):
                out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def md(text, shift=0):
    h = markdown.markdown(prep(text), extensions=["tables", "fenced_code", "sane_lists", "nl2br"])
    if shift:
        def rep(m):
            lvl = min(6, int(m.group(2)) + shift)
            return f"<{m.group(1)}h{lvl}"
        h = re.sub(r"<(/?)h([1-6])", rep, h)
    h = h.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
    return h


def esc(t):
    return html.escape(t, quote=True)


def inline(t):
    """Markdown en ligne (gras, italique, code) sans paragraphe."""
    h = markdown.markdown(t)
    return re.sub(r"^<p>|</p>$", "", h.strip())


def split_on(text, pattern):
    """Découpe un texte sur les lignes qui correspondent à pattern. Renvoie (préambule, [(titre, corps)])."""
    parts = re.split(pattern, text, flags=re.M)
    pre = parts[0]
    items = [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
    return pre, items


def section_between(text, start, end=None):
    i = text.index(start)
    j = text.index(end, i + len(start)) if end else len(text)
    return text[i:j]


# ---------------------------------------------------------------- Programme (01)
prog = read("01_PROGRAMME.md")
modules = []
for m in re.finditer(r"^## Module (\d) : (.+?) \((\d+) min\)(.*)$", prog, re.M):
    num, title, dur, extra = m.groups()
    block = prog[m.end(): prog.find("\n## ", m.end()) if prog.find("\n## ", m.end()) != -1 else len(prog)]
    block = block.split("\n---")[0]
    lessons = re.findall(r"^- (\d\.\d) (.+?) \((\d+) min\)\s*$", block, re.M)
    note = re.search(r"^\*(.+)\*\s*$", block, re.M)
    modules.append(dict(num=num, title=title, dur=int(dur), star="⭐" in extra,
                        lessons=lessons, note=note.group(1) if note else ""))
LESSON_DUR = {n: int(d) for mo in modules for n, _, d in mo["lessons"]}
n_lessons = len(LESSON_DUR)
total = sum(LESSON_DUR.values())
assert n_lessons == 28, n_lessons
assert sum(mo["dur"] for mo in modules) == total

prog_intro = prog.split("\n---", 1)[0]
prog_intro = prog_intro.split("\n", 2)[2]  # retire les deux lignes de titre
prog_offres = section_between(prog, "## Bonus inclus")

prog_html = []
for mo in modules:
    lis = "".join(
        f'<li><span class="ln">{n}</span><span class="lt">{esc(t)}</span><span class="ld">{d} min</span></li>'
        for n, t, d in mo["lessons"])
    star = '<span class="star">cœur de la formation</span>' if mo["star"] else ""
    note = f'<p class="mnote">{inline(mo["note"])}</p>' if mo["note"] else ""
    prog_html.append(
        f'<article class="mod"><header><span class="mnum">Module {mo["num"]}</span>'
        f'<span class="mdur">{mo["dur"]} min · {len(mo["lessons"])} leçons</span></header>'
        f'<h3>{esc(mo["title"])} {star}</h3>{note}<ol class="lessons">{lis}</ol></article>')

# ---------------------------------------------------------------- Scripts (02)
scripts = read("02_SCRIPTS_LECONS.md")
# Note de production périmée (ancien MP3) : on la remplace par l'état actuel.
scripts = re.sub(
    r"\*\[Note de production : la voix off à fournir est celle du texte de `03b_VOIX_OFF_promo.txt`\..*?\]\*",
    "*[Note de production : la voix off à fournir est celle du texte de `03b_VOIX_OFF_promo.txt`, "
    "générée avec « Voix Fabrice » (voir la section Pub de cette page).]*",
    scripts)
s_pre, s_mods = split_on(scripts, r"^# (MODULE \d+ : .+)$")
s_pre = s_pre.split("\n---", 1)[1] if "\n---" in s_pre else s_pre
script_html = [f'<details class="doc"><summary>Mode d\'emploi pour le tournage</summary><div class="md">{md(s_pre, 1)}</div></details>']
for mtitle, body in s_mods:
    mintro, lessons = split_on(body, r"^## (Leçon \d\.\d : .+)$")
    mnum = re.match(r"MODULE (\d+)", mtitle).group(1)
    mo = next(x for x in modules if x["num"] == mnum)
    script_html.append(f'<h3 class="modh" id="scripts-m{mnum}">Module {mnum} : {esc(mo["title"])}</h3>')
    mintro = mintro.strip().strip("-").strip()
    if mintro:
        script_html.append(f'<div class="md small">{md(mintro, 2)}</div>')
    for ltitle, lbody in lessons:
        num = re.match(r"Leçon (\d\.\d)", ltitle).group(1)
        lbody = lbody.strip()
        lbody = re.sub(r"\n-{3,}\s*$", "", lbody)
        script_html.append(
            f'<details class="doc lesson" data-lesson="{num}" id="lecon-{num.replace(".", "-")}">'
            f'<summary>{esc(ltitle)} <span class="pill">{LESSON_DUR[num]} min</span></summary>'
            f'<div class="md">{md(lbody, 2)}</div></details>')
assert sum(1 for x in script_html if 'data-lesson="' in x) == 28

# ---------------------------------------------------------------- Bonus (07 + ressources)
bonus = read("07_BONUS_100_PROMPTS.md")
b_head, b_rest = bonus.split("# Catégorie 1", 1)
b_rest = "# Catégorie 1" + b_rest
b_rest, b_fin = b_rest.split("## Pour finir", 1)
b_head = b_head.split("\n", 1)[1]
_, cats = split_on(b_rest, r"^# (Catégorie \d+ : .+)$")
bonus_html = [f'<details class="doc"><summary>Mode d\'emploi et rappel honnête</summary><div class="md">{md(b_head, 1)}</div></details>']
for ctitle, cbody in cats:
    cbody = re.sub(r"\n-{3,}\s*$", "", cbody.strip())
    h = md(cbody, 1)  # ### N. -> h4
    h = re.sub(r"<h4>(\d+)\. ", lambda m: f'<h4 class="prompt" data-prompt="{m.group(1)}" id="prompt-{m.group(1)}"><span class="pn">{m.group(1)}</span> ', h)
    cnum = re.match(r"Catégorie (\d+)", ctitle).group(1)
    bonus_html.append(f'<details class="doc cat" id="cat-{cnum}"><summary>{esc(ctitle)}</summary><div class="md prompts">{h}</div></details>')
bonus_html.append(f'<details class="doc"><summary>Pour finir</summary><div class="md">{md(b_fin, 1)}</div></details>')

RES = [("GUIDE_CONNECTEURS.md", "1. Guide des connecteurs"),
       ("FICHE_COURONNE.md", "2. Fiche « Couronne ou pas ? »"),
       ("MODELE_PLAN_DE_MONTAGE.md", "3. Modèle de plan de montage"),
       ("CHECKLIST_EXPORT.md", "4. Checklist d'export")]
res_html = []
for fn, label in RES:
    t = read(f"ressources/{fn}")
    t = t.split("\n", 1)[1]
    res_html.append(f'<details class="doc"><summary>{esc(label)}</summary><div class="md">{md(t, 2)}</div></details>')

# ---------------------------------------------------------------- Pub (03b)
voix = read("03b_VOIX_OFF_promo.txt").strip()
voix_html = "".join(f"<p>{esc(p.strip())}</p>" for p in voix.split("\n\n") if p.strip())

# ---------------------------------------------------------------- Visuels
CAPTIONS = {
    "00_awa_reference.jpg": "Awa, portrait de référence (à donner à chaque nouvelle image)",
    "01_probleme.jpg": "1. Le problème : les vidéos dorment dans le téléphone",
    "02_declic.jpg": "2. Le déclic",
    "03_tournage.jpg": "3. Le tournage",
    "04_montage.jpg": "4. Le montage avec l'IA",
    "05_succes.jpg": "5. Le succès",
    "06_appel_action.jpg": "6. L'appel à l'action",
}
imgs = sorted(p.name for p in (F / "images").glob("*.jpg"))
gal = "".join(
    f'<figure><a href="../formation/images/{n}"><img src="../formation/images/{n}" loading="lazy" '
    f'alt="{esc(CAPTIONS.get(n, n))}"></a><figcaption>{esc(CAPTIONS.get(n, n))}</figcaption></figure>'
    for n in imgs)
vis = read("04_VISUELS.md").split("\n", 1)[1]

# ---------------------------------------------------------------- Vente (05, 06)
comm = read("05_COMMUNICATION.md")
chariow = section_between(comm, "## 1. Page de vente Chariow", "## 2. Calendrier")
qui = section_between(chariow, "### Qui t'accompagne", "### C'est pour toi si")
chariow_sans_qui = chariow.replace(qui, "### Qui t'accompagne\n*Voir la section « Qui t'accompagne » de cette page.*\n\n")
chariow_sans_qui = chariow_sans_qui.split("\n", 1)[1]
cal05 = section_between(comm, "## 2. Calendrier", "## 3. Messages WhatsApp").split("\n", 1)[1]
cal05 = re.sub(r"\n-{3,}\s*$", "", cal05.strip())

mark = read("06_MARKETING.md")
plan14 = section_between(mark, "## 4. Plan de lancement sur 14 jours", "## 5. Boost Meta").split("\n", 1)[1]
plan14 = re.sub(r"\n-{3,}\s*$", "", plan14.strip())
paiement = section_between(mark, "### 2.5 Moyens de paiement", "### 2.6").split("\n", 1)[1]
tunnel = section_between(mark, "## 3. Le tunnel de vente", "### Décision").split("\n", 1)[1]

qui_body = qui.split("\n", 1)[1]
transcription = read("presentation/TRANSCRIPTION.md").split("\n", 1)[1]

# ---------------------------------------------------------------- Page
CSS = r"""
:root{--night:#0F1B2D;--or:#FF7A1A;--vert:#1FA37A;--sable:#F6EFE4;--ink:#0F1B2D;--card:#fffaf3;--line:#e4d8c6;--muted:#5b6475}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:70px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--sable);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;overflow-x:hidden}
h1,h2,h3,h4{line-height:1.15;font-weight:800}
a{color:#c4540a}
code{overflow-wrap:anywhere;word-break:break-word}
.band{padding:clamp(28px,5vw,64px) max(5vw,16px)}
.wrap{max-width:1100px;margin:0 auto}
header.hero{background:var(--night);color:var(--sable)}
.kicker{display:inline-block;background:var(--vert);color:#fff;font-weight:700;font-size:14px;padding:5px 12px;border-radius:99px;margin-bottom:16px}
h1{font-size:clamp(30px,6vw,54px);margin:0 0 10px}
h1 em{font-style:normal;color:var(--or)}
.sub{font-size:clamp(17px,2.4vw,21px);color:#d9cfbf;margin:0 0 22px;max-width:60ch}
.facts{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 26px;padding:0;list-style:none}
.facts li{background:#16284a;border:1px solid #24365a;border-radius:12px;padding:8px 14px;font-weight:700}
.facts b{color:var(--or)}
.prices{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:14px}
.price{background:#16284a;border-radius:16px;padding:18px;border:2px solid #24365a}
.price.main{border-color:var(--or)}
.price h2{margin:0 0 6px;font-size:18px;color:#d9cfbf;text-transform:uppercase;letter-spacing:.04em}
.price .now{font-size:clamp(28px,5vw,38px);font-weight:900;color:#fff}
.price s{color:#9aa6bb;margin-left:8px}
.price p{margin:6px 0 0;color:#c9d1df;font-size:15px}
.dates{margin-top:18px;background:var(--or);color:var(--night);font-weight:800;border-radius:12px;padding:12px 16px}
.dates span{display:block;font-weight:600;font-size:14px}
nav.toc{position:sticky;top:0;z-index:10;background:var(--night);border-top:1px solid #24365a;box-shadow:0 2px 10px #0004}
nav.toc .wrap{display:flex;gap:4px;overflow-x:auto;padding:8px max(3vw,10px);scrollbar-width:thin}
nav.toc a{flex:none;color:var(--sable);text-decoration:none;padding:9px 12px;border-radius:10px;font-weight:700;font-size:15px;white-space:nowrap}
nav.toc a:hover,nav.toc a:focus-visible,nav.toc a.on{background:var(--or);color:var(--night);outline:none}
section.band:nth-of-type(even){background:var(--card)}
section h2{font-size:clamp(26px,4vw,36px);margin:0 0 8px}
section h2::after{content:"";display:block;width:64px;height:5px;background:var(--or);border-radius:3px;margin-top:10px}
.intro{color:var(--muted);max-width:70ch;margin:0 0 22px}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 14px}
.tools button,.copy{font:inherit;font-size:14px;font-weight:700;border:2px solid var(--night);background:transparent;color:var(--night);border-radius:10px;padding:6px 12px;cursor:pointer}
.tools button:hover{background:var(--night);color:var(--sable)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:16px}
.mod{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px;border-top:5px solid var(--night)}
.mod header{display:flex;justify-content:space-between;gap:8px;font-size:14px;font-weight:700}
.mnum{color:var(--or)}.mdur{color:var(--muted)}
.mod h3{font-size:19px;margin:6px 0 8px}
.star{display:inline-block;font-size:12px;background:var(--vert);color:#fff;padding:2px 8px;border-radius:99px;vertical-align:middle}
.mnote{font-size:14px;color:var(--muted);margin:0 0 8px}
.lessons{list-style:none;margin:0;padding:0}
.lessons li{display:grid;grid-template-columns:2.6em 1fr auto;gap:8px;padding:7px 0;border-top:1px dashed var(--line);font-size:15px}
.ln{font-weight:800;color:var(--night)}.ld{color:var(--muted);white-space:nowrap;font-size:14px}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr));gap:10px;list-style:none;padding:0;margin:0 0 24px}
.steps li{background:var(--night);color:var(--sable);border-radius:14px;padding:14px;font-weight:700;counter-increment:s}
.steps li::before{content:counter(s);display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--or);color:var(--night);margin-right:8px;font-weight:900}
details.doc{background:#fff;border:1px solid var(--line);border-radius:14px;margin:0 0 10px}
details.doc>summary{cursor:pointer;padding:14px 16px;font-weight:800;list-style:none;display:flex;gap:10px;align-items:center;justify-content:space-between}
details.doc>summary::-webkit-details-marker{display:none}
details.doc>summary::after{content:"+";flex:none;display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--sable);color:var(--night);font-size:20px;font-weight:900}
details.doc[open]>summary::after{content:"–";background:var(--or)}
details.doc>summary:focus-visible{outline:3px solid var(--or);border-radius:14px}
details.doc>.md{padding:0 16px 16px;border-top:1px solid var(--line)}
.pill{margin-left:auto;flex:none;font-size:13px;background:var(--sable);border-radius:99px;padding:2px 10px;font-weight:700}
.modh{font-size:22px;margin:28px 0 10px;color:var(--night)}
.md{max-width:880px;overflow-wrap:anywhere}
.md h2,.md h3,.md h4,.md h5{margin:1.4em 0 .5em}
.md h3{font-size:21px}.md h4{font-size:18px}.md h5{font-size:16px}
.md blockquote{margin:1em 0;padding:.6em 1em;border-left:4px solid var(--vert);background:#1FA37A14;border-radius:0 10px 10px 0}
.md pre{background:var(--night);color:var(--sable);padding:14px;border-radius:12px;overflow-x:auto;white-space:pre-wrap;word-break:break-word;font-size:14px;position:relative}
.md :not(pre)>code{background:#efe4d2;padding:1px 5px;border-radius:5px;font-size:.9em}
.md hr{border:0;border-top:2px dashed var(--line);margin:1.5em 0}
.tbl{overflow-x:auto;margin:1em 0;-webkit-overflow-scrolling:touch}
.md table{border-collapse:collapse;width:100%;font-size:14.5px;min-width:720px}
.md td:first-child,.md th:first-child{white-space:nowrap}
.md table code{word-break:normal;overflow-wrap:normal}
.md th,.md td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
.md th{background:#FF7A1A24}
.small{font-size:15px;color:var(--muted)}
.prompt{display:flex;gap:10px;align-items:baseline;border-top:2px solid var(--line);padding-top:14px}
.pn{flex:none;display:inline-grid;place-items:center;min-width:34px;height:34px;padding:0 6px;border-radius:10px;background:var(--or);color:var(--night);font-weight:900;font-size:15px}
.copy{position:absolute;top:8px;right:8px;background:var(--sable);border-color:var(--sable);padding:3px 9px;font-size:13px}
.md pre.hascopy{padding-top:40px}
.pub{display:grid;grid-template-columns:minmax(0,360px) minmax(0,1fr);gap:clamp(18px,4vw,40px);align-items:start}
.pub video{width:100%;max-height:78vh;aspect-ratio:9/16;background:#000;border-radius:18px;display:block}
.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin:0 0 14px}
.card h3{margin:0 0 8px;font-size:19px}
audio{width:100%}
.vo p{margin:.5em 0;font-size:17px}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(170px,45%),1fr));gap:14px;margin-bottom:22px}
.gal figure{margin:0}.gal img{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:14px;display:block;background:#ddd}
.gal figcaption{font-size:14px;margin-top:6px;font-weight:600}
.keys{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:14px;margin:0 0 20px}
.keys .card{margin:0;border-left:5px solid var(--vert)}
.keys ul{margin:0;padding-left:18px}
.keys li{margin:3px 0}
.qui{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(18px,4vw,40px);align-items:start}
.qui video{width:100%;border-radius:16px;background:#000;display:block;aspect-ratio:16/9}
.verdict{display:inline-block;background:var(--or);color:var(--night);font-weight:900;padding:6px 14px;border-radius:10px;margin:0 0 14px}
.state li{margin:6px 0}
.ok{color:var(--vert);font-weight:800}.ko{color:#c4540a;font-weight:800}
footer{background:var(--night);color:#b9c3d6;font-size:14px}
@media (max-width:760px){.pub,.qui{grid-template-columns:1fr}.pub video{max-height:70vh;margin:0 auto;max-width:330px}body{font-size:15.5px}}
@media print{nav.toc{display:none}details.doc{break-inside:avoid}}
"""

JS = r"""
document.querySelectorAll('[data-toggle]').forEach(function(b){b.addEventListener('click',function(){
  var open=b.dataset.toggle==='open';
  document.querySelectorAll('#'+b.dataset.target+' details').forEach(function(d){d.open=open;});});});
document.querySelectorAll('.prompts pre').forEach(function(pre){
  var b=document.createElement('button');b.type='button';b.className='copy';b.textContent='Copier';
  b.addEventListener('click',function(){var t=pre.querySelector('code')?pre.querySelector('code').innerText:pre.innerText;
    if(navigator.clipboard){navigator.clipboard.writeText(t).then(function(){b.textContent='Copié';setTimeout(function(){b.textContent='Copier';},1500);},function(){});}});
  pre.classList.add('hascopy');pre.appendChild(b);});
if(location.hash){var t=document.querySelector(location.hash);if(t&&t.tagName==='DETAILS')t.open=true;}
var links=[].slice.call(document.querySelectorAll('nav.toc a'));
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){
  links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id);});}});},{rootMargin:'-40% 0px -55% 0px'});
  document.querySelectorAll('main>section[id]').forEach(function(s){io.observe(s);});}
"""


def tools(target):
    return (f'<div class="tools"><button type="button" data-toggle="open" data-target="{target}">Tout ouvrir</button>'
            f'<button type="button" data-toggle="close" data-target="{target}">Tout fermer</button></div>')


steps = re.findall(r"^\d\. \*\*(.+?)\*\*(.*)$", section_between(prog, "**Le parcours en 7 étapes", "**Pour qui"), re.M)
steps_html = "".join(f"<li>{esc(a)}{esc(b)}</li>" for a, b in steps)
assert len(steps) == 7

h, mn = divmod(total, 60)
NAV = [("programme", "Programme"), ("scripts", "Scripts"), ("bonus", "Bonus"), ("pub", "Pub"),
       ("visuels", "Visuels"), ("vente", "Vente"), ("accompagne", "Qui t'accompagne"), ("etat", "État")]
nav = "".join(f'<a href="#{i}">{esc(l)}</a>' for i, l in NAV)

page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Monte tes vidéos avec l'IA dans CapCut · dossier de la formation</title>
<meta name="description" content="Dossier complet de la formation « Monte tes vidéos avec l'IA dans CapCut » : programme, 28 scripts de leçons, 100 prompts, 4 fiches pratiques, pub, visuels, vente et état du projet.">
<style>{CSS}</style></head><body>
<header class="hero band"><div class="wrap">
<span class="kicker">Dossier de la formation · mis à jour le 23/12/2026</span>
<h1>Monte tes vidéos avec l'IA <em>dans CapCut</em></h1>
<p class="sub">Connecte l'IA à CapCut : elle monte pour toi, tu retouches, tu publies.</p>
<ul class="facts"><li><b>10</b> modules</li><li><b>{n_lessons}</b> leçons</li><li>≈ <b>{h} h {mn:02d}</b> de vidéo</li><li><b>100</b> prompts + <b>4</b> fiches pratiques</li></ul>
<div class="prices">
<div class="price main"><h2>Essentiel</h2><div class="now">15 000 FCFA<s>25 000</s></div><p>Les 28 leçons, les 100 prompts et les 4 fiches pratiques. Accès à vie.</p></div>
<div class="price"><h2>Premium</h2><div class="now">30 000 FCFA<s>50 000</s></div><p>Tout l'Essentiel + la correction personnalisée de ta vidéo finale par Fabrice, sous 3 jours ouvrés.</p></div>
</div>
<div class="dates">Lancement du lundi 18 au dimanche 31 janvier 2027<span>Prix de lancement jusqu'au 31 janvier 2027 inclus, puis 25 000 / 50 000 FCFA dès le 1er février · vente sur Chariow, Mobile Money ou carte · pas de remboursement</span></div>
</div></header>
<nav class="toc" aria-label="Sommaire"><div class="wrap">{nav}</div></nav>
<main>

<section class="band" id="programme"><div class="wrap">
<h2>Programme</h2>
<p class="intro">10 modules (0 à 9), {n_lessons} leçons vidéo de 6 à 14 minutes, environ {h} h {mn:02d} au total. Source : <code>formation/01_PROGRAMME.md</code>.</p>
<ol class="steps">{steps_html}</ol>
<div class="grid">{''.join(prog_html)}</div>
<div style="margin-top:20px">
<details class="doc"><summary>Promesse, public et honnêteté</summary><div class="md">{md(prog_intro.split("**Le parcours en 7 étapes")[0] + "**Pour qui" + prog_intro.split("**Pour qui", 1)[1], 1)}</div></details>
<details class="doc"><summary>Bonus, offres et prix</summary><div class="md">{md(prog_offres, 1)}</div></details>
</div>
</div></section>

<section class="band" id="scripts"><div class="wrap">
<h2>Scripts des leçons</h2>
<p class="intro">Les {n_lessons} leçons rédigées mot à mot, prêtes pour le tournage. Clique sur une leçon pour lire son script. Source : <code>formation/02_SCRIPTS_LECONS.md</code>.</p>
{tools("scripts")}
{''.join(script_html)}
</div></section>

<section class="band" id="bonus"><div class="wrap">
<h2>Bonus</h2>
<p class="intro">Inclus dès l'offre Essentiel : les 100 prompts pour monter avec l'IA dans CapCut, et 4 fiches pratiques. Sources : <code>formation/07_BONUS_100_PROMPTS.md</code> et <code>formation/ressources/</code>.</p>
{tools("bonus")}
<h3 class="modh">100 prompts pour monter avec l'IA dans CapCut</h3>
{''.join(bonus_html)}
<h3 class="modh">4 fiches pratiques</h3>
{''.join(res_html)}
</div></section>

<section class="band" id="pub"><div class="wrap">
<h2>La pub</h2>
<p class="intro">La publicité verticale à booster, en motion design (v4) : animations faites par code sur les 6 images d'Awa, avec la voix clonée « Voix Fabrice ». Trois autres débuts (accroches B, C, D) servent à tester ce qui attire le plus.</p>
<div class="pub">
<video controls preload="metadata" playsinline src="../formation/montage/pub_motion_v4_musique.mp4" poster="../formation/images/06_appel_action.jpg"></video>
<div>
<div class="card"><h3>Vidéo principale (v4, motion design)</h3><p><code>formation/montage/pub_motion_v4.mp4</code> · 1080×1920 · 36 s. Version simple validée par le directeur : <code>pub_monte_ia_capcut_v3.mp4</code>. Écran final : « PRIX DE LANCEMENT », 15 000 FCFA au lieu de 25 000, et la mention « Ordinateur nécessaire · Connexion selon ton pays et ta version de CapCut · Méthode sans connecteur incluse ».</p></div>
<div class="card"><h3>Voix off seule</h3><audio controls preload="metadata" src="../formation/audio/promo_voix_off_Fabrice_v3.mp3"></audio><p class="small"><code>formation/audio/promo_voix_off_Fabrice_v3.mp3</code> · « Voix Fabrice » (ElevenLabs) · 34 s</p></div>
<div class="card"><h3>Accroches à tester (A/B)</h3><p class="small">Début en voix gratuite Piper « Tom », puis la suite avec « Voix Fabrice ».</p><p><b>B</b> · <a href="../formation/montage/pub_motion_v4_accroche_B.mp4">pub_motion_v4_accroche_B.mp4</a></p><p><b>C</b> · <a href="../formation/montage/pub_motion_v4_accroche_C.mp4">pub_motion_v4_accroche_C.mp4</a></p><p><b>D</b> · <a href="../formation/montage/pub_motion_v4_accroche_D.mp4">pub_motion_v4_accroche_D.mp4</a></p></div>
<div class="card vo"><h3>Texte de la voix off</h3>{voix_html}<p class="small">Source : <code>formation/03b_VOIX_OFF_promo.txt</code></p></div>
</div></div>
</div></section>

<section class="band" id="visuels"><div class="wrap">
<h2>Visuels</h2>
<p class="intro">Les 7 images réalistes déjà produites (Awa, personnage récurrent). Touche une image pour l'ouvrir en grand. Les visuels V1 à V17 sont décrits dans la fiche ci-dessous ; aucune génération payante sans accord de Fabrice.</p>
<div class="gal">{gal}</div>
<details class="doc"><summary>Fiche visuels complète : charte, personnages, V1 à V17, prompts</summary><div class="md">{md(vis, 1)}</div></details>
</div></section>

<section class="band" id="vente"><div class="wrap">
<h2>Vente</h2>
<p class="intro">Boutique Chariow (produit « Cours »), paiement Mobile Money ou carte. Sources : <code>formation/05_COMMUNICATION.md</code> et <code>formation/06_MARKETING.md</code>.</p>
<div class="keys">
<div class="card"><h3>L'offre</h3><ul><li>Essentiel : 15 000 FCFA au lieu de 25 000</li><li>Premium : 30 000 FCFA au lieu de 50 000, correction par Fabrice sous 3 jours ouvrés</li><li>Prix de lancement jusqu'au 31/01/2027 inclus</li><li>Accès à vie, pas de remboursement (écrit avant l'achat)</li><li>Commission Chariow : 15 % (12 750 / 25 500 FCFA reçus)</li></ul></div>
<div class="card"><h3>Le tunnel</h3><ul><li>Pubs Meta et TikTok, posts, statuts → bouton « En savoir plus »</li><li>Page produit Chariow → paiement (pays → Mobile Money ou carte)</li><li>Espace client portal.chariow.com → « Commence ici » (100 prompts + 4 fiches)</li><li>Support : e-mail de service client de la boutique, messages privés Facebook / Instagram</li></ul></div>
<div class="card"><h3>Pays et paiement</h3><ul><li>Ordre de priorité : Cameroun, Côte d'Ivoire, Mali, Burkina Faso, Togo, Bénin</li><li>Un pays dont le paiement n'est pas vérifié à l'écran n'est pas ciblé (Togo : le plus incertain)</li><li>Recevoir l'argent : portefeuille Axa Zara → MTN Mobile Money si proposé, sinon un autre Mobile Money</li></ul></div>
<div class="card"><h3>Boost et règles</h3><ul><li>Meta : objectif Trafic, 2 ensembles (60 % Cameroun + Côte d'Ivoire, 40 % les 4 autres)</li><li>TikTok : Promote, J3 à J7</li><li>Budget fixé par Fabrice au lancement (exemple de départ : 21 000 FCFA en semaine 1, plafond 56 000)</li><li>Pas de fausse urgence : compte à rebours seulement sur Chariow, du 25 au 31/01</li><li>Aucun numéro de téléphone affiché</li></ul></div>
</div>
<h3 class="modh">Calendrier de lancement : du lundi 18 au dimanche 31 janvier 2027</h3>
<div class="md">{md(plan14)}</div>
{tools("vente")}
<details class="doc"><summary>Publications organiques jour par jour (05)</summary><div class="md">{md(cal05, 1)}</div></details>
<details class="doc"><summary>Page de vente Chariow : textes à copier (05)</summary><div class="md">{md(chariow_sans_qui, 1)}</div></details>
<details class="doc"><summary>Moyens de paiement par pays (06, §2.5)</summary><div class="md">{md(paiement, 1)}</div></details>
<details class="doc"><summary>Le tunnel de vente (06, §3)</summary><div class="md">{md(tunnel, 1)}</div></details>
</div></section>

<section class="band" id="accompagne"><div class="wrap">
<h2>Qui t'accompagne</h2>
<div class="qui">
<div class="md">{md(qui_body, 1)}</div>
<div>
<video controls preload="metadata" playsinline src="../formation/presentation/estunn_digit_pourquoi_j_ai_cree_la_page.mp4"></video>
<p class="small">Vidéo de présentation de Fabrice (38 s, avatar HeyGen avec filigrane).</p>
<details class="doc"><summary>Transcription de la vidéo</summary><div class="md">{md(transcription, 1)}</div></details>
</div></div>
</div></section>

<section class="band" id="etat"><div class="wrap">
<h2>État du projet et reste à faire</h2>
<p class="intro">Résumé du rapport du directeur général du 23/12/2026 (<code>formation/RAPPORT_DIRECTEUR.md</code>), complété par les fiches du même jour dans <code>formation/SUIVI_PRODUCTION.md</code>.</p>
<span class="verdict">Verdict global : À REPRENDRE</span>
<div class="keys">
<div class="card"><h3>Validé, bon pour production</h3><ul class="state">
<li><span class="ok">✓</span> Textes 01 à 07 et ressources : cohérents, honnêtes, sans groupe d'entraide</li>
<li><span class="ok">✓</span> Bonus 100 prompts, fiche couronne, modèle de plan de montage, checklist d'export : remettables</li>
<li><span class="ok">✓</span> Tournage possible : leçons 0.2, 1.1 à 1.3, 2.1, 2.2 (selon ton compte), 2.4, 3.x, 4.1, 4.2, 5.x à 7.x, 8.1, 8.3, 9.x</li>
<li><span class="ok">✓</span> Textes de vente (05), plan marketing (06), textes de pub (03, 03b)</li>
<li><span class="ok">✓</span> Décisions vérifiées : prix, dates, 6 pays, aucun numéro, compte à rebours du 25 au 31/01 sur Chariow seulement</li>
</ul></div>
<div class="card"><h3>Bloquants avant le lancement</h3><ul class="state">
<li><span class="ok">✓</span> Pub v3 validée par le directeur ; pub v4 en motion design et accroches B, C, D livrées le 23/12 (0 crédit), à valider</li>
<li><span class="ko">!</span> Script d'adaptation CapCut 10 et commandes exactes : les [À FINALISER] du guide des connecteurs et des leçons 2.3, 4.3 et 8.2 (avec Claude Code sur le PC de Fabrice)</li>
<li><span class="ko">!</span> Tests restants du chemin B : add_image, add_audio, add_video_keyframe, add_subtitle</li>
<li><span class="ko">!</span> 1 ou 2 vidéos de référence (leçon 4.2 et atelier)</li>
<li><span class="ko">!</span> Tournage et mise en ligne des 28 leçons sur Chariow, « Commence ici », test d'achat complet</li>
</ul></div>
<div class="card"><h3>À fournir ou valider par Fabrice</h3><ul class="state">
<li>Leçon 0.1 : voix off à régénérer avec « Voix Fabrice » (coût annoncé avant) ou texte dit face caméra</li>
<li>Photo réelle, et orthographe « Estunn Digit » à confirmer</li>
<li>Format du retour Premium et nombre d'allers-retours</li>
<li>Moyens de paiement à confirmer à l'écran pour chaque pays ; vérification d'identité et retrait test de 1 $</li>
<li>Support Chariow : « pas de remboursement », fuseau du compte à rebours, aucun numéro affiché quand les champs téléphone sont vides</li>
<li>Codes promo : aucun pendant le lancement ?</li>
<li>Message 3 de 05 (partage dans les groupes d'autres personnes, J6) : le garder ?</li>
</ul></div>
<div class="card"><h3>Déjà tranché le 23/12/2026</h3><ul class="state">
<li><span class="ok">✓</span> Pas de groupe d'entraide : remplacé par les 4 fiches pratiques</li>
<li><span class="ok">✓</span> Support : e-mail de service client de la boutique et messages privés</li>
<li><span class="ok">✓</span> Correction Premium sous 3 jours ouvrés</li>
<li><span class="ok">✓</span> Budget pub : fixé par Fabrice lui-même au lancement</li>
<li><span class="ok">✓</span> Bloc « Qui t'accompagne » écrit depuis la vidéo de Fabrice</li>
<li><span class="ok">✓</span> Cette page de consultation : reconstruite</li>
</ul></div>
</div>
<p class="small">À vérifier le jour J : la disponibilité de CapCut dans ChatGPT sur ton compte (aujourd'hui États-Unis seulement), le prix de CapCut Pro et les couronnes chez toi, les noms de menus de CapCut 10.</p>
</div></section>
</main>
<footer class="band"><div class="wrap">
<p>« Monte tes vidéos avec l'IA dans CapCut » · formation indépendante, non affiliée à CapCut, ByteDance, OpenAI ou Anthropic. CapCut est une marque de ses propriétaires respectifs.</p>
<p>Page construite à partir des documents de <code>formation/</code>. Les médias sont lus depuis <code>../formation/</code> : garde les deux dossiers côte à côte.</p>
</div></footer>
<script>{JS}</script>
</body></html>
"""
OUT.write_text(page, encoding="utf-8")
print("écrit", OUT, len(page.encode()), "octets")
