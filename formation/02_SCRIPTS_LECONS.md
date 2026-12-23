# Scripts complets des leçons : « Monte tes vidéos avec l'IA dans CapCut »
### Connecte l'IA à CapCut : elle monte pour toi, tu retouches, tu publies

*Version complète, mot à mot. Rédigée le 16 décembre 2026. CapCut, ChatGPT, Claude et les connecteurs changent souvent : avant chaque tournage, vérifie les menus, la disponibilité dans ton pays et les fonctions qui portent la couronne le jour J.*

---

## Mode d'emploi pour le tournage

- **Légende :** 🎥 = face caméra · 🖥️ = enregistrement d'écran (ordinateur ou téléphone) · ✍️ = texte à afficher à l'écran
- **Face caméra :** téléphone à hauteur des yeux, lumière de fenêtre devant toi, micro-cravate si possible.
- **Écran ordinateur :** OBS Studio (gratuit) ou l'enregistreur du système. Grossis le curseur de la souris. **Écran téléphone :** enregistreur intégré, affichage des appuis activé si possible.
- **Texte à dire :** tout ce qui suit « 🎥 Texte » se lit tel quel. Tu peux reformuler avec tes mots : reste naturel.
- **Étapes cliquables :** numérotées pour être montrées clic par clic. Elles décrivent l'action. **Les noms des boutons et des menus peuvent varier** selon la version, l'appareil, la langue et le pays : montre-les tels qu'ils apparaissent le jour du tournage.
- **Notes de production** (en italique, entre crochets) : à ne pas lire. Les détails du chemin B (connecteur VectCutAPI, chemin des brouillons, étape d'adaptation pour CapCut 10) ont été testés sur le PC de Fabrice le 19/12/2026 avec CapCut 10.0.0.4298. Les passages marqués **[À CONFIRMER SUR LE PC]** restent à vérifier le jour du tournage ; les passages **[À FINALISER : …]** attendent une commande exacte qui sera fournie avec le guide d'installation : ne rien inventer à la place.
- **Règle « couronne » :** on ne dit jamais « cette fonction est gratuite ». On dit « regarde s'il y a la couronne ou le badge Pro chez toi », et on donne toujours le **plan B gratuit**.
- **Règle « connecteurs » :** on présente toujours le chemin officiel (ChatGPT + CapCut, selon pays), le chemin communautaire (Claude + connecteur MCP, non officiel) et le chemin universel (recette de montage). On rappelle de **vérifier que le brouillon s'ouvre** et de **garder une copie de ses fichiers**.
- **Projet fil rouge :** l'élève fait monter par l'IA sa propre vidéo au fil des modules. Au Module 8, on fait monter la publicité de la formation (6 images d'Awa, dossier `images/`, + voix off).
- **Repère :** 28 leçons, environ 4 h 27, identiques au programme (01_PROGRAMME.md).

---

# MODULE 0 : BIENVENUE

## Leçon 0.1 : Démo, je donne mes rushes à l'IA, elle monte dans CapCut
**Durée :** 6 min
**Objectif :** montrer dès la première minute le résultat promis (l'IA prépare le montage dans CapCut), donner envie et poser les limites honnêtes.

🖥️ *Ouvrir sur l'écran de l'ordinateur, sans introduction. On voit : un dossier avec 6 rushes et une voix off ; une conversation avec l'IA où l'on envoie le script et le prompt de montage ; l'IA qui répond « projet créé » ; puis CapCut qui s'ouvre avec le projet monté dans la timeline. Accélérer les temps d'attente. Finir sur la vidéo exportée, plein écran, 15 secondes.*

*[Note de production : la démo doit être réelle (vrai montage fait par l'IA, filmé à l'écran), pas reconstituée. Voix off de cette leçon : texte de `02b_VOIX_OFF_lecon_0-1.txt`. Le fichier `formation/audio/lecon_0-1_voix_off_Fabrice.mp3` lit l'ancien texte : ne pas l'utiliser ; nouvelle génération « Voix Fabrice » seulement après annonce du coût et accord de Fabrice (ou lecture face caméra par Fabrice).]*

🎥 **Texte :**

Regarde bien ce qui vient de se passer.

Dans ce dossier, j'avais mes vidéos brutes, celles que j'ai filmées avec mon téléphone. Et ma voix off.

J'ai écrit à l'intelligence artificielle ce que je voulais. Mon script. Et comment je voulais que ma vidéo soit montée : l'ordre des plans, le rythme, les textes, la musique.

L'IA a analysé mes fichiers. Et elle a préparé le montage, directement dans CapCut.

Quand j'ouvre CapCut, le projet est là. Les plans sont dans la timeline. Je n'ai plus qu'à vérifier, retoucher deux ou trois choses, ajouter mes sous-titres, et exporter.

Bienvenue dans la formation « Monte tes vidéos avec l'IA dans CapCut ».

Tu as sûrement déjà vu des formations qui te disent : « l'IA crée ta vidéo à ta place ». Ici, c'est autre chose. Ici, l'IA monte TES vidéos. Avec ton visage, tes produits, ta boutique. Parce que c'est ça qui fait vendre.

Peut-être que tu vends des pagnes, des cosmétiques, des plats, des services. Peut-être que tu es formateur, ou que tu veux faire grandir ta page TikTok ou Facebook. Tu filmes déjà avec ton téléphone. Mais au moment de monter, tu bloques. C'est long, c'est compliqué, tu ne sais pas par où commencer.

Dans cette formation, je te montre, étape par étape, comment connecter une IA à CapCut. Comment écrire ton script. Comment écrire le prompt de montage. Comment envoyer tes vidéos à l'IA. Et comment ouvrir le projet dans CapCut pour le retoucher toi-même, avec les outils d'IA de CapCut : sous-titres automatiques, nettoyage du son, recadrage.

✍️ *Afficher : 1. Connecter · 2. Script · 3. Prompt · 4. Envoyer · 5. L'IA monte · 6. Tu retouches · 7. Tu publies*

🎥 **Texte :**

Je vais être honnête avec toi dès le début, parce que c'est important.

Il y a plusieurs façons de connecter l'IA à CapCut. Il y a une façon officielle, avec ChatGPT, qui n'est pas encore disponible dans tous les pays. Il y a une façon avec Claude, grâce à un outil créé par la communauté, qui marche sur ordinateur mais qui n'est pas officiel. Et si aucune des deux ne marche chez toi, je te montre une troisième façon, qui marche partout : l'IA te dicte le montage, et tu l'exécutes dans CapCut en quelques minutes.

Donc personne n'est laissé de côté.

Et dans CapCut, certaines fonctions sont gratuites, d'autres sont payantes. Je t'apprendrai à les reconnaître, et je te donnerai toujours une solution gratuite.

Pour la connexion, il te faudra un ordinateur. Pour filmer et pour certaines retouches, ton téléphone suffit.

Installe-toi. On se retrouve dans la leçon suivante.

**🎯 Exercice :** choisis une vidéo que tu veux faire monter par l'IA pendant la formation (présentation de produit, témoignage, conseil). Rassemble dans un dossier sur ton ordinateur 4 à 8 rushes pour cette vidéo. Écris en une phrase ce que tu veux que les gens fassent après l'avoir vue.

---

## Leçon 0.2 : La méthode en 7 étapes, et ce qui est officiel ou non
**Durée :** 7 min
**Objectif :** comprendre le rôle de l'IA, de CapCut et de l'élève, connaître les 7 étapes et les limites réelles des outils.

🎥 **Texte :**

Avant de toucher aux outils, je te donne la méthode. Si tu la comprends, tu ne seras jamais perdu, même quand les applications changent leurs boutons.

✍️ *Afficher les 7 étapes en colonne, et colorer : étapes 2-3-4-5 = « l'IA », étapes 1-6-7 = « toi + CapCut »*

🎥 **Texte :**

Étape un : connecter. On relie une IA à CapCut, une seule fois. Ensuite, c'est fait.

Étape deux : le script. L'IA t'aide à écrire ce que tu vas dire. Court, naturel, qui accroche.

Étape trois : le prompt de montage. C'est ta commande au monteur. Comme si tu parlais à un vrai monteur : « mets ce plan en premier, coupe les silences, change d'image toutes les trois secondes, ajoute le prix à la fin ».

Étape quatre : envoyer. Tu donnes à l'IA tes vidéos brutes, ta voix off, tes photos. Et si tu veux, une vidéo de référence : une vidéo dont tu aimes le style, pour que l'IA s'en inspire.

Étape cinq : l'IA analyse et monte. Elle prépare un projet. Et ce projet apparaît dans CapCut.

Étape six : tu retouches. Tu ouvres le projet dans CapCut et tu finis le travail : les sous-titres automatiques, le son, le cadrage, la couleur. Là aussi, CapCut a des outils d'IA qui vont très vite.

Étape sept : tu exportes et tu publies.

Retiens cette phrase : l'IA fait le brouillon, toi tu fais la finition. L'IA fait le gros du travail. Ce qui reste, c'est ce qui rend ta vidéo vraiment bonne. Et c'est toi qui décides. Toujours.

✍️ *Afficher : L'IA fait le brouillon. Toi, tu fais la finition.*

🎥 **Texte :**

Maintenant, mise au point. Tu vas entendre beaucoup de choses fausses sur internet.

Un : ChatGPT ne fabrique pas de vidéo. Son ancien outil vidéo, qui s'appelait Sora, a été fermé. Quand on connecte ChatGPT à CapCut, ChatGPT discute avec toi, et c'est CapCut qui monte.

Deux : Claude non plus ne fabrique pas de vidéo. Mais avec un connecteur, il peut préparer un projet CapCut sur ton ordinateur.

Trois : la connexion officielle, l'application CapCut dans ChatGPT, a été lancée d'abord aux États-Unis, et surtout sur l'application ChatGPT pour ordinateur. Elle n'est peut-être pas encore disponible chez toi.

Quatre : le connecteur pour Claude est un outil communautaire. Ça veut dire qu'il a été créé par des développeurs, pas par CapCut. Il peut très bien marcher, mais il dépend de ta version de CapCut, et il peut arrêter de marcher après une mise à jour. C'est pour ça que je te montre aussi le chemin universel, qui marche partout.

✍️ *Afficher : Officiel = ChatGPT + CapCut (selon pays) · Communautaire = Claude + connecteur (non officiel) · Universel = la recette de montage (partout)*

🎥 **Texte :**

Comment suivre cette formation ? Une leçon, un exercice, tout de suite. Garde ta vidéo fil rouge, elle va s'améliorer à chaque module. Et si ton écran ne ressemble pas exactement au mien, pas de panique : les noms des boutons peuvent varier. Cherche l'action, pas le mot exact. Et si tu bloques, écris-moi : par l'e-mail du service client de la boutique, ou en message privé sur Facebook ou Instagram.

**🎯 Exercice :** recopie les 7 étapes sur une feuille et colle-la à côté de ton écran. Ouvre l'assistant de ton choix et envoie-lui ce message, pour qu'il te connaisse :

```
Bonjour ! Je vais apprendre à faire monter mes vidéos par l'IA dans CapCut.
Mon activité : [TON ACTIVITÉ, EXEMPLE : je vends des jus naturels à Abidjan]
Mes clients : [QUI ILS SONT]
Ce que je veux que les gens fassent après mes vidéos : [EXEMPLE : m'écrire sur WhatsApp]
Retiens ces informations pour la suite. Réponds-moi toujours en français simple, avec des phrases courtes.
```

---

# MODULE 1 : PRÉPARER TON POSTE DE MONTAGE

## Leçon 1.1 : Installer CapCut sur ordinateur (et téléphone) et faire le tour de l'écran
**Durée :** 9 min
**Objectif :** installer CapCut depuis une source officielle, se connecter, reconnaître les zones de l'écran.

🎥 **Texte :**

Pour que l'IA puisse monter dans CapCut, il faut d'abord CapCut sur ton ordinateur. C'est là que les projets préparés par l'IA vont apparaître. On installe aussi la version téléphone, pratique pour filmer et retoucher.

Règle de sécurité numéro un : installe toujours CapCut depuis le site officiel ou le magasin officiel de ton téléphone. Jamais depuis un fichier envoyé sur WhatsApp, même si on te promet une version « Pro débloquée ». Ces fichiers peuvent contenir des virus et voler tes comptes.

🖥️ **Étapes (ordinateur) :**
1. Ouvre ton navigateur et va sur le site officiel de CapCut.
2. Télécharge la version pour ordinateur (Windows ou Mac).
3. Installe, puis ouvre CapCut.
4. Connecte-toi (compte Google, e-mail ou TikTok, selon ce qui est proposé).
5. Note la version de CapCut : en général dans le menu des paramètres ou « À propos ». Tu en auras besoin pour le connecteur, parce qu'il dépend de cette version. *[Note de production : montrer où se trouve le numéro de version le jour du tournage. Version testée chez Fabrice : 10.0.0.4298.]*

🖥️ **Étapes (téléphone) :**
1. Play Store (Android) ou App Store (iPhone), cherche « CapCut », vérifie l'éditeur officiel.
2. Installe, ouvre, connecte-toi avec le même compte que sur l'ordinateur.

🎥 **Texte :**

Maintenant, le tour de l'écran sur ordinateur. Je crée un nouveau projet.

✍️ *Afficher un schéma : 1. Médias et outils (gauche) · 2. Aperçu (centre) · 3. Réglages de l'élément sélectionné (droite) · 4. Timeline (bas)*

🎥 **Texte :**

À gauche, tes médias : c'est là que tu importes tes vidéos, et que tu trouves l'audio, le texte, les effets.

Au centre, l'aperçu : ta vidéo.

À droite, les réglages : quand tu cliques sur un élément, ses réglages s'affichent ici. Vidéo, audio, texte, vitesse.

En bas, la timeline, la ligne du temps. C'est là que les plans sont posés les uns après les autres. Et la petite barre verticale, c'est le curseur : tout ce que tu fais se passe à l'endroit du curseur.

Retiens : le curseur décide où, la sélection décide quoi.

Et deux raccourcis qui te sauveront la vie : Contrôle Z pour annuler (Commande Z sur Mac), et Contrôle Maj Z pour refaire. Tu t'es trompé ? Pas grave. N'aie pas peur d'essayer.

Sur téléphone, c'est la même logique : l'aperçu en haut, la timeline au milieu, la barre d'outils en bas. Quand tu touches un élément, la barre d'outils change pour te montrer ses outils.

Dernier point important : les brouillons. Chaque projet CapCut est enregistré sur ton ordinateur, dans un dossier de brouillons. C'est dans ce dossier que les projets préparés par Claude seront déposés, au chemin B.

Sur Windows, ce dossier se trouve en général ici. Je te l'affiche à l'écran, tu n'as pas besoin de le retenir par cœur.

✍️ *Afficher : C:\Users\<ton nom>\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\*

🎥 **Texte :**

« Ton nom », c'est le nom de ta session Windows. Et attention : le dossier AppData est caché. Si tu le cherches en cliquant dans l'explorateur, tu ne le verras pas forcément. L'astuce : ouvre l'explorateur de fichiers, clique dans la barre d'adresse en haut, colle le chemin, et appuie sur Entrée. Le dossier s'ouvre.

Dedans, tu vois un dossier par projet CapCut. Regarde, mais ne touche à rien : ne renomme pas, ne supprime pas, ne déplace pas.

Et une précision : ce chemin peut être changé dans les réglages de CapCut. Si toi ou quelqu'un d'autre l'avez changé, ton dossier sera ailleurs. Alors vérifie dans les réglages de CapCut, là où il parle de l'emplacement des brouillons, et note ton chemin exact quelque part.

🖥️ *Montrer : 1) les réglages de CapCut, l'emplacement des brouillons ; 2) l'explorateur de fichiers, le chemin collé dans la barre d'adresse, la liste des dossiers de projets. Flouter le nom de session si besoin. [À CONFIRMER SUR LE PC : nom exact de l'option dans les réglages de CapCut 10 et chemin sur Mac.]*

**🎯 Exercice :** installe CapCut sur ton ordinateur et ton téléphone. Crée un projet, importe un rush, déplace le curseur, sélectionne le clip, annule et refais une action. Note la version de CapCut et le chemin exact de ton dossier de brouillons.

---

## Leçon 1.2 : Gratuit ou Pro, repérer la couronne et toujours avoir un plan B
**Durée :** 7 min
**Objectif :** reconnaître une fonction Pro avant de l'utiliser et connaître les grandes alternatives gratuites.

🎥 **Texte :**

« Est-ce que CapCut est gratuit ? » La réponse honnête : CapCut a une version gratuite, déjà très complète, et une version payante, CapCut Pro.

Le problème, c'est que la frontière change souvent. Une fonction gratuite aujourd'hui peut devenir Pro le mois prochain. Gratuite sur téléphone, Pro sur la version web. Gratuite dans un pays, payante dans un autre. Même les sites spécialisés ne sont pas d'accord entre eux.

Alors je ne vais pas te donner une liste qui sera fausse dans trois mois. Je vais t'apprendre à vérifier toi-même.

🖥️ *Montrer les effets, les styles de texte, les modèles. Zoomer sur les couronnes et badges « Pro ».*

🎥 **Texte :**

Regarde. Ici, une petite couronne. Là, un badge « Pro ». C'est le signal : réservé à l'abonnement.

Si tu l'utilises sans abonnement, CapCut te laisse en général l'essayer. Mais au moment d'exporter, il te bloque : il te demande de t'abonner, ou de retirer l'élément.

Et attention : quand l'IA monte ton projet, elle peut parfois utiliser un effet ou un style Pro sans le savoir. Donc, quand tu ouvres un projet préparé par l'IA, ton premier réflexe : chercher les couronnes.

✍️ *Afficher : Couronne = Pro. Vérifie AVANT d'exporter, surtout sur un projet monté par l'IA.*

✍️ *Afficher le tableau :*

| Si c'est Pro chez toi… | Ton plan B gratuit |
|---|---|
| Sous-titres automatiques | Sous-titres tapés à la main (texte préparé par l'IA) |
| Suppression auto des silences | Couper à la main avec « Diviser » |
| Détourage / arrière-plan | Filmer devant un mur uni, ou recadrer serré |
| Recadrage auto 9:16 | Recadrer à la main dans l'aperçu |
| Réduction de bruit / voix | Réenregistrer au calme, ou outil externe gratuit dans ses limites |
| Effet, modèle, style Pro | Un élément sans couronne, ou un zoom fait avec les images clés |

🎥 **Texte :**

Il y a toujours une solution. Le Pro fait gagner du temps, il n'est pas obligatoire.

Et si un jour tu veux t'abonner ? CapCut Pro coûte environ vingt dollars par mois aux États-Unis. Chez toi, le prix peut être différent selon ton pays, ton appareil et les promotions. Le seul prix qui compte, c'est celui que tu vois dans ton application. Mon conseil : fais d'abord tes dix premières vidéos en gratuit.

**🎯 Exercice :** dans ton CapCut, trouve une couronne ou un badge Pro et fais une capture d'écran. Fais ensuite un export test de 5 secondes avec un élément sans couronne pour vérifier que tout passe.

---

## Leçon 1.3 : Ranger tes rushes, nommer tes fichiers, bons réglages d'export
**Durée :** 8 min
**Objectif :** organiser ses fichiers pour que l'IA les comprenne, et connaître les formats et réglages d'export.

🎥 **Texte :**

Cette leçon a l'air simple. Mais c'est elle qui fait que l'IA va bien monter, ou mal monter.

Pourquoi ? Parce que l'IA ne devine pas. Si tes fichiers s'appellent « VID_2026_1214_093512.mp4 », elle ne sait pas ce qu'il y a dedans. Si ton fichier s'appelle « 02-gros-plan-bouteille.mp4 », elle comprend tout de suite.

✍️ *Afficher : Mauvais nom : VID_2026_1214_093512.mp4 · Bon nom : 02-gros-plan-bouteille.mp4*

🎥 **Texte :**

Ma règle : un dossier par vidéo. Dedans, tous les fichiers, numérotés dans l'ordre où tu les imagines, avec deux ou trois mots qui disent ce qu'on voit. Zéro un, face caméra. Zéro deux, gros plan bouteille. Zéro trois, cliente qui goûte. Et la voix off : « voix-off.mp3 ». La musique : « musique.mp3 ».

🖥️ **Étapes :**
1. Crée un dossier au nom de ta vidéo, par exemple « jus-gingembre-pub ».
2. Copie dedans tes rushes depuis ton téléphone (câble USB, Google Drive, ou envoi à toi-même).
3. Renomme chaque fichier : numéro + description courte, sans accents ni espaces si possible (tirets à la place). C'est plus sûr pour les connecteurs.
4. Ajoute ta voix off et ta musique si tu les as.

🎥 **Texte :**

Maintenant, les formats. Pour presque tout, ce sera du 9:16, vertical : TikTok, Reels, Shorts, statut WhatsApp. Le 4:5 et le 1:1 pour le fil Facebook et Instagram. Le 16:9 pour YouTube classique. Tu préciseras toujours le format dans ton prompt de montage.

Et les réglages d'export, quand tu fabriques le fichier final :

✍️ *Afficher : Export conseillé = 1080p · 30 images/s · qualité recommandée*

🖥️ **Étapes :**
1. Clique sur « Exporter » en haut à droite.
2. Résolution : 1080p. Images par seconde : 30. Qualité ou débit : recommandé.
3. Choisis le dossier de destination, puis « Exporter ».

🎥 **Texte :**

Pourquoi pas 4K ? Le fichier devient énorme, et TikTok ou Facebook compressent de toute façon. 1080p, c'est le bon équilibre.

Et un conseil de sécurité : garde toujours une copie de tes rushes originaux ailleurs. Sur un disque, une clé, ou dans le cloud. Si un connecteur fait une erreur, tes fichiers originaux sont protégés.

**🎯 Exercice :** range les rushes de ta vidéo fil rouge dans un dossier, renomme chaque fichier avec un numéro et une description, et fais une copie de sauvegarde du dossier.

---

# MODULE 2 : CONNECTER L'IA À CAPCUT

## Leçon 2.1 : Les 3 chemins, officiel, communautaire, universel. Lequel pour toi ?
**Durée :** 8 min
**Objectif :** comprendre les trois façons de faire monter une vidéo par l'IA et choisir la sienne selon son pays, son ordinateur et son budget.

🎥 **Texte :**

On arrive au cœur de la formation : connecter l'IA à CapCut. Il y a trois chemins. Je te les présente, puis on les installe un par un dans les leçons suivantes.

✍️ *Afficher le tableau :*

| | Chemin A : officiel | Chemin B : communautaire | Chemin C : universel |
|---|---|---|---|
| **Outils** | App CapCut dans ChatGPT | Claude (app ordinateur) ou Claude Code + connecteur MCP CapCut | N'importe quelle IA + CapCut |
| **Qui monte ?** | CapCut, piloté depuis ChatGPT | Le connecteur crée un brouillon de projet CapCut sur ton PC | Toi, en suivant la recette de l'IA |
| **Disponibilité** | D'abord aux États-Unis, app ordinateur, selon pays | Partout, sur ordinateur, si ta version de CapCut est compatible | Partout, même sur téléphone |
| **Officiel ?** | Oui | Non (créé par la communauté) | Rien à installer |
| **Difficulté** | Facile | Moyenne (installation une fois + une étape de dépôt à chaque projet) | Facile |

🎥 **Texte :**

Chemin A, l'officiel. CapCut a lancé une application à l'intérieur de ChatGPT. Tu écris ce que tu veux, CapCut monte. C'est le plus simple. Mais c'est arrivé d'abord aux États-Unis, sur l'application ChatGPT pour ordinateur. Selon ton pays, tu ne la trouveras peut-être pas encore.

Chemin B, le communautaire. Claude peut utiliser ce qu'on appelle des connecteurs MCP. Un connecteur MCP, c'est un petit programme qui donne à Claude de nouveaux pouvoirs. Des développeurs ont créé des connecteurs pour CapCut : Claude peut alors créer un projet CapCut, un brouillon, directement sur ton ordinateur, avec tes plans, tes textes, ta musique. Tu ouvres CapCut, et le projet est là.

C'est très puissant. Mais je te dois trois vérités. Un : ce n'est pas un outil officiel de CapCut. Deux : il dépend de ta version de CapCut. Avec CapCut 10, par exemple, il faut une petite étape d'adaptation en plus, avec un script que je te fournis. Et après une mise à jour, ça peut arrêter de marcher, le temps qu'on le corrige. Trois : il faut toujours vérifier que le brouillon s'ouvre bien dans CapCut.

Chemin C, l'universel. Pas de connexion directe. Tu donnes ton script, tes fichiers et ton prompt à n'importe quelle IA, Claude, ChatGPT ou Gemini. Elle analyse et te rend une recette de montage précise : quel fichier, où couper, quel texte, quelle musique. Et tu l'exécutes dans CapCut. Ça prend dix minutes de plus, mais ça marche partout, même sur téléphone, même en gratuit.

✍️ *Afficher : Commence par le chemin qui marche chez toi. Garde toujours le chemin C en secours.*

🎥 **Texte :**

Alors, lequel choisir ? Fais ce petit test. Si tu as l'application ChatGPT sur ton ordinateur et que tu trouves CapCut dans ses applications, prends le chemin A. Sinon, si tu as un ordinateur et que tu es prêt à faire une petite installation une fois, prends le chemin B. Et dans tous les cas, apprends le chemin C. C'est ta roue de secours.

Et pour les abonnements : selon l'outil et le pays, certaines fonctions de connexion peuvent demander un compte payant. Vérifie dans ton compte avant de payer quoi que ce soit.

**🎯 Exercice :** réponds à ces 3 questions dans ton cahier : As-tu un ordinateur Windows ou Mac ? As-tu l'application ChatGPT pour ordinateur ? As-tu l'application Claude pour ordinateur ? Puis entoure le chemin que tu vas essayer en premier.

---

## Leçon 2.2 : Chemin A, l'app CapCut dans ChatGPT, pas à pas
**Durée :** 11 min
**Objectif :** trouver, connecter et tester l'application CapCut dans ChatGPT sur ordinateur, et savoir quoi faire si elle n'est pas disponible.

🎥 **Texte :**

On commence par le chemin officiel : CapCut dans ChatGPT. Il te faut l'application ChatGPT pour ordinateur, et ton compte CapCut.

🖥️ **Étapes :**
1. Télécharge l'application ChatGPT pour ordinateur depuis le site officiel d'OpenAI. Installe-la et connecte-toi.
2. Dans ChatGPT, va dans la partie des applications. Le nom peut varier : « Apps », « Applications », « Plugins », ou un bouton d'outils dans la zone de message.
3. Cherche « CapCut ».
4. Si elle apparaît : clique dessus, puis sur le bouton pour l'ajouter ou la connecter.
5. ChatGPT t'envoie vers CapCut pour te connecter. Connecte-toi avec ton compte CapCut.
6. Lis ce que tu autorises (accès à tes fichiers envoyés, création de projets). Valide seulement si tu es d'accord.
7. Reviens dans ChatGPT. CapCut apparaît maintenant comme application connectée.

🎥 **Texte :**

Et maintenant, le test. On fait un tout petit montage pour vérifier que la connexion marche.

```
Utilise CapCut pour monter une vidéo test verticale 9:16 de 10 secondes
avec ces 3 fichiers, dans cet ordre : [fichier 1, fichier 2, fichier 3].
Ajoute un texte au début : « Test réussi ».
Donne-moi ensuite le lien ou le moyen d'ouvrir le projet dans CapCut.
```

🖥️ *Envoyer les 3 fichiers avec le prompt. Montrer la réponse, puis l'ouverture du projet dans CapCut.*

🎥 **Texte :**

Regarde : la vidéo test est prête. [*Commenter le résultat.*] Je l'ouvre dans CapCut pour vérifier que je peux la modifier.

Selon ton compte, le résultat peut s'ouvrir dans CapCut en ligne, ou dans ton CapCut ordinateur via ton espace de projets. *[Note de production : montrer exactement où le projet apparaît le jour du tournage.]*

Trois limites à connaître :

Un : la durée des vidéos, le nombre de fichiers et les fonctions disponibles dépendent de ton compte ChatGPT et de ton compte CapCut. Certaines fonctions peuvent demander un abonnement.

Deux : tes fichiers sont envoyés en ligne. Il faut une bonne connexion, de préférence en wifi. Et n'envoie pas de vidéos privées ou confidentielles.

Trois : si CapCut n'apparaît pas dans les applications, c'est sûrement qu'elle n'est pas encore disponible dans ton pays ou sur ton compte. Ce n'est pas toi qui as fait une erreur. Dans ce cas, passe au chemin B ou au chemin C.

✍️ *Afficher : CapCut introuvable dans ChatGPT ? → Chemin B (Claude) ou Chemin C (recette).*

🎥 **Texte :**

Petit rappel : ce n'est pas ChatGPT qui fabrique la vidéo. ChatGPT comprend ta demande, et c'est CapCut qui monte. Et ce que l'IA monte, c'est TES fichiers.

**🎯 Exercice :** cherche l'application CapCut dans ton ChatGPT pour ordinateur. Si elle est disponible, connecte-la et fais le test de 10 secondes. Si elle ne l'est pas, note-le dans ton cahier et passe à la leçon suivante.

---

## Leçon 2.3 : Chemin B, Claude + un connecteur MCP CapCut, installation pas à pas
**Durée :** 14 min
**Objectif :** installer le connecteur communautaire VectCutAPI pour Claude (application ordinateur) ou Claude Code, comprendre l'étape d'adaptation nécessaire avec CapCut 10, déposer un brouillon sans risque et vérifier qu'il s'ouvre.

*[Note de production : testé sur le PC de Fabrice le 19/12/2026 avec CapCut 10.0.0.4298 (détails dans SUIVI_PRODUCTION.md). Connecteur : VectCutAPI, version figée e19f9824d1, installé dans un dossier à part avec un Python isolé (venv). Résultat : la sortie brute du connecteur apparaît dans la liste de CapCut avec une durée de 0 s et ne s'ouvre pas ; la version passée par le script d'adaptation (deposer_test.py) s'ouvre, et CapCut la réenregistre avec tout son contenu (9:16, 12 s, 3 clips, titre). Pendant le test, le serveur MCP a été lancé à part : la déclaration permanente dans l'application Claude et dans Claude Code n'a pas encore été testée. Ne pas tourner cette leçon avant d'avoir remplacé les passages [À FINALISER].]*

🎥 **Texte :**

Le chemin B, c'est celui qui donne l'effet « waouh » : tu parles à Claude, et un projet CapCut apparaît sur ton ordinateur.

Le connecteur que je te montre s'appelle VectCutAPI. Je l'ai testé moi-même, sur mon ordinateur, avec CapCut version dix. Et je vais te dire ce qui marche, mais aussi ce qui ne marche pas tout seul.

Les règles d'abord. Ce connecteur n'est pas officiel : il a été créé par un développeur de la communauté, pas par CapCut. Il est gratuit, et son code est public. Il ne demande ni compte, ni clé, ni carte bancaire. Mais il dépend de ta version de CapCut. Et à la fin, il faut toujours vérifier que le brouillon s'ouvre. Si à un moment ça bloque, pas de panique : le chemin C marche toujours, et tu peux m'écrire par l'e-mail du service client ou en message privé.

Règle de sécurité : un connecteur, c'est un programme qui tourne sur ton ordinateur. Installe uniquement celui que je te montre, depuis sa vraie page, et jamais un fichier reçu par message. Attention : sur internet, il existe beaucoup de copies avec des noms qui se ressemblent. Vérifie bien l'adresse.

✍️ *Afficher : github.com/sun-guannan/VectCutAPI · gratuit · non officiel · aucun compte, aucune clé*

✍️ *Afficher : Ce qu'il te faut : un ordinateur Windows · CapCut ordinateur · Claude (application ordinateur) ou Claude Code · Python · le connecteur VectCutAPI · le script d'adaptation (ressources de la formation) · 30 minutes*

*[Note de production : seul Windows a été testé. Sur Mac : [À CONFIRMER SUR UN MAC : chemin des brouillons et fonctionnement du script d'adaptation].]*

🖥️ **Étapes (1 : installer Claude pour ordinateur) :**
1. Va sur le site officiel de Claude et télécharge l'application pour ordinateur (Windows ou Mac).
2. Installe-la et connecte-toi à ton compte Claude.
3. Selon ton abonnement, certaines fonctions de connecteurs peuvent être limitées : vérifie dans ton compte.

🖥️ **Étapes (2 : installer le connecteur VectCutAPI) :**
1. Installe Python, version 3.10 ou plus récente, depuis le site officiel python.org. *[À CONFIRMER SUR LE PC : FFmpeg est-il obligatoire pour le connecteur, ou seulement conseillé ? Pendant le test, il a servi à fabriquer les clips d'essai.]*
2. Crée un dossier rien que pour le connecteur, par exemple dans tes Documents : « connecteur-capcut ». Pas dans le dossier de CapCut, pas dans le dossier de tes vidéos.
3. Télécharge le connecteur depuis sa page, github.com/sun-guannan/VectCutAPI, dans ce dossier. Prends la version indiquée dans le guide d'installation (bonus) : c'est celle que j'ai testée. **[À FINALISER : commande exacte de téléchargement de la version testée.]**
4. Dans ce dossier, crée un Python isolé (on dit un « venv ») et installe ce dont le connecteur a besoin. **[À FINALISER : commandes exactes.]**
5. Ne change pas les réglages d'envoi vers internet : par défaut, ils sont désactivés, et tout reste sur ton ordinateur.

🎥 **Texte :**

Un Python isolé, c'est comme une boîte fermée. Tout ce que le connecteur installe reste dans sa boîte, dans son dossier. Ça ne touche pas au reste de ton ordinateur. Et si un jour tu veux tout enlever, tu supprimes le dossier du connecteur, c'est fini.

Petit conseil : si tu as Claude Code, tu peux lui demander de faire cette installation à ta place, en lui donnant le guide. C'est comme ça que je l'ai fait. Mais lis chaque commande avant de l'accepter.

🖥️ **Étapes (3 : déclarer le connecteur dans Claude) :**
1. Dans l'application Claude, ouvre les paramètres. Cherche la partie « Développeur » ou « Extensions » (le nom peut varier).
2. Clique sur l'option pour modifier la configuration, ou pour ajouter un connecteur.
3. Colle le bloc de configuration fourni dans le guide. Il dit à Claude où se trouvent le Python isolé et le programme du connecteur. **[À FINALISER : bloc de configuration exact pour l'application Claude.]**
4. Enregistre, puis **ferme complètement Claude et rouvre-le**.
5. Dans une nouvelle conversation, ouvre la liste des outils (souvent une icône d'outils ou de prise dans la zone de message). Tu dois voir les onze outils du connecteur.

✍️ *Afficher : Les 11 outils : create_draft · add_video · add_audio · add_image · add_text · add_subtitle · add_effect · add_sticker · add_video_keyframe · get_video_duration · save_draft*

🎥 **Texte :**

Pas besoin de tout retenir. Les quatre qu'on utilise le plus : create_draft, pour créer le projet. add_video, pour poser un plan. add_text, pour un texte à l'écran. Et save_draft, pour enregistrer.

Pour les plus à l'aise avec l'ordinateur, la même chose est possible avec Claude Code, la version de Claude qui travaille directement dans les dossiers de ton ordinateur. Tu ouvres Claude Code dans le dossier de ta vidéo, tu ajoutes le connecteur avec la commande donnée dans le guide, et tu lui parles de la même façon. **[À FINALISER : commande exacte d'ajout du connecteur dans Claude Code.]**

Maintenant, le point le plus important de cette leçon. Écoute bien.

Le connecteur fabrique des brouillons dans l'ancien format de CapCut. Mais CapCut dix utilise un format plus récent. Résultat, quand j'ai fait le test : le projet apparaissait bien dans la liste de CapCut… mais avec une durée de zéro seconde. Et il ne s'ouvrait pas.

La solution, c'est une petite étape en plus : l'adaptation. Je te fournis un script d'adaptation dans les ressources de la formation. Il fait deux choses. Un : il met le brouillon au format de CapCut dix. Deux : il le dépose dans ton dossier de brouillons, celui de la leçon 1.1. Avec cette étape, chez moi, le projet s'ouvre. Et CapCut le réenregistre avec tout son contenu : le format vertical, la durée, les plans, le titre.

✍️ *Afficher : Claude + connecteur → brouillon (ancien format) → script d'adaptation → CapCut 10 ✅*

🎥 **Texte :**

Et pourquoi on ne laisse pas le connecteur déposer le projet lui-même dans CapCut ? Parce qu'il y a un piège. Si on lui donne le nom d'un projet qui existe déjà, le connecteur peut SUPPRIMER ce projet pour le remplacer. Ton ancien projet serait perdu. Le script, lui, refuse d'écraser un projet existant.

Donc la règle, c'est : le connecteur enregistre de son côté, sans déposer. Pour ça, on lui demande toujours d'utiliser save_draft avec le réglage auto_deploy sur false. Et ensuite, c'est le script qui dépose.

✍️ *Afficher les règles de sécurité du chemin B :*
- *CapCut fermé pendant le dépôt*
- *Toujours save_draft avec auto_deploy: false, puis dépôt avec le script d'adaptation (il refuse d'écraser un projet)*
- *Toujours un nouveau nom de projet*
- *Ne supprime pas le dossier des médias du brouillon*
- *Ignore les liens « draft_url » vers un site extérieur*
- *Ne touche pas à tes anciens projets CapCut*
- *Après chaque mise à jour de CapCut : refais le test*

🎥 **Texte :**

Je t'explique les quatre dernières.

Le dossier des médias : quand le connecteur crée un brouillon, il garde une copie de tes vidéos dans son propre dossier. Le projet CapCut va chercher les vidéos là-bas. Si tu supprimes ce dossier, le projet aura des médias manquants. Alors tu le gardes tant que tu travailles sur le projet.

Les liens « draft_url » : parfois, le connecteur renvoie un lien vers un site internet. Chez toi, en local, il ne sert à rien. Ne clique pas dessus.

Tes anciens projets : certains projets CapCut, surtout les plus anciens, sont enregistrés dans un format chiffré, illisible. On n'y touche pas. Le chemin B sert uniquement à créer des projets nouveaux.

Et les mises à jour : tout ça dépend de ta version de CapCut. Après chaque mise à jour de CapCut, refais le petit test avant de lancer un vrai projet.

Maintenant, le test. Le moment de vérité.

🖥️ **Étapes (4 : tester) :**
1. Ferme CapCut complètement.
2. Dans Claude, envoie le prompt de test ci-dessous.
3. Accepte l'utilisation des outils quand Claude te le demande, après avoir lu ce qu'il va faire. Vérifie que save_draft est bien utilisé avec auto_deploy: false.
4. Lance le script d'adaptation pour déposer « TEST-connexion » dans ton dossier de brouillons CapCut. **[À FINALISER : commande exacte pour lancer le script d'adaptation.]** Avec Claude Code, tu peux demander à Claude de le lancer : lis la commande avant d'accepter.
5. Ouvre CapCut. Le projet « TEST-connexion » doit apparaître dans la liste, avec une durée qui n'est pas zéro.
6. Ouvre-le. Vérifie que les plans, le texte et la durée sont bons, et que la lecture marche.

```
Avec le connecteur CapCut (VectCutAPI), crée un brouillon de projet nommé « TEST-connexion ».
Format vertical 9:16, 1080x1920.
Utilise ces fichiers dans cet ordre : [CHEMIN DU DOSSIER]/01-xxx.mp4, [CHEMIN]/02-xxx.mp4, [CHEMIN]/03-xxx.mp4.
Chaque plan dure 3 secondes. Ajoute un texte « Test réussi » au début.
Pour enregistrer, utilise save_draft avec auto_deploy: false. Ne dépose rien dans CapCut : je le ferai avec le script d'adaptation.
N'utilise jamais le nom d'un projet CapCut qui existe déjà. Ne m'envoie pas de lien vers un site extérieur.
Avant de lancer, explique-moi en 3 lignes ce que tu vas faire.
Après, dis-moi dans quel dossier le brouillon a été enregistré.
```

🎥 **Texte :**

Regarde : j'ouvre CapCut… et le projet « TEST-connexion » est là. [*Ouvrir, lire.*] Les trois plans, le texte, neuf secondes. Ça marche.

Et si ça ne marche pas ? Les quatre causes les plus fréquentes :

Un : le projet apparaît avec zéro seconde, et il ne s'ouvre pas. C'est la sortie brute du connecteur, sans l'étape d'adaptation. Ferme CapCut, et dépose le brouillon avec le script d'adaptation, sous un nouveau nom. Si ça arrive juste après une mise à jour de CapCut, le script n'est peut-être plus adapté : regarde le guide, je le mets à jour.

Deux : le projet n'apparaît pas du tout. Vérifie le chemin du dossier des brouillons, celui de la leçon 1.1. Vérifie que CapCut était bien fermé pendant le dépôt. Puis rouvre CapCut.

Trois : le projet s'ouvre, mais des médias sont manquants. Le dossier des médias du brouillon a peut-être été déplacé ou supprimé. Ou tes noms de fichiers ont des accents ou des espaces. Renomme tes fichiers, et refais le test.

Quatre : Claude ne voit pas le connecteur. Ferme complètement Claude et rouvre-le, puis vérifie le bloc de configuration.

✍️ *Afficher : 0 seconde → script d'adaptation · Projet absent → chemin des brouillons + CapCut fermé · Médias manquants → dossier des médias / noms de fichiers · Connecteur absent → redémarrer Claude*

🎥 **Texte :**

Et si après tout ça, ça ne marche toujours pas chez toi ? Ce n'est pas grave du tout. Le chemin C t'attend dans la leçon suivante, et tu pourras suivre toute la formation avec. Tu peux aussi m'envoyer ton message d'erreur par l'e-mail du service client.

**🎯 Exercice :** installe Claude pour ordinateur (ou Claude Code) et le connecteur VectCutAPI en suivant le guide. Fais le test « TEST-connexion » : brouillon enregistré avec auto_deploy: false, puis déposé avec le script d'adaptation, CapCut fermé. Fais une capture d'écran du projet ouvert dans CapCut et garde-la : c'est ta preuve que la connexion marche.

---

## Leçon 2.4 : Chemin C, sans connecteur l'IA te dicte la recette. Et le test de connexion
**Durée :** 8 min
**Objectif :** utiliser n'importe quelle IA comme assistant monteur, obtenir une recette de montage exécutable dans CapCut, et récapituler les tests des trois chemins.

🎥 **Texte :**

Le chemin C, c'est ta roue de secours. Et honnêtement, c'est aussi un super chemin tout court. Pas d'installation, pas de souci de version. Ça marche avec Claude, ChatGPT ou Gemini, en version gratuite, sur ordinateur ou sur téléphone.

Le principe : tu donnes à l'IA ton script, la liste de tes fichiers, et ce que tu veux. Elle te rend une recette numérotée, comme une recette de cuisine. Et tu l'exécutes dans CapCut.

```
Tu es mon monteur vidéo. Je monte dans CapCut sur [ordinateur / téléphone], je suis débutant.
Vidéo : [SUJET], format 9:16, durée visée : [DURÉE] secondes.
Mon script : [COLLER]
Mes fichiers (dans le dossier) : [EXEMPLE : 01-face-camera.mp4 (35 s), 02-gros-plan-bouteille.mp4 (6 s), 03-cliente.mp4 (5 s), voix-off.mp3, musique.mp3]

Donne-moi une recette de montage numérotée, du projet vide jusqu'à l'export :
- quel fichier placer, dans quel ordre
- où couper (en secondes) et combien de temps garder chaque plan
- quels textes afficher, à quel moment
- le volume de la musique
Si un nom de bouton peut varier selon la version de CapCut, dis-le.
Signale les fonctions qui peuvent être réservées à CapCut Pro, avec une alternative gratuite.
```

🎥 **Texte :**

Regarde la recette. [*Lire les premières lignes.*] Étape par étape. Tu n'as plus à réfléchir, tu exécutes.

Et pour aller plus vite, deux astuces.

Un : si ton IA peut voir des images, envoie-lui une capture d'écran de ta timeline CapCut quand tu bloques. Elle te dira où cliquer.

Deux : Gemini peut analyser une vidéo que tu lui envoies, selon ta version. Tu peux lui envoyer ton rush principal et lui demander les minutages exacts des meilleures phrases. On verra ça au module 4.

✍️ *Afficher : Chemin C = l'IA réfléchit, tes mains exécutent. 10 minutes de plus, zéro installation.*

🎥 **Texte :**

Récapitulons. À la fin de ce module, tu dois avoir au moins un chemin qui marche :

✍️ *Afficher la checklist :*
- ☐ Chemin A : CapCut trouvé dans ChatGPT + vidéo test ouverte
- ☐ Chemin B : 11 outils visibles dans Claude + brouillon « TEST-connexion » déposé avec le script d'adaptation et ouvert dans CapCut
- ☐ Chemin C : recette de montage obtenue et exécutée

🎥 **Texte :**

Une seule case cochée suffit pour continuer. Dans les modules suivants, je te donne toujours les prompts pour les trois chemins.

**🎯 Exercice :** demande une recette de montage pour ta vidéo fil rouge avec le prompt du chemin C, exécute les 5 premières étapes dans CapCut, et coche dans ta checklist le ou les chemins qui marchent chez toi.

---

# MODULE 3 : ÉCRIRE LE SCRIPT AVEC L'IA

## Leçon 3.1 : Le script parlé qui accroche, avec Claude, ChatGPT ou Gemini
**Durée :** 9 min
**Objectif :** écrire un texte parlé court et naturel, structuré pour le montage.

🎥 **Texte :**

Un bon montage commence par un bon script. Si tu filmes sans préparer, tu hésites, tu te répètes, tu dis « euh ». Et même la meilleure IA aura du mal à faire une belle vidéo avec ça. Si tu prépares un texte court, tu filmes en une ou deux prises, et l'IA monte beaucoup mieux.

La règle numéro un : les trois premières secondes. C'est le temps qu'une personne te donne avant de passer à la vidéo suivante. Ta première phrase doit l'arrêter. On l'appelle l'accroche.

✍️ *Afficher : ACCROCHE (0-3 s) → PROBLÈME (3-10 s) → SOLUTION en 3 points (10-35 s) → APPEL À L'ACTION (35-45 s)*

🖥️ *Ouvrir l'IA de ton choix. Coller le prompt.*

```
Écris le texte parlé d'une vidéo verticale de 30 à 45 secondes pour TikTok, Reels et statut WhatsApp.

Sujet : [EXEMPLE : présenter mon jus de gingembre maison]
Mon activité : [TON ACTIVITÉ ET TA VILLE]
Mes clients : [QUI ILS SONT]
Action finale : [EXEMPLE : écrire « JUS » sur WhatsApp au NUMÉRO]

Structure :
- Accroche (0-3 s) : une phrase qui arrête le défilement
- Problème (3-10 s)
- Solution en 3 points maximum (10-35 s)
- Appel à l'action (35-45 s) : une seule action

Règles :
- Français simple et oral, tutoiement, phrases très courtes
- Pas de formules de robot (« découvrez », « dans un monde où », « n'hésitez pas »)
- 110 mots maximum
- Une phrase par ligne
Propose ensuite 3 autres accroches possibles.
```

🎥 **Texte :**

Une phrase par ligne, c'est très important pour la suite : chaque ligne deviendra un plan, un sous-titre, un repère pour l'IA qui monte.

Cent dix mots maximum, parce qu'à l'oral on dit environ deux à trois mots par seconde. Ça fait à peu près quarante-cinq secondes.

Ensuite, humanise. L'IA écrit parfois trop parfait. Lis le texte à voix haute. Si tu ne dirais jamais une phrase dans la vraie vie, change-la, ou demande :

```
Réécris ce texte pour qu'il sonne 100 % naturel, comme si je parlais à une amie au téléphone.
Ajoute une expression du quotidien de [TON PAYS] seulement si c'est naturel.
Garde la même durée. Texte : [COLLER]
```

🎥 **Texte :**

Et pour filmer sans oublier ton texte : filme phrase par phrase. Une phrase, une prise. L'IA recollera tout au montage. C'est même plus facile pour elle.

**🎯 Exercice :** écris le script de ta vidéo fil rouge, humanise-le, chronomètre-le (30 à 45 secondes). Filme-le phrase par phrase, ou enregistre-le en voix off. Range les fichiers dans ton dossier, bien nommés.

---

## Leçon 3.2 : Du script au plan de montage plan par plan
**Durée :** 9 min
**Objectif :** transformer le script en plan de montage précis et en liste de plans d'illustration à filmer.

🎥 **Texte :**

Tu as ton script. Maintenant, on prépare le montage : qu'est-ce qu'on voit à l'écran, seconde par seconde ? Ce plan de montage, c'est ce qui va rendre ton prompt de montage précis. Et un prompt précis, c'est un montage réussi.

Un mot à connaître : le plan d'illustration, qu'on appelle aussi « B-roll ». Pendant que ta voix continue, on montre autre chose : tes mains qui préparent, le produit en gros plan, la cliente qui sourit. Ça rend la vidéo vivante.

```
Voici le texte parlé de ma vidéo verticale de 45 secondes : [COLLER]
Voici mes fichiers : [LISTE DES FICHIERS AVEC LEUR DURÉE]

Fais-moi un plan de montage en tableau :
N° | Début-fin (s) | Texte dit | Fichier à utiliser | Ce qu'on voit | Texte affiché en gros (5 mots max) | Effet (zoom, coupe) | Son

Règles :
- Un changement d'image toutes les 2 à 4 secondes
- Mon visage et mes vrais produits sont toujours filmés, jamais inventés
- Coupes franches, transitions très rares, 2 effets sonores maximum
S'il manque une image pour une ligne, dis-moi quoi filmer (cadrage + astuce).
```

🎥 **Texte :**

Regarde : chaque ligne dit quel fichier utiliser et à quel moment. Et en dessous, la liste de ce qu'il manque. Tu le filmes, tu le nommes, tu le ranges.

Astuce : filme tes plans d'illustration une fois, et réutilise-les dans dix vidéos. Une bouteille filmée une fois, c'est une bouteille pour dix vidéos.

Ce tableau, garde-le précieusement : dans le module suivant, on va le coller dans le prompt de montage.

Et si tu n'as vraiment pas l'image qu'il faut ? Une photo avec un zoom lent fait très bien l'affaire, on le verra au module 7. Tu peux aussi générer un plan d'ambiance avec un outil vidéo IA comme Google Flow, avec ses crédits gratuits limités, à vérifier dans ton compte. Mais garde ça pour l'ambiance : jamais pour faire croire à un faux produit.

**🎯 Exercice :** fais le plan de montage de ta vidéo fil rouge. Filme au moins 3 plans d'illustration qui manquent. Mets à jour ton dossier.

---

# MODULE 4 : LE PROMPT DE MONTAGE ET L'ENVOI DES RUSHES

## Leçon 4.1 : Écrire un prompt de montage que l'IA comprend
**Durée :** 10 min
**Objectif :** connaître les 8 ingrédients d'un prompt de montage et l'adapter aux trois chemins.

🎥 **Texte :**

Le prompt de montage, c'est ta commande au monteur. Si tu dis « monte-moi une belle vidéo », tu auras n'importe quoi. Si tu parles comme un client précis à un monteur professionnel, tu auras ce que tu veux.

Voici les huit ingrédients.

✍️ *Afficher :*
1. **Format et durée** (9:16, 40 s)
2. **Fichiers et ordre** (noms exacts)
3. **Coupes** (silences, mauvaises prises, rythme)
4. **Textes à l'écran** (accroche, mots-clés, prix)
5. **Mouvements** (zoom lent sur photos, punch-in)
6. **Son** (voix, musique et volume, effets sonores)
7. **Fin** (appel à l'action, durée)
8. **Ce qu'il ne faut PAS faire** (pas d'effets clinquants, pas de transitions partout)

🎥 **Texte :**

Voici le modèle complet. Tu le copies, tu remplis les crochets, et tu colles ton plan de montage de la leçon 3.2.

```
Tu es un monteur vidéo professionnel spécialisé dans les vidéos courtes qui vendent.
Monte une vidéo à partir de mes fichiers.

1. FORMAT : vertical 9:16, 1080x1920, durée totale [DURÉE] secondes environ.
2. FICHIERS ET ORDRE : suis ce plan de montage : [COLLER LE TABLEAU DE LA LEÇON 3.2]
3. COUPES : enlève les silences et les hésitations, garde la meilleure prise de chaque phrase, un changement d'image toutes les 2 à 4 secondes.
4. TEXTES : accroche « [TEXTE] » en gros sur les 3 premières secondes ; prix « [PRIX] » quand je l'annonce ; pas de sous-titres (je les ajouterai moi-même dans CapCut).
5. MOUVEMENTS : zoom lent de 10 % sur les photos ; léger zoom avant sur mon visage aux phrases importantes.
6. SON : ma voix au premier plan ; musique [FICHIER OU STYLE] à environ 15 % du volume ; 1 effet sonore au moment du prix.
7. FIN : texte « [APPEL À L'ACTION] » sur les 3 dernières secondes.
8. À ÉVITER : transitions entre chaque plan, effets clignotants, éléments payants si possible.

Avant de monter, résume ton plan en 5 lignes et pose-moi tes questions si quelque chose n'est pas clair.
```

🎥 **Texte :**

Pourquoi « pas de sous-titres » ? Parce que les sous-titres, on les fera dans CapCut avec l'IA de CapCut, au module 5 : c'est plus précis et on les corrige facilement. Mais si ton connecteur sait bien faire les sous-titres, tu peux les demander.

Et pourquoi la dernière phrase, « résume ton plan et pose-moi tes questions » ? Parce que ça évite les mauvaises surprises. L'IA te montre ce qu'elle a compris avant de travailler. Si elle a mal compris, tu corriges tout de suite.

Adaptation selon ton chemin :

Chemin A, ChatGPT avec CapCut : tu envoies tes fichiers dans la conversation avec ce prompt, et tu commences par « Utilise CapCut pour… ».

Chemin B, Claude avec le connecteur : tu donnes les chemins complets de tes fichiers sur ton ordinateur, tu commences par « Avec le connecteur CapCut, crée un brouillon nommé… » avec un nom tout neuf, et tu termines par « Enregistre avec save_draft et auto_deploy: false ». Le dépôt dans CapCut, c'est le script d'adaptation qui s'en charge, comme à la leçon 2.3.

Chemin C : tu termines par « Donne-moi la recette de montage numérotée pour faire tout ça moi-même dans CapCut ».

✍️ *Afficher : Même prompt, 3 débuts différents : « Utilise CapCut… » · « Avec le connecteur CapCut… » · « Donne-moi la recette… »*

**🎯 Exercice :** remplis le modèle de prompt de montage pour ta vidéo fil rouge, avec ton plan de montage. Garde-le dans un document : c'est ton prompt de référence, tu le réutiliseras pour toutes tes vidéos.

---

## Leçon 4.2 : Envoyer tes rushes et tes vidéos de référence, l'IA analyse
**Durée :** 10 min
**Objectif :** donner à l'IA ses fichiers de la bonne façon, et utiliser une vidéo de référence pour obtenir un style précis.

🎥 **Texte :**

Maintenant, on donne à l'IA la matière : tes rushes. Et un secret de pro : une vidéo de référence.

D'abord les rushes. Selon ton chemin, on ne les envoie pas de la même façon.

✍️ *Afficher :*
- **Chemin A (ChatGPT + CapCut) :** tu joins les fichiers dans la conversation (ils sont envoyés en ligne)
- **Chemin B (Claude + connecteur) :** tu donnes le chemin du dossier sur ton ordinateur (les fichiers restent chez toi)
- **Chemin C (recette) :** tu donnes la liste des noms de fichiers et leur durée

🎥 **Texte :**

Trois conseils pour l'envoi.

Un : envoie seulement les fichiers utiles. Pas tes quarante vidéos de la semaine. Seulement celles du dossier de ta vidéo.

Deux : des fichiers pas trop lourds. Si tes rushes sont en 4K, ils sont énormes à envoyer. Filme en 1080p, c'est suffisant.

Trois : la confidentialité. N'envoie pas en ligne de vidéos privées ou de personnes qui n'ont pas donné leur accord.

Maintenant, la vidéo de référence. Tu as vu une vidéo dont tu adores le style ? Le rythme, la façon dont les textes apparaissent, les zooms ? Tu peux demander à l'IA de l'analyser, et de monter la tienne dans le même esprit. Attention : on s'inspire du style, on ne copie pas le contenu d'un autre.

Quelle IA peut analyser une vidéo ? Selon ta version : Gemini sait regarder une vidéo que tu lui envoies. ChatGPT accepte des fichiers vidéo selon ton compte. Claude analyse très bien des images : envoie-lui quatre ou cinq captures d'écran de la vidéo de référence, à différents moments. Et avec Claude Code, il peut extraire lui-même des images de la vidéo.

🖥️ *Montrer : envoyer une vidéo de référence (ou 5 captures) avec le prompt ci-dessous.*

```
Voici une vidéo de référence dont j'aime le style [OU : voici 5 captures d'écran d'une vidéo dont j'aime le style].
Analyse-la comme un monteur professionnel :
1. Rythme : durée moyenne des plans, nombre de coupes
2. Textes à l'écran : taille, position, couleur, animation
3. Mouvements de caméra et zooms
4. Musique et effets sonores
5. Structure : comment elle accroche, comment elle finit
Ensuite, transforme cette analyse en 8 consignes de montage que je pourrai ajouter à mon prompt de montage.
Ne copie pas son contenu, seulement son style.
```

🎥 **Texte :**

Regarde les huit consignes. [*Les lire.*] Je les ajoute à la fin de mon prompt de montage de la leçon précédente. Et maintenant, l'IA sait exactement quel style je veux.

Dernière étape avant de monter : demande à l'IA d'analyser TES rushes.

```
Voici mes rushes pour la vidéo [SUJET] : [FICHIERS OU CHEMIN DU DOSSIER]
Pour chaque fichier, dis-moi : ce qu'on y voit ou entend, la meilleure partie (avec les secondes), et les problèmes (son, flou, hésitations).
Puis dis-moi s'il manque un plan pour suivre mon plan de montage.
```

🎥 **Texte :**

Si l'IA ne peut pas lire tes vidéos directement, ce n'est pas grave : écris toi-même deux mots sur chaque fichier. Le résultat sera presque aussi bon.

**🎯 Exercice :** trouve une vidéo de référence dont tu aimes le style. Fais-la analyser (vidéo ou captures) et ajoute les consignes à ton prompt de montage. Puis fais analyser tes rushes.

---

## Leçon 4.3 : L'IA monte, ouvrir le projet dans CapCut et demander des corrections
**Durée :** 12 min
**Objectif :** lancer le montage, ouvrir le résultat dans CapCut, le vérifier et demander des corrections précises à l'IA.

🎥 **Texte :**

Le grand moment. On envoie tout, et l'IA monte.

🖥️ **Étapes (chemin A) :**
1. Dans ChatGPT, joins tes fichiers et colle ton prompt de montage complet (avec les consignes de style).
2. Lis le résumé que l'IA te propose. Corrige si besoin. Puis dis « C'est bon, monte ».
3. Attends la fin. Ouvre le projet dans CapCut avec le lien ou le bouton proposé (le nom peut varier).

🖥️ **Étapes (chemin B) :**
1. Ferme CapCut complètement.
2. Dans Claude, colle ton prompt de montage avec le chemin de ton dossier et un nom de projet tout neuf, par exemple « JUS-v1 ». Termine par : « Enregistre avec save_draft et auto_deploy: false, ne dépose rien dans CapCut. »
3. Lis le résumé, valide, et accepte l'utilisation des outils après avoir lu ce qu'ils vont faire.
4. Dépose « JUS-v1 » dans CapCut avec le script d'adaptation (fourni dans les ressources de la formation), comme à la leçon 2.3. **[À FINALISER : commande exacte pour lancer le script d'adaptation.]**
5. Ouvre CapCut, puis le projet « JUS-v1 » dans la liste. S'il affiche zéro seconde, l'étape d'adaptation a été oubliée : refais le dépôt avec le script, sous un nouveau nom.

🖥️ **Étapes (chemin C) :**
1. Colle ton prompt de montage, terminé par « Donne-moi la recette numérotée ».
2. Exécute la recette dans CapCut, étape par étape.

🎥 **Texte :**

J'ouvre CapCut… et voilà mon projet. [*Ouvrir, lire en entier.*]

Maintenant, on ne publie pas tout de suite. On vérifie. Je lis la vidéo une fois en entier, sans rien toucher, avec un papier à côté. Et je note ce qui ne va pas, avec les secondes.

✍️ *Afficher la grille de vérification :*
- ☐ Le projet s'ouvre, sa durée n'est pas zéro, et il se lit sans média manquant
- ☐ L'ordre des plans est bon
- ☐ Pas de coupe au milieu d'un mot
- ☐ Les textes sont justes (prix, numéro, nom)
- ☐ La musique ne couvre pas la voix
- ☐ Aucune couronne Pro si tu n'as pas l'abonnement
- ☐ La durée est bonne

🎥 **Texte :**

Pour les corrections, deux options.

Option un : je corrige moi-même dans CapCut. Pour les petites choses, c'est le plus rapide. C'est ce qu'on apprend dans les modules 5, 6 et 7.

Option deux : je demande à l'IA une nouvelle version. Pour les grosses choses : changer l'ordre, raccourcir toute la vidéo, changer le style. Et là, je suis précis.

```
Merci. Fais une version 2 avec ces corrections précises :
1. À [SECONDES], la coupe tombe au milieu du mot « [MOT] » : recule-la d'une demi-seconde.
2. Le plan [FICHIER] est trop long : garde seulement de [X] à [Y] secondes.
3. Le texte du prix doit être « [PRIX EXACT] », plus gros.
4. Baisse la musique à 10 %.
Garde tout le reste identique. Nomme le projet « [NOM]-v2 ».
```

🎥 **Texte :**

Remarque : « garde tout le reste identique ». Sinon, l'IA risque de tout refaire, et de casser ce qui marchait.

Et nomme chaque version : v1, v2, v3. Ne remplace jamais une version qui marche. Si la v3 est moins bonne, tu reviens à la v2.

Sur le chemin B, c'est encore plus important. Si tu redonnes au connecteur le nom d'un projet qui existe, il peut le supprimer. Alors chaque version a un nouveau nom, Claude enregistre avec auto_deploy: false, et tu déposes avec le script d'adaptation, qui refuse d'écraser un projet existant.

✍️ *Afficher : Corrections précises + « garde le reste identique » + une version = un nom*

🎥 **Texte :**

Ma règle personnelle : deux allers-retours avec l'IA maximum. Ensuite, je finis moi-même dans CapCut. Parce qu'à un moment, cliquer soi-même va plus vite que d'expliquer.

**🎯 Exercice :** fais monter ta vidéo fil rouge par l'IA (chemin A, B ou C). Vérifie-la avec la grille. Demande une version 2 avec au moins 3 corrections précises. Garde les deux versions.

---

# MODULE 5 : RETOUCHER DANS CAPCUT, COUPES ET SOUS-TITRES IA

## Leçon 5.1 : Vérifier le brouillon, couper, supprimer les silences avec l'IA
**Durée :** 10 min
**Objectif :** maîtriser les gestes de coupe pour finir un montage préparé par l'IA, et utiliser la suppression automatique des silences.

🎥 **Texte :**

L'IA a fait le brouillon. Maintenant, tu prends la main. Et pour retoucher, il te faut quatre gestes.

🖥️ **Étapes (couper) :**
1. Place le curseur juste avant le passage à enlever.
2. Sélectionne le clip, puis « Diviser » (icône de ciseaux ou de lame ; sur ordinateur, souvent la touche Contrôle B ou Commande B).
3. Place le curseur à la fin du passage, divise encore.
4. Sélectionne le morceau du milieu, puis « Supprimer ».

🎥 **Texte :**

Diviser, diviser, supprimer. Ensuite : raccourcir, en tirant le bord d'un clip. Et déplacer, en le faisant glisser.

✍️ *Afficher : Diviser · Supprimer · Raccourcir (bords) · Déplacer (glisser)*

🎥 **Texte :**

Si l'IA a laissé des silences, CapCut a une fonction qui les repère et les enlève automatiquement. Selon ta version : « Supprimer les silences », « Retirer les pauses », ou dans les outils du clip. Le nom peut varier légèrement, et elle peut porter la couronne.

🖥️ **Étapes :**
1. Sélectionne le clip où tu parles.
2. Cherche la fonction de suppression des silences.
3. Lance, puis regarde tout le résultat.

🎥 **Texte :**

Vérifie toujours : parfois l'IA coupe trop serré, et une fin de mot est mangée. Allonge le morceau d'un tout petit peu. Et garde les silences volontaires, comme une petite pause avant le prix.

Sur ordinateur, selon ta version, tu peux aussi monter par la transcription : CapCut écrit tout ce que tu dis, et tu supprimes une phrase dans le texte pour la supprimer dans la vidéo. Tu peux aussi enlever les « euh » de cette façon. Cherche une fonction de transcription ou de montage par texte dans les outils du clip.

**Plan B gratuit :** zoome dans la timeline. Les parties plates de l'onde sonore, ce sont les silences. Divise au début et à la fin de chaque partie plate, supprime.

✍️ *Afficher : Onde plate = silence = à couper*

**🎯 Exercice :** sur la version de ta vidéo montée par l'IA, corrige au moins 3 coupes à la main et enlève les silences restants. Note la durée avant et après.

---

## Leçon 5.2 : Sous-titres automatiques et correction rapide
**Durée :** 10 min
**Objectif :** générer des sous-titres automatiques en français, les corriger rapidement avec l'aide de l'IA, ou les faire à la main.

🎥 **Texte :**

Beaucoup de gens regardent les vidéos sans le son. Dans le gbaka, au bureau, la nuit. Sans sous-titres, ils passent. Les sous-titres sont obligatoires. Et l'IA de CapCut les écrit en quelques secondes.

🖥️ **Étapes :**
1. Ouvre le projet. Va dans « Texte », puis « Sous-titres automatiques » (parfois « Légendes automatiques » ; le nom peut varier légèrement).
2. Choisis la langue : français. Choisis la piste de voix si on te le demande.
3. Si une option permet d'enlever les mots de remplissage, active-la.
4. Lance. Les sous-titres apparaissent sur une ligne de la timeline.

🎥 **Texte :**

Maintenant, relis tout. L'IA se trompe sur les noms propres, les quartiers, les prix, les mots en langue locale. Une faute sur un prix ou un numéro, c'est une vente perdue.

Astuce : sur ordinateur, les sous-titres s'affichent souvent en liste dans le panneau de droite. Tu corriges directement dans la liste. Et tu peux faire relire par ton IA :

```
Voici les sous-titres automatiques de ma vidéo : [COLLER]
Corrige uniquement l'orthographe, les accents et la ponctuation, sans changer les mots que j'ai dits.
Écris exactement ainsi ces noms : [EXEMPLE : Treichville, bissap, TON NUMÉRO DE BOUTIQUE]
Liste ensuite toutes les corrections, pour que je les reporte dans CapCut.
```

**Plan B gratuit :** si les sous-titres automatiques portent la couronne chez toi, fais-les à la main.
1. Demande à ton IA de découper ton script en blocs de 3 à 5 mots.
2. « Texte », « Ajouter du texte », tape le premier bloc, applique ton style.
3. Cale sa durée sur ce qui est dit.
4. Duplique le texte pour le bloc suivant (le style est conservé) et change les mots.

```
Découpe ce texte en blocs de sous-titres de 3 à 5 mots maximum, un bloc par ligne,
en coupant aux endroits naturels. Ne change aucun mot. Texte : [COLLER]
```

**🎯 Exercice :** ajoute et corrige les sous-titres de ta vidéo fil rouge. Regarde-la SANS le son : est-ce qu'on comprend tout ?

---

## Leçon 5.3 : Le style qui retient, mots-clés en couleur, karaoké, zone sûre, traduction
**Durée :** 9 min
**Objectif :** styliser les sous-titres pour qu'ils retiennent l'attention, respecter la zone sûre, et traduire si besoin.

🎥 **Texte :**

Les règles du sous-titre qui marche sur téléphone :

✍️ *Afficher :*
- Gros, police épaisse
- Blanc avec contour noir ou ombre
- 3 à 5 mots, 2 lignes maximum
- Le mot important en couleur
- Au centre ou dans le tiers bas, jamais tout en bas

🎥 **Texte :**

Pourquoi jamais tout en bas ? Parce que sur TikTok et Reels, le bas est caché par la description et les boutons, et le côté droit par les boutons j'aime et partage. La partie jamais cachée, c'est la zone sûre.

🖥️ **Étapes :**
1. Sélectionne un sous-titre. Choisis une police épaisse, blanc, contour noir.
2. Agrandis-le et place-le au centre ou dans le tiers bas.
3. Applique le style à tous les sous-titres (option du type « Appliquer à tout » ; le nom peut varier).
4. Pour l'effet karaoké (le mot prononcé change de couleur), cherche dans les modèles ou animations de texte une animation mot par mot. Beaucoup portent la couronne : choisis-en une sans.
5. Mots-clés en couleur : ouvre le sous-titre, sélectionne uniquement le mot (le prix, le produit, « WhatsApp »), change sa couleur.

```
Voici le texte de ma vidéo : [COLLER]
Indique les 5 à 8 mots à mettre en couleur dans les sous-titres (prix, produit, bénéfice, action).
```

🎥 **Texte :**

Tu vends aussi aux anglophones, ou à la diaspora ? Selon ta version, CapCut peut traduire les sous-titres ou faire des sous-titres bilingues ; ça peut porter la couronne. Plan B gratuit : ton IA traduit, tu dupliques le projet et tu remplaces les textes.

```
Voici mes sous-titres en français, un bloc par ligne : [COLLER]
Traduis chaque bloc en [ANGLAIS], même nombre de lignes, blocs courts, ton naturel. Garde les prix en FCFA et les noms propres.
```

🎥 **Texte :**

Et si tu parles en langue locale dans ta vidéo, nouchi, wolof, lingala, les sous-titres automatiques risquent de mal comprendre. Fais-les à la main, en français. Tu touches ton public local par la voix, et tout le monde par l'écrit.

**Plan B gratuit :** pas de modèle animé sans couronne qui te plaît ? Style simple, blanc, contour noir, et mots-clés en couleur à la main. Sobre et efficace.

**🎯 Exercice :** applique un style à tous tes sous-titres, vérifie la zone sûre, mets 5 mots-clés en couleur.

---

# MODULE 6 : RETOUCHER L'IMAGE ET LE SON AVEC L'IA

## Leçon 6.1 : Cadrage IA, recadrage 9:16, détourage, stabilisation, qualité
**Durée :** 10 min
**Objectif :** corriger les problèmes d'image fréquents avec les outils IA de CapCut, et connaître les plans B.

🎥 **Texte :**

Même quand l'IA a bien monté, certains plans ont des problèmes : filmé à l'horizontale, fond pas joli, image qui tremble, image sombre. CapCut a des outils d'IA pour chacun. Les noms peuvent varier légèrement, et beaucoup peuvent porter la couronne : vérifie chez toi.

Un : le recadrage automatique. Ta vidéo est horizontale ? La fonction « Recadrage automatique » suit la personne et recadre en 9:16.

🖥️ **Étapes :** sélectionne le clip → cherche « Recadrage automatique » → choisis 9:16 → lance → vérifie que le cadre suit la bonne personne.
**Plan B :** agrandis le clip pour remplir l'écran, centre le visage ; si la personne bouge, divise et recadre chaque morceau.

🎥 **Texte :**

Deux : le détourage. Tu veux enlever le fond derrière toi, ou te placer devant une photo de ton produit ? La fonction « Supprimer l'arrière-plan » (ou « Découpe auto ») fait ça.

🖥️ **Étapes :** mets l'image de fond sur la piste principale → ajoute ta vidéo par-dessus en superposition → sélectionne-la → « Supprimer l'arrière-plan » → ajuste taille et position.
**Plan B :** filme devant un mur uni ou un pagne tendu, ou recadre serré sur ton visage. Avec un tissu vert bien uni, l'outil « Incrustation chroma » peut aussi enlever la couleur.

🎥 **Texte :**

Trois : la stabilisation. L'image tremble ? Sélectionne le clip, « Stabiliser », et commence par le niveau le plus faible. Plus c'est fort, plus CapCut zoome et parfois déforme l'image.

Quatre : la qualité. Selon ta version, il y a des fonctions pour améliorer la netteté, la lumière, ou réduire le grain des vidéos du soir. Attention à la peau trop lisse : tes clients doivent te reconnaître.

**Plan B :** dans « Ajuster », monte un peu la luminosité, un peu la netteté. Et surtout : essuie l'objectif, filme face à la lumière, pose ton téléphone sur un petit trépied de quelques milliers de francs. Bien filmer vaut mieux que réparer.

✍️ *Afficher : Bien filmer > réparer avec l'IA*

🎥 **Texte :**

Une idée pour vendre : toi détouré en petit, en bas de l'écran, devant la vidéo de ton produit en grand. Comme un présentateur télé. Tu peux même le demander directement dans ton prompt de montage.

**🎯 Exercice :** sur ta vidéo fil rouge, corrige au moins un problème d'image (recadrage, fond, tremblement ou lumière), avec l'IA ou le plan B.

---

## Leçon 6.2 : Son IA, réduction de bruit, voix plus claire, texte en voix
**Durée :** 9 min
**Objectif :** nettoyer la voix, générer une voix off si besoin, et utiliser les voix IA honnêtement.

🎥 **Texte :**

Les gens pardonnent une image moyenne. Ils ne pardonnent pas un mauvais son.

🖥️ **Étapes :**
1. Sélectionne le clip qui contient ta voix.
2. Dans les réglages audio, active « Réduire le bruit » (le nom peut varier légèrement).
3. Selon ta version, essaie aussi « Améliorer la voix ».
4. Écoute avant / après avec des écouteurs, puis au haut-parleur du téléphone.

🎥 **Texte :**

Si ta voix devient métallique, c'est trop fort : baisse ou retire l'amélioration. Ajoute aussi des petits fondus au début et à la fin des morceaux de voix pour éviter les « clac ».

**Plan B gratuit :** réenregistre dans un endroit calme avec des tissus autour, téléphone à une main de ta bouche. Ou utilise un outil en ligne comme Adobe Podcast Enhance, version gratuite limitée : vérifie les limites sur le site.

🎥 **Texte :**

Le texte en voix, maintenant. Tu sélectionnes un texte, « Texte en voix », tu choisis une voix française. Le choix des voix et celles qui portent la couronne dépendent de ta version et de ton pays.

Pour vendre, ta propre voix reste souvent la meilleure : elle crée la confiance. Pour enregistrer ta voix off directement dans CapCut : place le curseur au début, « Audio », puis « Voix off » (icône de micro), et parle en regardant la vidéo défiler.

Pour une voix de synthèse qui prononce bien :

```
Adapte ce texte pour une voix de synthèse française :
écris les prix et nombres en lettres, écris les noms difficiles comme ils se prononcent,
ajoute des virgules pour respirer, garde des phrases courtes. Texte : [COLLER]
```

🎥 **Texte :**

Trois règles d'honnêteté : ne fais jamais parler la voix d'une vraie personne sans son accord, le clonage c'est uniquement ta propre voix. Vérifie les conditions d'usage commercial. Et ne fais pas croire qu'une voix de synthèse est un vrai client qui témoigne.

**🎯 Exercice :** nettoie la voix de ta vidéo fil rouge. Puis compare ta voix et une voix de synthèse sur une phrase : laquelle donne le plus envie d'acheter ?

---

## Leçon 6.3 : Musique libre, coupes sur le rythme, musique qui baisse sous la voix
**Durée :** 10 min
**Objectif :** choisir une musique sans risque de droits, régler la musique sous la voix et caler les coupes sur le rythme.

🎥 **Texte :**

Si tu mets le tube du moment sans en avoir le droit, ta vidéo peut être rendue muette, bloquée, ou refusée en publicité.

✍️ *Afficher : Musique tendance ≠ musique autorisée pour vendre et booster*

🎥 **Texte :**

Trois sources : la bibliothèque de CapCut, en cherchant une mention ou un filtre « commercial » ; la bibliothèque audio de YouTube, gratuite ; des sites de musique libre comme Pixabay, en lisant la licence. Si tu vas booster, choisis toujours une musique autorisée pour la publicité.

Le réglage le plus important : la voix domine, la musique accompagne, autour de dix à vingt pour cent. Et encore mieux : la musique qui baisse toute seule quand tu parles. On appelle ça le « ducking ». Selon ta version, surtout sur ordinateur, il y a une option dans les réglages audio de la musique. Elle peut porter la couronne.

**Plan B gratuit :** baisse la musique à 15 % ; avec les images clés de volume, fais-la remonter là où tu ne parles pas ; fondu de sortie à la fin.

🎥 **Texte :**

Et le secret de pro : couper sur le rythme. Quand les changements d'image tombent sur les temps forts de la musique, la vidéo paraît beaucoup plus pro. Surtout pour les vidéos sans parole.

🖥️ **Étapes :**
1. Sélectionne la musique, cherche « Battement » ou « Beat » (le nom peut varier légèrement).
2. Active la détection automatique : des repères apparaissent.
3. Fais tomber la fin de chaque plan sur un repère.

**Plan B :** ajoute les repères à la main en écoutant, ou repère les pics de l'onde.

🎥 **Texte :**

Tu peux aussi le demander dans ton prompt de montage : « cale les changements de plan sur les temps forts de la musique ». Certains connecteurs savent le faire, d'autres non. Dans tous les cas, tu vérifies dans CapCut.

✍️ *Afficher : Voix 100 % · Musique 10-20 % · Coupes sur les temps forts*

**🎯 Exercice :** ajoute une musique libre de droits sous ta voix (ducking ou images clés), et monte un diaporama de 5 photos de tes produits calé sur le rythme.

---

# MODULE 7 : LE STYLE PRO

## Leçon 7.1 : Zoom lent sur photos, punch-in, transitions et effets, le bon dosage
**Durée :** 10 min
**Objectif :** animer des photos, relancer l'attention avec des zooms et doser transitions et effets.

🎥 **Texte :**

Les monteurs pros utilisent très peu d'effets. Leur secret, c'est le mouvement discret et le dosage.

Premier outil : le zoom lent sur une photo. Une photo fixe, avec un petit mouvement, devient un plan vivant. C'est exactement ce qu'on fera avec les images d'Awa au module 8.

🖥️ **Étapes (images clés) :**
1. Donne à la photo une durée de 3 à 5 secondes.
2. Curseur au début de la photo, sélectionne-la, ajoute une image clé (le petit losange).
3. Curseur à la fin de la photo, agrandis-la d'environ 10 à 15 % dans l'aperçu : une deuxième image clé se crée.
4. Lis : la photo zoome doucement. Alterne : zoom avant, zoom arrière, glissement.

**Plan B / variante :** dans « Animations », une animation de zoom lent sans couronne fait la même chose.

🎥 **Texte :**

Deuxième outil : le punch-in. Quand tu parles longtemps face caméra, divise ton clip au début d'une phrase importante, et agrandis le deuxième morceau d'environ 15 %, centré sur ton visage. L'image « saute » un peu plus près. Ça relance l'attention.

Troisième outil : les transitions. Le petit carré entre deux clips. Choisis une transition simple, fondu ou glissement, courte, 0,3 à 0,5 seconde. Et seulement pour marquer un changement : de lieu, de moment, avant / après. Ailleurs, la coupe franche est plus pro. Évite « Appliquer à tout ».

Quatrième outil : les effets, dont les effets IA. Un ou deux par vidéo, courts, pour souligner un moment : un petit flash au moment du prix. Beaucoup portent la couronne.

✍️ *Afficher : 90 % coupes franches · 10 % transitions · effets rares et utiles*

🎥 **Texte :**

Si l'IA a mis des transitions partout dans ton brouillon, enlève-les. Et ajoute dans ton prompt de montage : « pas de transitions sauf entre avant et après ».

**🎯 Exercice :** ajoute 2 punch-in sur tes phrases importantes, 1 transition maximum, 1 effet court maximum. Monte 3 photos avec 3 zooms différents.

---

## Leçon 7.2 : Couleur, modèles et ton style de marque
**Durée :** 9 min
**Objectif :** harmoniser les couleurs sans trahir le produit, utiliser les modèles intelligemment et créer son propre style réutilisable.

🎥 **Texte :**

Un plan filmé le matin, un autre sous un néon : un plan jaune, un plan bleu. La couleur, c'est ce qui donne l'impression de « pro » sans qu'on sache pourquoi.

🖥️ **Étapes :**
1. Sélectionne un clip, va dans « Ajuster ».
2. Essaie l'ajustement automatique s'il existe chez toi (le nom peut varier ; il peut porter la couronne).
3. Sinon, à la main, par petits pas : luminosité, contraste, saturation, température.
4. Ajoute un filtre léger sans couronne à 30 à 60 % d'intensité sur toute la vidéo.

🎥 **Texte :**

Règle d'or pour vendre : ne transforme jamais la vraie couleur de ton produit. Si ton pagne est bleu roi, il doit être bleu roi dans la vidéo. Sinon, tu perds la confiance du client.

✍️ *Afficher : La vraie couleur du produit = la confiance du client*

🎥 **Texte :**

Les modèles, maintenant. Dans l'onglet « Modèles », tu remplaces les images d'un montage tout prêt par les tiennes. Pratique, mais deux pièges : beaucoup portent la couronne ou ont une musique non autorisée pour la pub, et les modèles populaires donnent une vidéo qui ressemble à celle de tout le monde.

Le meilleur modèle, c'est le tien. Quand une vidéo te plaît, garde le projet, et note son style dans un « prompt de marque » que tu ajoutes à chaque prompt de montage :

```
Résume le style de ma vidéo en consignes de montage réutilisables, à partir de ces informations :
police des sous-titres : [ ], couleur des mots-clés : [ ], position : [ ], filtre : [ ] à [ ] %,
rythme : un plan toutes les [ ] secondes, musique : [ ], fin : [ ].
Écris-le sous forme de bloc « MON STYLE » à coller à la fin de mes prompts de montage.
```

🎥 **Texte :**

Avec ce bloc « MON STYLE », chaque vidéo montée par l'IA aura ta signature. C'est ça, une marque.

**🎯 Exercice :** harmonise les couleurs de ta vidéo fil rouge, puis crée ton bloc « MON STYLE » et ajoute-le à ton prompt de montage de référence.

---

# MODULE 8 : ATELIER, L'IA MONTE NOTRE PUB DE A À Z

*Matériel fourni : les 6 images d'Awa (`01_probleme.jpg`, `02_declic.jpg`, `03_tournage.jpg`, `04_montage.jpg`, `05_succes.jpg`, `06_appel_action.jpg`) + la voix off de la publicité + une musique libre de droits. Les élèves suivent avec ces fichiers, puis refont avec leur produit.*
*[Note de production : la voix off à fournir est celle du texte de `03b_VOIX_OFF_promo.txt`. Le fichier actuel `formation/audio/promo_voix_off_Fabrice.mp3` lit l'ancien texte : ne pas l'utiliser ; nouvelle génération « Voix Fabrice » à faire après accord de Fabrice.]*

## Leçon 8.1 : Script, plan et prompt de montage de la pub
**Durée :** 10 min
**Objectif :** préparer avec l'IA tout ce qu'il faut pour faire monter une publicité de 35 à 40 secondes.

🎥 **Texte :**

On met tout en pratique sur un vrai projet : la publicité de cette formation. Six images d'Awa, une commerçante d'Abidjan. Une voix off. Une musique. Et nos 7 étapes.

✍️ *Afficher les 6 images : 1. Le problème · 2. Le déclic · 3. Le tournage · 4. Le montage · 5. Le succès · 6. L'appel à l'action*

🎥 **Texte :**

Étape un, la connexion : elle est faite depuis le module 2. Étape deux, le script de la voix off. Voici le prompt que j'ai utilisé :

```
Écris le texte de la voix off d'une publicité verticale de 35 à 40 secondes.
Produit : la formation « Monte tes vidéos avec l'IA dans CapCut »
Prix : 15 000 FCFA au lieu de 25 000, prix de lancement
Cible : commerçants et créateurs d'Afrique francophone qui filment au téléphone mais bloquent au montage
Action finale : cliquer sur le bouton
Message central : l'IA, connectée à CapCut, monte TES propres vidéos ; tu ouvres le projet dans CapCut, tu retouches, tu publies.
Contenu : 28 leçons, 100 prompts pour monter avec l'IA dans CapCut, 4 fiches pratiques.
J'ai 6 images dans cet ordre : 1. femme découragée devant son téléphone, 2. elle se filme dans sa boutique, 3. déclic devant l'ordinateur, 4. elle monte sur son téléphone, 5. elle est heureuse du résultat, 6. elle invite à la rejoindre.
Le texte suit ces images dans l'ordre. 100 mots maximum, phrases courtes, tutoiement, aucune promesse de gain chiffré, aucune fausse urgence.
```

🎥 **Texte :**

Aucune promesse de gain chiffré : on ne dit pas « tu vas gagner un million ». C'est faux, et les plateformes refusent ce genre de pub.

Je range mon dossier : les six images numérotées, « voix-off.mp3 », « musique.mp3 ». Et maintenant, le prompt de montage, avec nos 8 ingrédients et mon bloc « MON STYLE ».

```
Tu es un monteur vidéo professionnel spécialisé dans les publicités courtes.
Monte une publicité à partir des fichiers du dossier [CHEMIN OU FICHIERS JOINTS].

1. FORMAT : 9:16, 1080x1920, durée = durée de voix-off.mp3 + 2 secondes (écran final avec le prix).
2. ORDRE : 01_probleme.jpg, 03_tournage.jpg, 02_declic.jpg, 04_montage.jpg, 05_succes.jpg, 06_appel_action.jpg. Chaque image commence quand la phrase correspondante de la voix off commence. Texte de la voix off : [COLLER].
3. COUPES : changement d'image au début des phrases, jamais au milieu d'un mot.
4. TEXTES : accroche « Tu filmes… mais le montage te bloque ? » en gros sur les 3 premières secondes ; « 25 000 FCFA » barré puis « 15 000 FCFA » en très gros quand la voix annonce le prix ; pas de sous-titres (je les ferai dans CapCut).
5. MOUVEMENTS : zoom lent sur chaque image, 10 à 15 %, dans cet ordre : avant vers le visage, glissement à droite, arrière, avant vers le téléphone, avant, avant vers le visage.
6. SON : voix-off.mp3 au premier plan ; musique.mp3 à 15 %, fondu de sortie.
7. FIN : « Clique sur le bouton » sur les 3 dernières secondes.
8. À ÉVITER : transitions, effets clignotants, éléments payants.
[COLLER MON BLOC « MON STYLE »]
Nom du projet : « PUB-formation-v1 ». Avant de monter, résume ton plan en 5 lignes.
```

**🎯 Exercice :** prépare ton dossier (les images d'Awa ou 6 images de ton produit + voix off + musique), ton texte de voix off et ton prompt de montage complet. Enregistre la voix off si tu fais ta propre pub.

---

## Leçon 8.2 : L'IA monte la pub, on ouvre le projet dans CapCut
**Durée :** 11 min
**Objectif :** lancer le montage de la pub par l'IA, ouvrir le projet, le vérifier et le corriger.

🎥 **Texte :**

Étapes quatre et cinq : on envoie, l'IA monte. Je te montre avec le chemin B, Claude avec le connecteur. Si tu es sur le chemin A ou C, tu fais exactement la même chose avec ton chemin.

🖥️ **Étapes :**
1. Ferme CapCut complètement.
2. Colle le prompt de montage dans Claude, avec à la fin : « Enregistre avec save_draft et auto_deploy: false, ne dépose rien dans CapCut. » Lis le résumé en 5 lignes.
3. Corrige si besoin, puis « C'est bon, monte ». Accepte l'utilisation des outils après avoir lu ce qu'ils vont faire.
4. Dépose « PUB-formation-v1 » dans CapCut avec le script d'adaptation (fourni dans les ressources de la formation). **[À FINALISER : commande exacte pour lancer le script d'adaptation.]**
5. Ouvre CapCut. Ouvre « PUB-formation-v1 ». Vérifie d'abord que sa durée n'est pas zéro seconde.
6. Lis la pub en entier, une fois, sans rien toucher, en notant les problèmes avec les secondes.

*[Note de production : le test du 19/12/2026 a validé create_draft, add_video, add_text et save_draft avec CapCut 10. Les images (add_image), l'audio (add_audio) et les zooms (add_video_keyframe) n'ont pas encore été testés. [À CONFIRMER SUR LE PC : refaire le montage de la pub avec les 6 images d'Awa, la voix off et la musique, puis vérifier dans CapCut 10 que les images, le son et les zooms sont bien là après l'adaptation.]]*

🎥 **Texte :**

Regarde. [*Lire la pub.*] Les six images, dans l'ordre, calées sur la voix, avec les zooms. *[Note de production : ne dire cette phrase que si c'est ce qu'on voit vraiment à l'écran ; sinon, décrire ce qui est réellement là.]*

Maintenant, la grille de vérification. [*Passer la grille de la leçon 4.3 à voix haute.*]

Ici, je vois deux choses à corriger. [*Montrer, par exemple : une image qui change trop tôt, un prix mal placé.*] Pour la première, c'est une petite chose : je la corrige moi-même en tirant le bord de l'image. Pour la deuxième, je demande une version 2 :

```
Merci. Fais « PUB-formation-v2 » avec ces corrections :
1. [CORRECTION PRÉCISE AVEC LES SECONDES]
2. [CORRECTION PRÉCISE]
Garde tout le reste identique.
Enregistre avec save_draft et auto_deploy: false, sous ce nouveau nom. Ne touche pas à « PUB-formation-v1 ».
```

🎥 **Texte :**

Remarque : un nouveau nom pour la version deux, et toujours auto_deploy sur false. Comme ça, la version un reste intacte. Ensuite, CapCut fermé, je dépose la version deux avec le script d'adaptation.

Et si tu es sur le chemin C, la recette te fait faire tout ça toi-même : placer les images, les caler sur la voix, faire les zooms avec les images clés. Ça prend un peu plus de temps, mais le résultat est le même.

Le brouillon est prêt. Dans la leçon suivante, on fait la finition : sous-titres, prix, appel à l'action, et export.

✍️ *Afficher : L'IA a fait le brouillon. Maintenant, la finition.*

**🎯 Exercice :** fais monter ta pub par l'IA avec ton chemin, ouvre-la dans CapCut, passe la grille de vérification, et fais au moins une correction toi-même et une demandée à l'IA.

---

## Leçon 8.3 : Retouches, prix, appel à l'action, checklist et export
**Durée :** 11 min
**Objectif :** finir la publicité avec les outils IA de CapCut, vérifier avec la checklist et exporter.

🎥 **Texte :**

Étape six : la finition. C'est là que tout ce que tu as appris dans CapCut fait la différence.

🖥️ **Étapes :**
1. **Sous-titres :** « Texte », « Sous-titres automatiques », français, sur la voix off. Corrige, surtout le nom de la formation et le prix.
2. **Style :** police épaisse, blanc, contour sombre, 3 à 5 mots, zone sûre. Mots-clés en orange : « CapCut », « IA », « 15 000 », « bouton ».
3. **Prix :** vérifie le « 25 000 » barré et le « 15 000 FCFA » en très gros. Si l'IA ne l'a pas fait, ajoute-les toi-même avec deux textes et une animation d'entrée courte sans couronne.
4. **Son :** réduction de bruit sur la voix si besoin, musique à environ 15 %, un « ding » au moment du prix.
5. **Appel à l'action :** « 👇 Clique sur le bouton » sur les 3 dernières secondes, dans la zone sûre, avec une petite flèche animée sans couronne.

🎥 **Texte :**

Règle d'honnêteté : le prix barré doit être le vrai prix normal. Ici, vingt-cinq mille francs, et le prix de lancement quinze mille. Jamais de faux prix barré.

Maintenant, la checklist. C'est l'étape que tout le monde saute, et c'est elle qui évite les catastrophes.

✍️ *Afficher la checklist :*
- ☐ Les 3 premières secondes accrochent
- ☐ Aucun sous-titre avec une faute
- ☐ Le prix est juste et lisible
- ☐ Aucun texte caché par les boutons
- ☐ La voix est claire, la musique ne la couvre pas
- ☐ La musique est autorisée pour la publicité
- ☐ Aucune couronne si tu n'as pas Pro
- ☐ L'appel à l'action est visible au moins 3 secondes
- ☐ Aucune promesse de gain chiffré

```
Voici le texte de ma publicité et les textes affichés à l'écran : [COLLER]
Vérifie : fautes, clarté du prix, clarté de l'action, promesses exagérées ou trompeuses.
Propose des corrections courtes si nécessaire.
```

🎥 **Texte :**

Étape sept : l'export. 1080p, 30 images par seconde, « Exporter ». Si CapCut signale un élément Pro, retire-le ou remplace-le. Puis regarde la pub en entier sur ton téléphone.

Bravo. Tu viens de faire monter une vraie publicité par l'IA, et tu l'as finie comme un pro.

Idée de pro : fais trois versions avec trois accroches différentes. Demande simplement à l'IA : « Fais v3 et v4, identiques à v2, avec ces deux autres accroches ». Au moment de booster, tu testeras les trois.

✍️ *Afficher : 1 pub → 3 accroches → on garde la gagnante*

**🎯 Exercice :** termine ta pub, passe la checklist, exporte, et crée au moins une 2e version avec une autre accroche. Compare les deux avant de publier.

---

# MODULE 9 : PUBLIER, VENDRE ET ALLER PLUS LOIN

## Leçon 9.1 : Exporter pour chaque plateforme et écrire tes textes de publication avec l'IA
**Durée :** 9 min
**Objectif :** décliner la vidéo par plateforme et préparer tous les textes de publication avec l'IA.

🎥 **Texte :**

Chaque plateforme a ses habitudes.

✍️ *Afficher :*

| Plateforme | Format | À vérifier |
|---|---|---|
| TikTok, Reels, Shorts | 9:16 | Texte dans la zone sûre, couverture |
| Statut WhatsApp | 9:16 | Durée max limitée (elle a déjà changé) : vérifie |
| Fil Facebook / Instagram | 4:5 ou 1:1 | Textes recentrés |
| YouTube classique | 16:9 | Recadrage complet |

🎥 **Texte :**

Pour une version 4:5 : duplique ton projet, change le format, recentre chaque plan (ou utilise le recadrage automatique), vérifie sous-titres et prix. Ou demande à l'IA : « Fais une version 4:5 de PUB-formation-v2, en recentrant les sujets et les textes ». Puis vérifie dans CapCut.

Les textes de publication, maintenant :

```
Voici le texte de ma vidéo : [COLLER]
Mon activité : [ACTIVITÉ], ma ville : [VILLE], mon objectif : [EXEMPLE : messages WhatsApp]
Prépare :
1. 5 titres courts (moins de 60 caractères), sans promesse exagérée
2. Une légende TikTok (2 lignes + appel à l'action)
3. Une description Facebook / Instagram (4 à 6 lignes, emojis modérés)
4. Un titre et une description YouTube Shorts
5. 8 hashtags : 3 larges, 3 de niche, 2 locaux
6. 3 textes de couverture (4 mots max)
7. Le premier commentaire à épingler
```

🎥 **Texte :**

Relis tout, change ce qui ne sonne pas comme toi. Et la couverture : un visage expressif, quatre mots maximum, des couleurs qui contrastent.

**🎯 Exercice :** exporte ta vidéo en 9:16 et en 4:5, prépare tous tes textes avec l'IA, crée ta couverture.

---

## Leçon 9.2 : Publier et booster avec un petit budget
**Durée :** 11 min
**Objectif :** publier proprement, lancer un premier boost maîtrisé et lire les résultats.

🎥 **Texte :**

Publier d'abord. Trois réflexes.

Un : la mention contenu IA. Si ta vidéo contient des images ou des voix réalistes générées par l'IA, active l'étiquette prévue au moment de publier, sur TikTok, Facebook, Instagram ou YouTube. Le nom et l'emplacement peuvent varier. Un montage fait par l'IA avec tes vraies images, ou des sous-titres automatiques, ne demandent en général pas cette mention. Mais les images d'Awa sont générées par l'IA : on la coche.

Deux : la bonne heure, c'est quand TES clients sont sur leur téléphone. Teste plusieurs horaires et regarde tes statistiques.

Trois : la première heure, reste disponible. Réponds aux commentaires et aux messages.

```
Voici un commentaire reçu sous ma vidéo : [COLLER]
Propose 3 réponses courtes, chaleureuses et naturelles, qui invitent à passer sur WhatsApp sans forcer.
```

🎥 **Texte :**

Booster, maintenant. Ma règle : on booste une vidéo qui marche déjà un peu toute seule. L'argent amplifie ce qui marche, il ne répare pas ce qui ne marche pas.

🖥️ **Étapes (Facebook / Instagram) :**
1. Sur ta publication, « Booster la publication » (le nom peut varier).
2. Objectif : recevoir des messages (WhatsApp ou Messenger).
3. Audience : ta ville ou ton pays, l'âge de tes clients.
4. Budget test : par exemple autour de deux mille francs par jour pendant cinq jours. Le minimum dépend de ton pays.
5. Vérifie l'aperçu, valide.

🎥 **Texte :**

Sur TikTok, même principe avec « Promouvoir », et une musique autorisée pour un usage commercial. Pour payer : carte bancaire ou carte virtuelle prépayée rechargeable par Mobile Money. Ne donne jamais tes codes à quelqu'un qui propose de « payer pour toi ».

Après cinq jours, regarde les messages, les commandes, et le coût par message : budget divisé par nombre de messages.

```
J'ai boosté une vidéo pendant [X] jours avec [BUDGET] FCFA.
Résultats : [VUES] vues, [MESSAGES] messages, [COMMANDES] commandes, bénéfice moyen par commande : [MONTANT] FCFA.
Est-ce rentable ? Quelle SEULE chose changer au prochain test (la vidéo, l'accroche ou l'audience) ?
```

**🎯 Exercice :** publie ta vidéo sur 2 plateformes et ton statut WhatsApp. Si ton budget le permet, booste ta meilleure vidéo 3 à 5 jours et calcule ton coût par message ; sinon, prépare tout sans valider.

---

## Leçon 9.3 : Une vidéo longue en plusieurs shorts avec l'IA + ton projet final
**Durée :** 10 min
**Objectif :** transformer une vidéo longue en plusieurs vidéos courtes avec l'IA, et lancer le projet final.

🎥 **Texte :**

Dernière leçon. Un bonus qui va multiplier ton contenu, puis ton projet final.

Tu as fait un live d'une heure ? Une formation filmée ? Dedans, il y a cinq ou dix moments forts. Chacun peut devenir un short.

Option un : CapCut a une fonction souvent appelée « Vidéo longue en shorts » (le nom peut varier), surtout sur ordinateur ou sur la version web. Elle repère des passages, recadre en vertical, ajoute des sous-titres. Elle peut être limitée ou porter la couronne. Et c'est toi qui choisis les extraits : l'IA ne connaît pas ton business.

Option deux : ton IA connectée.

```
Voici la transcription de ma vidéo longue, avec les minutes : [COLLER]
[OU, chemin B : le fichier est ici : CHEMIN]
Trouve les 5 meilleurs moments pour des vidéos courtes de 30 à 60 secondes.
Pour chacun : minutage de début et de fin, accroche, titre à afficher (5 mots max), pourquoi ça intéresse mes clients.
Ensuite, monte chaque moment en projet 9:16 séparé nommé « SHORT-1 » à « SHORT-5 », avec mon bloc « MON STYLE ».
[Chemin C : donne-moi la recette pour les découper moi-même.]
```

🎥 **Texte :**

Un live d'une heure, c'est cinq à dix vidéos courtes, deux semaines de contenu.

✍️ *Afficher le projet final :*
1. Choisis un produit ou un service à toi
2. Écris le script avec l'IA
3. Écris le prompt de montage (avec ton bloc « MON STYLE »)
4. Envoie tes rushes à l'IA
5. Laisse l'IA monter, ouvre le projet dans CapCut
6. Retouche : sous-titres, son, cadrage, prix, appel à l'action, checklist
7. Exporte, publie, note tes résultats à 48 heures

🎥 **Texte :**

Publie ta vidéo. Et si tu as l'offre Premium, envoie-la-moi pour ta correction personnalisée, plan par plan.

N'oublie pas tes bonus : les cent prompts pour monter avec l'IA dans CapCut, et les quatre fiches pratiques, dont le guide des connecteurs, que je mets à jour quand les outils changent.

Regarde le chemin parcouru. Tu sais connecter l'IA à CapCut. Tu sais lui écrire un script et un prompt de montage. Tu sais lui envoyer tes vidéos, ouvrir son travail dans CapCut, et le finir comme un pro.

La première vidéo t'a pris du temps. La dixième ira beaucoup plus vite. Merci de m'avoir fait confiance. J'ai hâte de voir tes vidéos. À très vite !

**🎯 Exercice final :** réalise ton projet final avec les 7 étapes. Publie-le, puis note le lien, le chemin utilisé (A, B ou C), ton temps total et tes résultats à 48 heures.

---

*Fin des scripts. Mis à jour le 20/12/2026 avec le test réel du 19/12/2026 sur le PC de Fabrice (Windows, CapCut 10.0.0.4298) : connecteur VectCutAPI (github.com/sun-guannan/VectCutAPI, communautaire, non officiel, gratuit, licence Apache-2.0, version figée e19f9824d1, dossier à part avec Python isolé, aucun compte ni clé, 11 outils) ; brouillons dans C:\Users\<nom>\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\ (dossier caché, modifiable dans les réglages de CapCut) ; sortie brute = projet à 0 s qui ne s'ouvre pas, version passée par le script d'adaptation (deposer_test.py) = projet qui s'ouvre avec tout son contenu. Leçons concernées : 1.1, 2.1, 2.3, 4.1, 4.3, 8.2.*

*Reste à finaliser avant le tournage : [À FINALISER] commandes exactes de téléchargement de la version testée, de création du venv et d'installation, bloc de configuration pour l'application Claude, commande d'ajout dans Claude Code, commande pour lancer le script d'adaptation. [À CONFIRMER SUR LE PC] nom de l'option « emplacement des brouillons » dans les réglages de CapCut 10, FFmpeg obligatoire ou non, déclaration permanente du connecteur dans Claude (non testée), images + audio + zooms (pub du module 8, non testés), chemin et fonctionnement sur Mac. Tout dépend de la version de CapCut : refaire le test « TEST-connexion » après chaque mise à jour de CapCut, et avant chaque tournage.*

*À revérifier le jour J : disponibilité de CapCut dans ChatGPT dans le pays, noms exacts des menus, fonctions qui portent la couronne, prix de CapCut Pro affiché dans l'application.*
