---
name: montage-danxome-tche
description: Monter une vidéo verticale (Reels, TikTok, Shorts, statut) pour le média Danxomè Tché à partir de clips bruts, dans le style de reportage d'événement validé (habillage fixe avec logos, titre en trois niveaux, date et lieu, réseaux sociaux à droite, bandeau slogan, musique douce composée, voix gardées seulement là où on parle). À utiliser dès que l'utilisateur envoie des vidéos (.mov, .mp4) à monter, demande un montage, un reportage, un « reel », une vidéo pour les réseaux, ou dit « monte-moi ça », même sans citer ce skill.
---

# Montage vidéo — style Danxomè Tché

Ce skill reproduit le style validé sur la vidéo « Atelier de dessin — Carnaval Kaleta » (décembre 2026), elle-même construite d'après une vidéo de référence de reportage d'événement envoyée par l'utilisateur. Réponds à l'utilisateur en français.

## Identité du média (fixe)

- **Nom** : Danxomè Tché — slogan « Le Bénin qui **avance**, vu de l'intérieur » (« avance » en or).
- **Logo** : `assets/danxome-logo-sans-slogan.png` (fond transparent, pour l'écran) ; `assets/danxome-logo-complet.png` (avec slogan) ; `assets/danxome-logo-original.png` (fond blanc, pour l'écran de fin blanc).
- **Réseaux** : Facebook, TikTok, Instagram, YouTube, même nom partout : `@danxometche`. Si l'utilisateur donne une autre orthographe, corrige `MARQUE` dans `scripts/habillage.js`.
- **Couleurs** : or `#F2B544` / `#D8922A`, bordeaux `#7B1C2C`, fond sombre `#2a0f17`. Police : Inter (Light, Medium, Bold, Black).

## Grammaire visuelle (tirée de la référence)

Vertical 1080×1920, 30 i/s. Un **habillage fixe** reste sur tous les plans :

1. Haut gauche : logo Danxomè Tché (léger contour blanc pour rester lisible).
2. Haut droit : logo de l'événement ou du partenaire (même contour). S'il n'y en a pas, un texte court.
3. Côté droit : fine ligne verticale, `@danxometche` écrit à la verticale, icônes TikTok, YouTube, Instagram, Facebook.
4. Bas : dégradé sombre bordeaux, puis le **titre en trois niveaux** : surtitre fin (« Atelier de dessin »), titre très gras en majuscules (« CARNAVAL KALETA »), puis une étiquette or sur fond bordeaux (« École Le Joyeux Lutin »).
5. Sous le titre : ligne d'informations avec icônes calendrier et lieu.
6. Tout en bas : bandeau blanc avec le slogan.
7. Quand quelqu'un parle : **bandeau en deux lignes** à gauche, au-dessus du titre : étiquette blanche sur bordeaux (nom, ou « Thème du carnaval »), puis texte bordeaux sur blanc (fonction, ou la phrase dite). Il apparaît 1 s après le début du plan.

Rythme : plans de 3,5 à 5 s en **coupes franches** (pas de transitions fantaisie), fondu au noir de 0,4 s à l'ouverture. Ouverture sur l'affiche ou le lieu, puis un plan qui situe (tableau, banderole), puis l'action, puis les moments de parole, et la **fin sur les applaudissements**. Écran de fin blanc de 3,5 s : logo Danxomè Tché, logo de l'événement, dates et lieu, puis `@danxometche · Facebook · TikTok · Instagram · YouTube`.

Son : **musique douce composée** (`scripts/musique.py`, sans droits) sous tout le film. Les **voix sont coupées** partout, sauf sur les plans où on parle du sujet (thème, discours, interview) : la musique y descend très bas. Sur les applaudissements, la musique remonte à mi-niveau. Volume final normalisé (−15 LUFS).

## Déroulé

Travaille dans le dossier scratchpad de la session, jamais dans le dépôt : les vidéos contiennent souvent des enfants, ne les commite pas et ne les envoie à aucun service extérieur (tout se fait ici avec ffmpeg).

1. **Installer** (une fois par session) : `bash scripts/installer.sh <dossier_travail>`. Cela crée un environnement Python (Pillow, SciPy, sherpa-onnx) et télécharge le modèle Whisper « small » depuis GitHub (≈ 640 Mo ; HuggingFace est bloqué par le réseau, GitHub fonctionne).
2. **Inventaire** : `bash scripts/inventaire.sh <dossier_clips> <dossier_travail>`. Affiche la durée, la résolution, le HDR et les pistes audio de chaque clip, et produit une planche contact `planche.png` (3 images par clip). **Regarde la planche** avec Read pour comprendre le contenu.
3. **Transcription** : `<venv>/bin/python -I scripts/transcrire.py <modele> <clips...>`. Donne le texte entier et par tranches de 3 s, ce qui sert à repérer qui parle, du thème, des discours et des « (Applaudissements) ».
4. **Logos fournis** : si un logo a un fond blanc, `<venv>/bin/python -I scripts/detourer_logo.py <entrée> <sortie.png>`. Ce script retire seulement le blanc relié au bord et les zones blanches pleines, et garde les fins traits blancs du dessin. Vérifie d'abord si le PNG est **déjà transparent** (`ffprobe … pix_fmt` = rgba) : dans ce cas, ne le détoure pas, recadre-le simplement.
5. **Fiche du projet** : copie `exemples/kaleta/projet.json` et `exemples/kaleta/plan.txt` dans le dossier de travail et adapte-les (voir le format ci-dessous). Choisis les meilleurs passages d'après la planche et la transcription.
6. **Montage** : `python3 scripts/monter.py <projet.json> <plan.txt> <dossier_travail>`. Il produit l'habillage, les segments, la musique et le mixage, ainsi que `controle.png` (6 images du résultat). **Regarde `controle.png`** avant de livrer.
7. **Livrer** avec SendUserFile (`display: render`), puis résumer en français : le déroulé avec les minutages, ce qui a été supposé et ce qu'il faut vérifier (orthographe des noms, textes en langue locale, nom de compte).

## Format des fichiers

`plan.txt`, une ligne par plan : `fichier  début  durée  son  légende`
- `son` : `coupe` (musique seule), `voix` (on garde la voix, musique très basse), `ambiance` (on garde le son, musique à mi-niveau, par exemple applaudissements).
- `légende` : `-`, ou la clé d'une entrée de `legendes` dans `projet.json`.
- Les lignes qui commencent par `#` sont ignorées.

`projet.json` : `dossier_clips`, `sortie`, `habillage` (surtitre, titre, etiquette, date, lieu, logo_evenement ou texte_evenement), `legendes` (clé → etiquette + texte), `fin` (logo_evenement, lignes), `musique` (niveaux, optionnels). Les chemins relatifs sont résolus par rapport au fichier `projet.json`. `date` accepte du HTML simple, par exemple `Mardi 1<sup>er</sup> décembre 2026`.

## Pièges connus

- **iPhone** : les clips sont en HDR HLG (`arib-std-b67`). `monter.py` les convertit en SDR BT.709 (zscale + tonemap hable), sinon ils paraissent délavés. Ils ont aussi souvent une piste audio spatiale `apac` illisible : `monter.py` prend automatiquement la piste AAC.
- Toujours passer `-nostdin` à ffmpeg dans les boucles `while read`, sinon ffmpeg avale la liste des plans.
- Ne jamais reprendre le logo, le compte ou le hashtag d'un autre média vu dans une référence : on reprend la mise en page, pas la marque.
- Quand un mot de l'utilisateur est ambigu (par exemple « enlever le trait »), choisis l'interprétation la plus probable, dis-la clairement et propose l'autre.
