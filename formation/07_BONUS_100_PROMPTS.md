# Bonus : 100 prompts pour monter avec l'IA dans CapCut
*Formation « Monte tes vidéos avec l'IA dans CapCut ». Rédigé le 23/12/2026. CapCut, ChatGPT, Claude et le connecteur changent souvent : vérifie toujours dans ton application.*

---

## Mode d'emploi (lis ça avant tout)

**1. Copie, remplis, envoie.** Chaque prompt est dans un cadre gris. Tu le copies en entier, tu remplaces tout ce qui est entre [CROCHETS] par tes vraies informations, et tu enlèves les crochets. Exemple : `[TON PRODUIT]` devient `pagnes wax de Hollande à 12 000 FCFA les 6 yards`.

**2. Plus tu donnes de détails, mieux c'est.** Ta ville, tes clients, ton prix, ton numéro, ton ton. « Une vidéo pour ma boutique » donne un résultat banal. « Une vidéo de 30 secondes pour ma boutique de téléphones à Adjamé, pour des étudiants qui ont 80 000 FCFA de budget » donne un résultat qui te ressemble.

**3. Ces prompts marchent avec Claude, ChatGPT ou Gemini.** Sauf la catégorie 3, qui est faite pour le chemin B (Claude + le connecteur VectCutAPI). Les prompts de la catégorie 5 sont faits pour le chemin C (l'IA te dicte, tu cliques).

**4. Pour demander une correction, sois précis.** Ne dis pas « c'est nul, refais ». Dis ce qui ne va pas, où, et ce que tu veux à la place. Et termine toujours par **« Garde tout le reste identique »**, sinon l'IA risque de tout refaire et de casser ce qui marchait. Exemple :
```
Merci. Deux changements seulement :
1. L'accroche est trop longue : 8 mots maximum.
2. Remplace « commandez » par « écris-moi sur WhatsApp ».
Garde tout le reste identique.
```

**5. Deux allers-retours maximum.** Si après deux corrections ce n'est toujours pas ça, finis toi-même dans CapCut. Souvent, cliquer va plus vite qu'expliquer.

**6. Une version = un nom.** v1, v2, v3. Ne remplace jamais une version qui marche.

## Rappel honnête

- **L'IA peut se tromper.** Elle peut mal compter les secondes, inventer un nom de bouton, oublier un plan ou écrire un mauvais prix. **Ouvre toujours le projet dans CapCut et regarde la vidéo en entier** avant de publier. Vérifie surtout les prix, les numéros et les noms.
- **Gratuit ou Pro ?** Dans CapCut, certaines fonctions sont gratuites, d'autres sont réservées à CapCut Pro, et la liste change. Personne (ni l'IA, ni moi) ne peut te garantir qu'une fonction est gratuite chez toi. **Regarde s'il y a la couronne ou le badge « Pro »**. Si oui, prends le plan B gratuit.
- **Le chemin B n'est pas officiel.** Le connecteur VectCutAPI est un outil communautaire, pas un produit de CapCut. Il dépend de ta version de CapCut (avec CapCut 10, il faut le script d'adaptation fourni avec la formation). Règles : CapCut fermé pendant le dépôt, `save_draft` avec `auto_deploy: false`, un nom de projet tout neuf à chaque fois, et ne clique jamais sur un lien « draft_url ». S'il ne marche pas chez toi, le chemin C marche partout.
- **L'IA monte, elle n'invente pas.** Sora, l'outil vidéo d'OpenAI, est fermé, et ce n'est de toute façon pas le sujet ici. Tes vidéos, ce sont tes vrais produits, ton vrai visage, tes vrais clients. Ne fais jamais croire à un faux produit.
- **Tes données.** N'envoie pas en ligne de vidéos privées ni de personnes qui n'ont pas donné leur accord.

---

# Catégorie 1 : Écrire le script parlé (prompts 1 à 10)

### 1. Le script de 30 secondes qui vend
**Quand l'utiliser :** tu as un produit et tu veux une vidéo courte pour TikTok, Reels ou ton statut WhatsApp.
```
Écris le texte parlé d'une vidéo verticale de 30 secondes pour TikTok, Reels et statut WhatsApp.

Mon activité : [EXEMPLE : je vends des pagnes wax et des bazins à Cotonou, marché Dantokpa]
Le produit de la vidéo : [EXEMPLE : pagne wax « fleur de mariage », 6 yards, 12 000 FCFA]
Mes clients : [EXEMPLE : femmes de 25 à 45 ans qui préparent un mariage ou une fête]
Action finale : [EXEMPLE : écrire « PAGNE » sur WhatsApp]

Structure :
- Accroche (0-3 s) : une phrase qui arrête le défilement
- Problème (3-10 s)
- Solution en 3 points maximum (10-25 s)
- Appel à l'action (25-30 s) : une seule action

Règles :
- Français simple et oral, tutoiement, phrases très courtes, une phrase par ligne
- 75 mots maximum
- Pas de formules de robot (« découvrez », « dans un monde où », « n'hésitez pas »)
À la fin, donne le nombre de mots et la durée estimée à voix haute.
```
Conseil : lis le texte à voix haute avec un chronomètre. Si tu dépasses 30 secondes, demande « enlève 15 mots ».

### 2. Dix accroches à tester
**Quand l'utiliser :** ton script est prêt mais la première phrase ne te plaît pas.
```
Voici le script de ma vidéo : [COLLER LE SCRIPT]
Propose-moi 10 accroches différentes pour les 3 premières secondes, 10 mots maximum chacune.
Fais 2 accroches de chaque type :
- une question qui touche un problème
- un chiffre ou un prix
- une erreur que les gens font
- un avant / après
- une phrase surprenante
Mes clients sont [QUI] à [VILLE]. Parle comme on parle vraiment là-bas, sans exagérer.
Classe-les de la plus forte à la moins forte et explique ton choix en une ligne pour les 3 premières.
```
Variante : filme 2 ou 3 accroches différentes et publie la même vidéo avec chacune pour voir laquelle marche le mieux.

### 3. Le script ultra-court de 15 secondes
**Quand l'utiliser :** pour un statut WhatsApp, une story ou une relance rapide.
```
Écris un texte parlé de 15 secondes maximum (40 mots maximum) pour un statut WhatsApp.
Sujet : [EXEMPLE : arrivage de nouvelles perruques et mèches au salon Belle Tresse, Yopougon]
Info clé à dire : [EXEMPLE : à partir de 15 000 FCFA, pose offerte jusqu'à samedi]
Action : [EXEMPLE : « Réponds à ce statut pour réserver »]
Une seule idée, une seule action. Tutoiement, ton chaleureux, une phrase par ligne.
Donne-moi aussi un texte de 5 mots maximum à afficher en gros à l'écran.
```

### 4. Le script de 60 secondes qui raconte
**Quand l'utiliser :** pour expliquer un service, une formation ou raconter l'histoire d'un client.
```
Écris le texte parlé d'une vidéo verticale de 60 secondes (150 mots maximum).
Sujet : [EXEMPLE : comment ma formation en couture a aidé Mariam à ouvrir son atelier à Bamako]
Mon activité : [TON ACTIVITÉ ET TA VILLE]
Public : [QUI]
Action finale : [UNE SEULE ACTION]

Structure en histoire :
1. Accroche (0-3 s)
2. La situation de départ, avec un détail concret (3-15 s)
3. Le déclic (15-30 s)
4. Le résultat, avec un fait vérifiable, jamais un chiffre inventé (30-50 s)
5. Appel à l'action (50-60 s)

Règles : oral, tutoiement, une phrase par ligne, pas de promesses exagérées.
Marque entre [ ] chaque endroit où je dois mettre un fait réel que tu ne connais pas.
```
Conseil : ne laisse jamais l'IA inventer un témoignage ou un chiffre. Remplis les [ ] avec du vrai.

### 5. Humaniser un script trop « robot »
**Quand l'utiliser :** le texte de l'IA est trop parfait, il ne sonne pas comme toi.
```
Réécris ce texte pour qu'il sonne 100 % naturel, comme si je parlais à une amie au téléphone.
Je suis [EXEMPLE : une coiffeuse de Lomé, j'ai un ton joyeux et direct].
Enlève les mots compliqués et les formules de publicité.
Ajoute une expression du quotidien de [TON PAYS] seulement si c'est naturel, une seule maximum.
Garde la même durée et la même structure.
Texte : [COLLER]
Montre-moi ensuite les 3 phrases que tu as le plus changées, avant et après.
```

### 6. Le script pour un restaurant ou un maquis
**Quand l'utiliser :** tu veux donner faim et faire venir du monde ou faire commander en livraison.
```
Écris le texte parlé d'une vidéo verticale de 30 secondes pour mon restaurant.
Restaurant : [EXEMPLE : Chez Tantie Adjo, maquis à Cocody Angré]
Plat vedette : [EXEMPLE : poulet braisé + attiéké, 3 500 FCFA]
Ce qui nous rend différents : [EXEMPLE : poulet mariné la veille, livraison en 30 minutes dans le quartier]
Action : [EXEMPLE : commander sur WhatsApp]
Le texte doit décrire ce qu'on voit et ce qu'on entend : le grésillement, la fumée, la sauce.
Une phrase par ligne, 75 mots maximum.
Pour chaque phrase, propose entre parenthèses le plan à filmer qui va avec.
```

### 7. Le script de présentation (« Qui je suis »)
**Quand l'utiliser :** pour ta vidéo épinglée, ta page Facebook ou le début d'une formation.
```
Écris le texte d'une vidéo de présentation de 45 secondes, face caméra.
Moi : [PRÉNOM, MÉTIER, VILLE, DEPUIS COMBIEN DE TEMPS]
Ce que je fais pour mes clients : [EN UNE PHRASE]
Une preuve réelle : [EXEMPLE : 300 tenues cousues pour des mariages depuis 2021]
Ce que je veux que la personne fasse : [ACTION]
Ton : simple, humble, chaleureux. Pas de « je suis passionné », pas de superlatifs.
Une phrase par ligne. Termine par une phrase qui donne envie de me suivre.
```

### 8. Le script pour un événement ou une église
**Quand l'utiliser :** pour annoncer un concert, une conférence, une veillée, une kermesse ou un culte spécial.
```
Écris le texte parlé d'une vidéo d'annonce de 30 secondes.
Événement : [EXEMPLE : grande veillée de prière de fin d'année]
Organisateur : [EXEMPLE : église Évangélique de la Grâce, Akpakpa]
Date, heure, lieu : [À REMPLIR]
Prix ou entrée : [EXEMPLE : entrée libre / 5 000 FCFA]
Ce qu'on va vivre : [2 OU 3 POINTS]
Action : [EXEMPLE : partager la vidéo à 3 personnes]
Ton : [chaleureux et respectueux / festif]. Une phrase par ligne.
Répète la date et le lieu deux fois : au début et à la fin.
Vérifie que la date et le jour de la semaine correspondent, et dis-moi si tu as un doute.
```

### 9. Transformer un message vocal en script
**Quand l'utiliser :** tu expliques bien à l'oral, mais tu bloques à l'écrit.
```
Voici la transcription d'un vocal où j'explique mon produit avec mes mots : [COLLER]
Transforme-le en texte parlé de [DURÉE] secondes pour une vidéo verticale.
Garde mes expressions et ma façon de parler, enlève seulement les répétitions et les « euh ».
Structure : accroche, problème, solution, appel à l'action [ACTION].
Une phrase par ligne. Ne rajoute aucune information que je n'ai pas dite.
```
Astuce : enregistre-toi sur WhatsApp en t'envoyant un vocal, puis fais-le transcrire (ou tape-le).

### 10. Trois versions du même script pour trois publics
**Quand l'utiliser :** tu vends le même produit à des clients très différents.
```
Voici mon script : [COLLER]
Réécris-le en 3 versions de même durée, une pour chaque public :
1. [EXEMPLE : étudiants qui cherchent un téléphone pas cher]
2. [EXEMPLE : commerçants qui ont besoin d'une grosse batterie]
3. [EXEMPLE : parents qui achètent un cadeau]
Garde le même produit, le même prix [PRIX] et la même action finale.
Change l'accroche, le problème et les exemples.
Présente les 3 versions côte à côte dans un tableau.
```

---

# Catégorie 2 : Le plan de montage plan par plan (prompts 11 à 20)

### 11. Le plan de montage complet en tableau
**Quand l'utiliser :** ton script est prêt et tu as filmé. C'est le prompt de base du module 3.
```
Voici le texte parlé de ma vidéo verticale de [DURÉE] secondes : [COLLER]
Voici mes fichiers : [EXEMPLE : 01-face-camera.mp4 (35 s), 02-gros-plan-pagne.mp4 (6 s), 03-cliente-essaie.mp4 (5 s), 04-etiquette-prix.jpg]

Fais-moi un plan de montage en tableau :
N° | Début-fin (s) | Texte dit | Fichier à utiliser | Ce qu'on voit | Texte affiché en gros (5 mots max) | Effet (zoom, coupe) | Son

Règles :
- Un changement d'image toutes les 2 à 4 secondes
- Mon visage et mes vrais produits sont toujours filmés, jamais inventés
- Coupes franches, transitions très rares, 2 effets sonores maximum
S'il manque une image pour une ligne, dis-moi quoi filmer (cadrage + astuce).
Vérifie à la fin que le total des durées fait bien [DURÉE] secondes.
```

### 12. La liste des plans à filmer avant de tourner
**Quand l'utiliser :** tu n'as encore rien filmé et tu veux savoir quoi tourner.
```
Voici mon script : [COLLER]
Je filme avec mon téléphone, seul(e), dans [EXEMPLE : ma boutique de cosmétiques à Douala, petite pièce, lumière de la fenêtre].
Fais-moi la liste de tous les plans à filmer, dans l'ordre le plus pratique (pas forcément l'ordre de la vidéo).
Pour chaque plan : nom de fichier à donner (01-..., 02-...), cadrage (gros plan, plan moyen), durée à filmer, et une astuce simple.
Ajoute 5 plans d'illustration (B-roll) que je pourrai réutiliser dans d'autres vidéos.
Termine par une checklist de 5 points à vérifier avant de filmer (lumière, son, téléphone à la verticale...).
```

### 13. Le plan de montage pour un diaporama photos
**Quand l'utiliser :** tu n'as que des photos de tes produits, pas de vidéo.
```
J'ai seulement des photos pour cette vidéo : [EXEMPLE : 8 photos de robes en bazin, robe1.jpg à robe8.jpg]
Et une voix off de [DURÉE] secondes avec ce texte : [COLLER]
Fais un plan de montage en tableau : N° | Début-fin (s) | Photo | Mouvement (zoom lent avant, zoom arrière, glissement) | Texte à l'écran | Phrase de la voix off
Règles : chaque photo reste entre 2 et 4 secondes, le mouvement change d'une photo à l'autre, le prix apparaît sur la photo du produit le plus vendu.
```

### 14. Coller le plan sur le rythme de la musique
**Quand l'utiliser :** ta vidéo est sans voix, juste de la musique, et tu veux couper sur les temps forts.
```
Ma vidéo dure [DURÉE] secondes, sans voix, avec une musique à [EXEMPLE : 100] BPM (si tu ne connais pas les BPM, dis-moi comment les trouver).
Mes plans : [LISTE DES FICHIERS]
Fais un plan de montage où chaque coupe tombe sur un temps de la musique.
Donne pour chaque plan : fichier, début et fin en secondes, et sur quel temps il commence.
Mets les plans les plus forts sur les moments forts de la musique : [EXEMPLE : le refrain commence à 0:12].
```
Conseil : dans CapCut, les marqueurs de rythme t'aident à placer les coupes. Selon ta version, la détection automatique peut porter la couronne : regarde, sinon pose les marqueurs à la main.

### 15. Le plan avec les textes à l'écran seulement
**Quand l'utiliser :** tu veux juste savoir quoi écrire en gros, à quel moment.
```
Voici mon script avec les minutages : [COLLER]
Propose les textes à afficher en gros à l'écran (pas les sous-titres) : 5 mots maximum chacun, 6 textes maximum pour toute la vidéo.
Pour chacun : moment d'apparition, durée, position (haut, centre), et le mot à mettre en couleur.
Le prix [PRIX] et l'action [ACTION] doivent être affichés. Écris le prix exactement comme ça : [EXEMPLE : 12 000 FCFA].
```

### 16. Vérifier qu'un plan de montage tient la route
**Quand l'utiliser :** tu as fait ton plan toi-même et tu veux un avis avant de monter.
```
Voici mon plan de montage : [COLLER LE TABLEAU]
Relis-le comme un monteur professionnel exigeant. Vérifie :
1. Est-ce que l'accroche arrive bien dans les 3 premières secondes ?
2. Y a-t-il un plan qui reste plus de 5 secondes sans changement ?
3. Le total des durées fait-il bien [DURÉE] secondes ?
4. Le prix et l'appel à l'action sont-ils visibles assez longtemps (au moins 2 secondes) ?
5. Y a-t-il trop d'effets ou de transitions ?
Donne tes remarques en liste numérotée, puis le tableau corrigé.
```

### 17. Plan de montage pour un tutoriel ou une formation
**Quand l'utiliser :** tu montres comment faire quelque chose (une coiffure, une recette, un logiciel).
```
Je fais une vidéo tutoriel de [DURÉE] secondes : [EXEMPLE : comment faire des nattes collées en 5 étapes].
Mes rushes : [LISTE]
Fais un plan de montage où chaque étape a :
- un texte à l'écran « Étape 1 : ... » (4 mots maximum après le numéro)
- un plan large puis un gros plan sur les mains
- une accélération si l'étape est longue (dis de combien)
Commence par le résultat final pendant 2 secondes (pour donner envie), puis les étapes.
```

### 18. Plan pour une vidéo avant / après
**Quand l'utiliser :** coiffure, couture, retouche, réparation de téléphone, ménage, décoration.
```
Je fais une vidéo avant / après de [DURÉE] secondes : [EXEMPLE : écran de téléphone cassé réparé en 20 minutes].
Mes fichiers : [LISTE]
Fais un plan de montage avec :
- l'« après » montré une demi-seconde au tout début (accroche)
- l'« avant » avec un texte « AVANT »
- 3 à 5 plans rapides du travail
- la révélation de l'« après » sur un temps fort de la musique
- le prix et le contact à la fin
Donne les secondes exactes de chaque plan.
```

### 19. Adapter un plan de 60 secondes en 15 secondes
**Quand l'utiliser :** tu as une vidéo longue et tu veux une version courte pour le statut ou la pub.
```
Voici mon plan de montage de 60 secondes : [COLLER]
Fais-en une version de 15 secondes maximum.
Garde : l'accroche, le meilleur plan du produit, le prix, l'appel à l'action.
Dis-moi quels plans tu enlèves et pourquoi, en une ligne chacun.
Donne le nouveau tableau avec les secondes, et vérifie que le total ne dépasse pas 15 secondes.
```

### 20. Le plan de montage à partir d'une simple idée
**Quand l'utiliser :** tu n'as ni script ni rushes, juste une idée.
```
J'ai une idée de vidéo : [EXEMPLE : montrer une journée dans mon atelier de couture à Ouagadougou].
Durée visée : [DURÉE] secondes, format 9:16, pour [PLATEFORME].
Propose-moi en une seule réponse :
1. Un texte parlé court (une phrase par ligne)
2. Le plan de montage en tableau (N° | secondes | ce qu'on voit | texte à l'écran)
3. La liste des plans à filmer avec mon téléphone
Reste simple : je filme seul(e), sans matériel spécial.
```

---

# Catégorie 3 : Prompts de montage pour l'IA connectée à CapCut, chemin B (prompts 21 à 30)

*À utiliser avec Claude (application ordinateur) ou Claude Code + le connecteur VectCutAPI. Rappel des règles : CapCut **fermé**, un **nom tout neuf** à chaque projet, `save_draft` avec `auto_deploy: false`, puis dépôt avec le **script d'adaptation** fourni dans la formation. Ces prompts ne donnent pas de réglages techniques précis : ils demandent à Claude de lire lui-même les réglages de chaque outil, et de te dire si un réglage n'existe pas au lieu de l'inventer.*

*Testé le 19/12/2026 avec CapCut 10 : create_draft, add_video, add_text, save_draft. **[À CONFIRMER SUR LE PC] : add_image, add_audio, add_subtitle et add_video_keyframe n'ont pas encore été testés.** Si l'un d'eux ne donne rien dans CapCut, fais cette partie toi-même dans CapCut.*

### 21. Vérifier que le connecteur est là
**Quand l'utiliser :** au début de chaque séance de travail, avant de monter.
```
Avant de commencer, vérifie que tu as accès au connecteur CapCut (VectCutAPI).
Fais-moi la liste des outils que tu vois, avec une ligne chacun pour dire à quoi il sert.
Pour create_draft, add_video, add_text et save_draft, dis-moi quels réglages ils acceptent (tels qu'ils sont décrits dans l'outil, sans rien inventer).
Ne crée rien pour l'instant.
```
Conseil : si Claude ne voit pas les outils, ferme complètement Claude et rouvre-le (leçon 2.3).

### 22. Créer le projet vide au bon format
**Quand l'utiliser :** pour démarrer un nouveau projet vertical, étape par étape.
```
Avec le connecteur CapCut, crée un nouveau brouillon avec create_draft, au format vertical 9:16, 1080x1920.
Le projet s'appellera « [NOM-TOUT-NEUF]-v1 » (ce nom n'existe pas encore dans mon CapCut).
N'ajoute rien d'autre pour l'instant.
Dis-moi l'identifiant du brouillon créé et quels réglages tu as utilisés.
Ne m'envoie pas de lien vers un site extérieur.
```

### 23. Le montage complet à partir du plan de montage
**Quand l'utiliser :** c'est LE prompt du chemin B. Tu as ton plan de montage (catégorie 2) et tes fichiers bien nommés.
```
Tu es un monteur vidéo professionnel. Avec le connecteur CapCut (VectCutAPI), crée un brouillon nommé « [NOM]-v1 ».
Ce nom est tout neuf : n'utilise jamais le nom d'un projet qui existe déjà.

1. FORMAT : create_draft en vertical 9:16, 1080x1920. Durée totale visée : [DURÉE] secondes.
2. PLANS : avec add_video, pose ces fichiers dans cet ordre, en gardant seulement les passages indiqués :
[EXEMPLE :
C:\Videos\pagne\01-face-camera.mp4 : de 0 à 4 s
C:\Videos\pagne\02-gros-plan-pagne.mp4 : de 1 à 4 s
C:\Videos\pagne\03-cliente-essaie.mp4 : de 0 à 5 s]
3. TEXTES : avec add_text, « [ACCROCHE] » sur les 3 premières secondes ; « [PRIX] » quand je dis le prix ; « [APPEL À L'ACTION] » sur les 3 dernières secondes.
4. Pas de sous-titres : je les ferai dans CapCut.
5. ENREGISTREMENT : save_draft avec auto_deploy: false. Ne dépose rien dans CapCut : je le ferai avec le script d'adaptation.

Avant de lancer quoi que ce soit, résume ton plan en 5 lignes et pose-moi tes questions.
Si un réglage que je demande n'existe pas dans l'outil, dis-le-moi au lieu de l'inventer.
À la fin, donne-moi : le dossier où le brouillon est enregistré, la liste des plans posés avec leurs secondes, et la durée totale.
```
Conseil : évite les accents et les espaces dans les noms de fichiers et de dossiers, ça évite les médias manquants.

### 24. Ajouter seulement les textes à l'écran
**Quand l'utiliser :** tes plans sont déjà dans un brouillon et tu veux ajouter les textes dans une nouvelle version.
```
Avec le connecteur CapCut, crée un nouveau brouillon « [NOM]-v2 » qui reprend exactement les mêmes plans que « [NOM]-v1 », dans le même ordre et avec les mêmes secondes : [RAPPELER LA LISTE DES PLANS].
Ajoute ensuite avec add_text :
- « [TEXTE 1] » de [X] à [Y] s, en haut de l'écran
- « [TEXTE 2] » de [X] à [Y] s, au centre
- « [TEXTE 3] » de [X] à [Y] s
Reste dans la zone sûre : jamais tout en bas, jamais collé au bord droit.
Si l'outil ne permet pas de choisir la position ou la couleur, dis-le-moi : je le ferai dans CapCut.
Enregistre avec save_draft et auto_deploy: false. Ne touche pas à « [NOM]-v1 ».
```

### 25. Monter un diaporama de photos (images)
**Quand l'utiliser :** tu n'as que des photos de produits. **[À CONFIRMER SUR LE PC] : add_image non testé.**
```
Avec le connecteur CapCut, crée un brouillon vertical 9:16, 1080x1920, nommé « [NOM]-photos-v1 ».
Avec add_image, pose ces photos dans cet ordre, [3] secondes chacune :
[EXEMPLE : C:\Videos\cosmetiques\01-savon-noir.jpg, 02-beurre-karite.jpg, 03-huile-coco.jpg, 04-coffret.jpg]
Ajoute avec add_text le nom et le prix de chaque produit sur sa photo : [EXEMPLE : « Savon noir : 1 500 FCFA »].
Si tu peux faire un zoom lent sur chaque photo avec add_video_keyframe, explique-moi d'abord comment, sans inventer de réglage. Sinon, laisse sans zoom : je le ferai dans CapCut.
Enregistre avec save_draft et auto_deploy: false.
À la fin, liste ce qui a marché et ce que tu n'as pas pu faire.
```

### 26. Ajouter la voix off et la musique
**Quand l'utiliser :** ta vidéo est montée et tu veux poser le son. **[À CONFIRMER SUR LE PC] : add_audio non testé.**
```
Avec le connecteur CapCut, crée « [NOM]-v2 » avec exactement les mêmes plans et textes que la v1 : [RAPPELER].
Ajoute avec add_audio :
- ma voix off [CHEMIN]\voix-off.mp3, depuis le début, volume normal
- la musique [CHEMIN]\musique.mp3, sur toute la vidéo, volume bas (environ 15 % si l'outil permet de régler le volume)
La musique ne doit jamais couvrir la voix.
Si l'outil ne permet pas de régler le volume, dis-le-moi : je le baisserai dans CapCut.
Vérifie avec get_video_duration que la voix off ne dépasse pas la durée de la vidéo, et dis-moi les deux durées.
Enregistre avec save_draft et auto_deploy: false.
```
Conseil : utilise seulement une musique que tu as le droit d'utiliser (voir catégorie 7).

### 27. Les zooms lents et les punch-in
**Quand l'utiliser :** pour donner du mouvement à des photos ou à un face caméra. **[À CONFIRMER SUR LE PC] : add_video_keyframe non testé.**
```
Je veux ajouter du mouvement dans un nouveau brouillon « [NOM]-v3 » (mêmes plans et textes que la v2 : [RAPPELER]).
Regarde d'abord les réglages de l'outil add_video_keyframe et explique-moi en 3 lignes ce qu'il permet de faire.
Ensuite, si c'est possible :
- zoom lent de 100 % à 110 % sur chaque photo, du début à la fin de la photo
- léger zoom avant rapide (punch-in) sur mon visage à [X] s et à [Y] s, quand je dis les phrases importantes
Si l'outil ne permet pas exactement ça, ne force pas : dis-moi ce qu'il permet, et je ferai le reste dans CapCut avec les images clés.
Enregistre avec save_draft et auto_deploy: false.
```

### 28. Ajouter des sous-titres à partir d'un fichier
**Quand l'utiliser :** tu as déjà un fichier de sous-titres (.srt) corrigé. **[À CONFIRMER SUR LE PC] : add_subtitle non testé.**
```
J'ai un fichier de sous-titres déjà corrigé : [CHEMIN]\sous-titres.srt
Regarde les réglages de l'outil add_subtitle et dis-moi s'il accepte ce type de fichier.
Si oui, crée « [NOM]-v4 » (mêmes plans, textes et sons que la v3 : [RAPPELER]) et ajoute ces sous-titres.
Si non, ne fais rien et explique-moi pourquoi : je les ferai avec les sous-titres automatiques de CapCut.
Enregistre avec save_draft et auto_deploy: false.
```
Plan B : dans la plupart des cas, les sous-titres se font plus facilement directement dans CapCut (module 5).

### 29. Le test rapide après une mise à jour de CapCut
**Quand l'utiliser :** CapCut vient de se mettre à jour. Avant un vrai projet, tu testes.
```
CapCut vient de se mettre à jour. Fais un petit test avec le connecteur CapCut :
crée un brouillon nommé « TEST-[DATE] » (nom tout neuf), vertical 9:16, 1080x1920.
Pose [CHEMIN]\01-test.mp4 pendant 3 secondes, puis ajoute le texte « Test OK ».
Enregistre avec save_draft et auto_deploy: false. Ne dépose rien dans CapCut.
Dis-moi dans quel dossier le brouillon est enregistré. Rien d'autre.
```
Ensuite : CapCut fermé, dépose avec le script d'adaptation, ouvre CapCut, et vérifie que la durée n'est pas zéro.

### 30. Le compte rendu avant de déposer
**Quand l'utiliser :** à la fin de chaque montage, avant de lancer le script d'adaptation.
```
Avant que je dépose le brouillon dans CapCut, fais-moi un compte rendu précis :
1. Le nom exact du brouillon et le dossier où il est enregistré
2. Le format et la durée totale
3. La liste des plans dans l'ordre, avec leur début et leur fin
4. La liste des textes, avec leur moment d'apparition
5. Les sons ajoutés
6. Ce que je t'ai demandé et que tu n'as pas pu faire
7. Confirme que save_draft a bien été utilisé avec auto_deploy: false
N'invente rien : si tu n'es pas sûr d'un point, écris « à vérifier dans CapCut ».
```

---

# Catégorie 4 : Analyse des rushes et des vidéos de référence (prompts 31 à 40)

*Selon ton IA et ton compte : Gemini peut regarder une vidéo que tu lui envoies ; ChatGPT accepte des fichiers vidéo selon ton compte ; Claude analyse très bien des captures d'écran (envoie 4 ou 5 images prises à différents moments). Si ton IA ne peut pas lire la vidéo, décris-la en deux mots par fichier.*

### 31. Décrire et noter chaque rush
**Quand l'utiliser :** tu as filmé beaucoup et tu ne sais plus ce qu'il y a dans quel fichier.
```
Voici mes rushes pour la vidéo [SUJET] : [FICHIERS JOINTS OU LISTE]
Pour chaque fichier, donne-moi dans un tableau :
Fichier | Ce qu'on voit | Ce qu'on entend | Meilleur passage (de ... à ... s) | Problèmes (flou, son, lumière, hésitation) | Note sur 5
Sois honnête : si un rush est inutilisable, dis-le.
Si tu ne peux pas voir ou entendre un fichier, écris « non lu » au lieu de deviner.
```

### 32. Choisir la meilleure prise
**Quand l'utiliser :** tu as filmé la même phrase plusieurs fois.
```
J'ai filmé la phrase « [PHRASE] » plusieurs fois : [FICHIERS OU CAPTURES].
Compare les prises et choisis la meilleure selon : clarté de la voix, énergie, regard caméra, pas d'hésitation, lumière.
Donne-moi le classement et explique en une ligne pourquoi la première est la meilleure.
Si deux prises sont presque égales, dis-le : je choisirai moi-même.
```

### 33. Trouver les minutages des meilleures phrases
**Quand l'utiliser :** tu as un long face caméra et tu veux garder seulement le meilleur.
```
Voici mon face caméra de [DURÉE] : [FICHIER]
Je veux une vidéo finale de [DURÉE FINALE] secondes.
Donne-moi la liste des passages à garder, dans l'ordre, avec début et fin en secondes et la phrase dite.
Coupe les silences, les « euh », les répétitions et les phrases ratées.
Ne coupe jamais au milieu d'un mot : laisse un petit quart de seconde avant et après.
Vérifie que le total fait bien environ [DURÉE FINALE] secondes.
```
Conseil : vérifie les secondes dans CapCut, l'IA peut se décaler d'une ou deux secondes.

### 34. Analyser le style d'une vidéo de référence
**Quand l'utiliser :** tu as vu une vidéo dont tu adores le style et tu veux le même esprit.
```
Voici une vidéo de référence dont j'aime le style [OU : voici 5 captures d'écran prises à différents moments].
Analyse-la comme un monteur professionnel :
1. Rythme : durée moyenne des plans, nombre de coupes
2. Textes à l'écran : taille, position, couleur, animation
3. Mouvements de caméra et zooms
4. Musique et effets sonores
5. Structure : comment elle accroche, comment elle finit
Ensuite, transforme cette analyse en 8 consignes de montage que je pourrai ajouter à mon prompt de montage.
Ne copie pas son contenu, seulement son style.
```

### 35. Imiter le rythme d'une référence avec mes propres rushes
**Quand l'utiliser :** tu as l'analyse de la référence (prompt 34) et tes rushes analysés (prompt 31).
```
Voici les consignes de style tirées de ma vidéo de référence : [COLLER LES 8 CONSIGNES]
Voici mes rushes avec leurs meilleurs passages : [COLLER LE TABLEAU DU PROMPT 31]
Fais un plan de montage de [DURÉE] secondes qui suit ce rythme avec MES images uniquement.
Si mes rushes ne permettent pas de suivre une consigne (par exemple pas assez de plans), dis-le et propose une solution simple.
Format : N° | secondes | fichier et passage | texte à l'écran | effet.
```

### 36. Comparer deux vidéos de référence
**Quand l'utiliser :** tu hésites entre deux styles.
```
Voici deux vidéos de référence (ou des captures de chacune) : A = [DESCRIPTION], B = [DESCRIPTION].
Mon produit : [PRODUIT], mes clients : [QUI].
Compare-les dans un tableau : rythme, textes, musique, ambiance, difficulté à refaire avec un téléphone.
Dis-moi lequel des deux styles convient le mieux à mes clients et pourquoi, en 3 lignes.
```

### 37. Repérer ce qu'il manque avant de monter
**Quand l'utiliser :** avant le montage, pour ne pas découvrir trop tard qu'un plan manque.
```
Voici mon plan de montage : [COLLER]
Et voici les rushes que j'ai vraiment : [LISTE AVEC DESCRIPTION]
Compare les deux. Dis-moi :
- les lignes du plan qui n'ont pas de rush correspondant
- les rushes que je n'utilise pas mais qui pourraient servir
- pour chaque plan manquant : comment le filmer en 2 minutes avec mon téléphone, ou par quoi le remplacer (photo, texte, autre plan)
```

### 38. Analyser une vidéo qui a bien marché
**Quand l'utiliser :** une de tes vidéos a fait beaucoup de vues et tu veux comprendre pourquoi.
```
Cette vidéo a bien marché : [FICHIER OU CAPTURES + DESCRIPTION]
Ses résultats : [EXEMPLE : 12 000 vues, 45 messages WhatsApp, 200 partages]
Une autre vidéo a peu marché : [FICHIER OU DESCRIPTION + RÉSULTATS]
Compare les deux : accroche, durée, rythme, textes, son, appel à l'action.
Donne 5 hypothèses sur ce qui a fait la différence, et pour chacune, un test simple à faire dans ma prochaine vidéo.
Reste prudent : ce sont des hypothèses, pas des certitudes.
```

### 39. Décrire mes rushes quand l'IA ne peut pas les voir
**Quand l'utiliser :** ton IA ne lit pas les vidéos. Tu l'aides à t'aider.
```
Mon IA ne peut pas regarder mes vidéos, alors je te les décris :
[EXEMPLE :
01-face.mp4 (40 s) : moi face caméra, je présente le savon, bonne lumière, j'hésite à 0:12
02-mains.mp4 (8 s) : mes mains coupent le savon, très net
03-cliente.mp4 (6 s) : une cliente sourit, son pas bon]
Avec ces infos, fais-moi le plan de montage de [DURÉE] secondes.
Pose-moi d'abord jusqu'à 3 questions si une information te manque.
```

### 40. Extraire les images clés d'une vidéo avec Claude Code
**Quand l'utiliser :** tu travailles avec Claude Code sur ton ordinateur et tu veux que Claude « voie » une vidéo.
```
Dans le dossier [CHEMIN DU DOSSIER], il y a la vidéo [NOM].mp4.
Extrais 6 images réparties sur toute la durée (au début, au milieu, à la fin) et range-les dans un nouveau sous-dossier « captures ».
Ne modifie pas et ne supprime pas la vidéo d'origine.
Avant de lancer une commande, montre-la-moi et explique-la en une ligne.
Ensuite, regarde ces images et décris le style de la vidéo : cadrage, couleurs, textes à l'écran.
```
Conseil : lis toujours la commande avant de l'accepter. Si un outil comme FFmpeg manque, Claude te le dira : **[À CONFIRMER SUR LE PC]**.

---

# Catégorie 5 : La recette de montage, chemin C (prompts 41 à 50)

*Le chemin C marche partout : avec Claude, ChatGPT ou Gemini, en version gratuite, sur ordinateur ou sur téléphone. L'IA réfléchit, tes mains exécutent. Les noms de boutons de CapCut peuvent changer d'une version à l'autre : si tu ne trouves pas un bouton, envoie une capture d'écran à l'IA (prompt 49).*

### 41. La recette complète, du projet vide à l'export
**Quand l'utiliser :** c'est LE prompt du chemin C.
```
Tu es mon monteur vidéo. Je monte dans CapCut sur [ordinateur / téléphone], je suis débutant(e).
Vidéo : [SUJET], format 9:16, durée visée : [DURÉE] secondes.
Mon script : [COLLER]
Mes fichiers : [EXEMPLE : 01-face-camera.mp4 (35 s), 02-gros-plan-bouteille.mp4 (6 s), 03-cliente.mp4 (5 s), voix-off.mp3, musique.mp3]

Donne-moi une recette de montage numérotée, du projet vide jusqu'à l'export :
- quel fichier placer, dans quel ordre
- où couper (en secondes) et combien de temps garder chaque plan
- quels textes afficher, à quel moment
- le volume de la musique
Une action par étape, avec des phrases courtes.
Si un nom de bouton peut varier selon la version de CapCut, dis-le.
Signale les fonctions qui peuvent porter la couronne (CapCut Pro), avec une alternative gratuite.
```

### 42. La recette à partir de mon plan de montage
**Quand l'utiliser :** tu as déjà ton tableau (catégorie 2).
```
Voici mon plan de montage : [COLLER LE TABLEAU]
Transforme-le en recette numérotée à faire dans CapCut sur [ordinateur / téléphone].
Groupe les étapes en 4 parties : 1. Importer et placer, 2. Couper, 3. Textes, 4. Son et export.
À la fin de chaque partie, ajoute une ligne « Vérifie que... » pour que je sache si j'ai bien fait.
```

### 43. La recette pas à pas, une étape à la fois
**Quand l'utiliser :** tu as peur de te perdre dans une longue liste.
```
Je veux monter cette vidéo dans CapCut sur [ordinateur / téléphone] : [COLLER LE PLAN OU LE PROMPT DE MONTAGE]
Donne-moi une seule étape à la fois. Attends que j'écrive « OK » avant de donner la suivante.
Si j'écris « bloqué », pose-moi une question simple pour comprendre où je suis.
Commence par l'étape 1.
```
Astuce : idéal sur téléphone, l'IA dans une fenêtre, CapCut dans l'autre.

### 44. La recette pour un diaporama photos calé sur la musique
**Quand l'utiliser :** tu as des photos et une musique, pas de voix.
```
Donne-moi la recette CapCut [ordinateur / téléphone] pour monter un diaporama vertical 9:16 de [DURÉE] secondes.
Photos : [EXEMPLE : 10 photos de gâteaux d'anniversaire, gateau01.jpg à gateau10.jpg]
Musique : [FICHIER], le rythme est [lent / moyen / rapide].
Je veux : chaque photo qui change sur un temps de la musique, un zoom lent sur chaque photo, le prix « [EXEMPLE : à partir de 15 000 FCFA] » sur la dernière photo, et « [ACTION] » à la fin.
Explique comment faire le zoom avec les images clés (keyframes) étape par étape, sans utiliser d'effet payant.
```

### 45. La recette pour supprimer les silences
**Quand l'utiliser :** ton face caméra est plein de pauses et de « euh ».
```
J'ai un face caméra de [DURÉE] dans CapCut sur [ordinateur / téléphone].
Explique-moi deux façons d'enlever les silences et les hésitations :
1. Avec la fonction automatique de CapCut (dis-moi où elle se trouve en général, que le nom peut varier, et qu'elle peut porter la couronne)
2. À la main, avec l'outil de coupe, si la fonction automatique n'est pas disponible ou est payante chez moi
Pour la méthode à la main, donne une recette numérotée simple, avec le raccourci clavier si je suis sur ordinateur.
```

### 46. La recette pour la fin de la vidéo (prix + appel à l'action)
**Quand l'utiliser :** ta vidéo est montée mais la fin est molle.
```
Donne-moi la recette CapCut [ordinateur / téléphone] pour une fin de vidéo de 4 secondes qui fait agir :
- le prix « [ANCIEN PRIX] » barré et « [NOUVEAU PRIX] » en très gros
- le texte « [ACTION, EXEMPLE : Écris PAGNE sur WhatsApp] » dans la zone sûre
- une petite flèche ou un emoji qui bouge vers le bas
- un petit son au moment du prix
Pour chaque élément, propose une option sans couronne si la première idée est payante.
```

### 47. La recette d'export pour chaque plateforme
**Quand l'utiliser :** ta vidéo est finie et tu veux l'exporter proprement.
```
Ma vidéo est finie dans CapCut sur [ordinateur / téléphone]. Je veux la publier sur [TikTok, Reels, statut WhatsApp, Facebook].
Donne-moi la recette d'export : résolution, images par seconde, qualité.
Dis-moi s'il vaut mieux faire un seul export ou plusieurs, et pourquoi.
Ajoute une checklist de 6 points à vérifier avant d'appuyer sur « Exporter » (couronnes Pro, fautes, prix, son, durée, zone sûre).
```

### 48. Recette « je n'ai que 10 minutes »
**Quand l'utiliser :** tu es pressé(e), il faut publier aujourd'hui.
```
Je n'ai que 10 minutes pour monter une vidéo de [DURÉE] secondes dans CapCut sur téléphone.
Mes fichiers : [LISTE]. Message à faire passer : [MESSAGE]. Action : [ACTION].
Donne-moi la recette la plus courte possible : 10 étapes maximum.
Garde seulement l'essentiel : couper, un texte d'accroche, le prix, les sous-titres, l'export.
Dis-moi ce que je sacrifie et que je pourrai ajouter la prochaine fois.
```

### 49. Débloquer avec une capture d'écran
**Quand l'utiliser :** tu ne trouves pas un bouton, ou CapCut ne fait pas ce que la recette dit.
```
Je suis à l'étape [NUMÉRO] de ta recette : « [COLLER L'ÉTAPE] ».
Voici une capture d'écran de mon CapCut [ordinateur / téléphone].
Je ne trouve pas [CE QUE TU CHERCHES].
Regarde la capture et dis-moi exactement où cliquer, en décrivant la position (en haut à droite, sous la vidéo...).
Si tu ne vois pas ce bouton sur la capture, dis-le franchement et propose une autre façon de faire.
```

### 50. Transformer une recette en checklist réutilisable
**Quand l'utiliser :** tu fais souvent le même type de vidéo et tu veux une méthode fixe.
```
Voici la recette qu'on a utilisée pour ma dernière vidéo : [COLLER]
Transforme-la en checklist réutilisable pour toutes mes prochaines vidéos de [TYPE, EXEMPLE : présentation de nouveau produit].
Mets des cases ☐, 20 lignes maximum, groupées en : avant de filmer, montage, finitions, export, publication.
Remplace les détails propres à cette vidéo par des [CROCHETS] que je remplirai la prochaine fois.
```

---

# Catégorie 6 : Sous-titres (prompts 51 à 60)

*Les sous-titres automatiques de CapCut peuvent porter la couronne selon ta version : regarde chez toi. Plan B gratuit : l'IA te prépare le texte découpé, et tu le colles à la main.*

### 51. Découper le texte en lignes de sous-titres
**Quand l'utiliser :** tu fais tes sous-titres à la main (plan B) ou tu veux vérifier ceux de CapCut.
```
Voici le texte exact de ma vidéo : [COLLER]
Découpe-le en lignes de sous-titres de 3 à 6 mots maximum,
en coupant aux endroits naturels (respiration, virgule, fin d'idée).
Ne change aucun mot. Une ligne par sous-titre, numérotées.
```

### 52. Corriger les sous-titres automatiques
**Quand l'utiliser :** CapCut a fait les sous-titres, mais il y a des fautes (noms, prix, mots locaux).
```
Voici les sous-titres générés automatiquement : [COLLER]
Et voici ce que j'ai vraiment dit : [COLLER LE SCRIPT]
Compare les deux et donne-moi la liste des erreurs, sous la forme :
Ligne | Ce qui est écrit | Ce qu'il faut écrire
Fais très attention aux prix ([PRIX]), au nom de ma marque ([MARQUE]), aux noms de quartiers et aux mots en langue locale ([EXEMPLES]).
Ne corrige pas mon style oral : corrige seulement les fautes de transcription.
```
Conseil : dans CapCut, corrige directement dans la liste des sous-titres, ligne par ligne.

### 53. Choisir les mots-clés à mettre en couleur
**Quand l'utiliser :** pour que les sous-titres retiennent l'attention.
```
Voici mes sous-titres ligne par ligne : [COLLER]
Choisis les 5 à 7 mots les plus importants à mettre en couleur (un seul mot par ligne maximum).
Priorité : le prix, le bénéfice principal, le nom du produit, l'action finale.
Couleur de ma marque : [EXEMPLE : orange #FF7A1A]. Le reste en blanc avec contour noir.
Donne-moi la liste : numéro de ligne, mot à colorer, pourquoi en 5 mots.
```

### 54. Le style de sous-titres de ma marque
**Quand l'utiliser :** tu veux toujours le même style, reconnaissable.
```
Je vends [PRODUIT] à [PUBLIC]. Ma couleur principale est [COULEUR] et mon ambiance est [EXEMPLE : chic et sobre / jeune et énergique].
Propose-moi un style de sous-titres simple à refaire dans CapCut :
- type de police (épaisse, fine, arrondie) sans citer de police que je ne trouverai peut-être pas
- couleur du texte, contour, couleur des mots-clés
- taille et position (dans la zone sûre)
- animation : aucune, ou une animation simple
Donne aussi un plan B sans aucun modèle payant, au cas où le modèle que je choisis porte la couronne.
```

### 55. Sous-titres pour une vidéo en langue locale
**Quand l'utiliser :** tu parles en wolof, bambara, éwé, fon, dioula, lingala… et tu veux des sous-titres en français.
```
Dans ma vidéo, je parle en [LANGUE]. Voici ce que je dis, écrit en [LANGUE] : [COLLER]
[OU : voici ce que je dis, traduit à peu près en français par moi : COLLER]
Écris des sous-titres en français simple, 3 à 6 mots par ligne, fidèles au sens.
Garde les mots qui n'ont pas de traduction naturelle (noms de plats, expressions) en les mettant en italique.
Signale-moi toute phrase où tu n'es pas sûr du sens : je la vérifierai.
```
Conseil : fais relire par quelqu'un qui parle bien la langue. L'IA peut se tromper sur les langues locales.

### 56. Traduire les sous-titres en anglais
**Quand l'utiliser :** tu vends aussi aux anglophones, au Nigeria, au Ghana ou à la diaspora.
```
Voici mes sous-titres en français, ligne par ligne : [COLLER]
Traduis-les en anglais simple et naturel, ligne par ligne, avec le même nombre de lignes.
Garde les prix en FCFA et ajoute l'équivalent approximatif en [EXEMPLE : nairas / cedis / dollars] entre parenthèses seulement sur la ligne du prix, en précisant que c'est approximatif.
Garde le même ton (tutoiement = ton amical en anglais).
```
Plan B : si la traduction automatique de CapCut porte la couronne, duplique ton projet et remplace les textes à la main.

### 57. Les textes à l'écran qui ne sont pas des sous-titres
**Quand l'utiliser :** tu ne parles pas dans la vidéo (musique seulement) et tu veux raconter avec du texte.
```
Ma vidéo de [DURÉE] secondes n'a pas de voix, seulement de la musique.
Sujet : [SUJET]. Plans : [LISTE AVEC DURÉES].
Écris les textes à afficher, un par plan, 6 mots maximum chacun, qui racontent une petite histoire du début à la fin.
Le premier texte est une accroche, le dernier est l'action : [ACTION].
Donne pour chaque texte combien de secondes il doit rester à l'écran pour être lu.
```

### 58. Vérifier la zone sûre
**Quand l'utiliser :** avant d'exporter, pour que tes textes ne soient pas cachés par les boutons de TikTok ou Reels.
```
Voici une capture d'écran de ma vidéo dans CapCut, avec les sous-titres et les textes.
Elle sera publiée sur [TikTok / Reels / Shorts / statut WhatsApp].
Dis-moi si un texte risque d'être caché par la description en bas ou par les boutons à droite.
Si oui, dis-moi où le déplacer (en décrivant la position), sans me donner de chiffre que tu ne peux pas vérifier.
```

### 59. L'effet karaoké (mot par mot)
**Quand l'utiliser :** tu veux que le mot prononcé change de couleur, comme dans les vidéos virales.
```
Je veux des sous-titres effet karaoké (le mot prononcé change de couleur) dans CapCut sur [ordinateur / téléphone].
Explique-moi où chercher ce style en général (le nom peut varier selon la version).
Préviens-moi que beaucoup de ces modèles portent la couronne, et dis-moi comment vérifier.
Donne-moi ensuite un plan B gratuit qui donne un effet proche : par exemple, colorer à la main un mot-clé par ligne.
```

### 60. Corriger l'orthographe des textes à l'écran
**Quand l'utiliser :** juste avant l'export, la dernière vérification.
```
Voici tous les textes affichés dans ma vidéo (accroche, sous-titres, prix, appel à l'action) : [COLLER]
Vérifie l'orthographe, les accents, la ponctuation et la façon d'écrire les prix (exemple attendu : « 12 000 FCFA », avec un espace).
Ne change pas mon style oral ni les mots en langue locale.
Donne seulement la liste des corrections : avant → après. Si tout est bon, dis « Rien à corriger ».
```

---

# Catégorie 7 : Son et musique (prompts 61 à 70)

*Les fonctions son de CapCut (réduction de bruit, voix plus claire, ducking, texte en voix) changent selon la version et peuvent porter la couronne : regarde chez toi. Pour la musique, utilise seulement ce que tu as le droit d'utiliser, surtout si tu fais de la publicité payante.*

### 61. Diagnostiquer un mauvais son
**Quand l'utiliser :** ta voix est mauvaise et tu ne sais pas pourquoi.
```
Le son de ma vidéo n'est pas bon. Voici ce que j'entends : [EXEMPLE : un souffle continu, le bruit des motos dehors, ma voix résonne comme dans une salle de bain].
J'ai filmé avec [TÉLÉPHONE] dans [LIEU].
1. Explique-moi la cause probable de chaque problème, en une ligne.
2. Dis-moi ce que je peux corriger dans CapCut (réduction de bruit, voix plus claire : préviens-moi que ça peut porter la couronne).
3. Donne-moi 5 astuces gratuites pour mieux enregistrer la prochaine fois (sans acheter de matériel, puis avec un petit micro dans mon budget : [TON BUDGET, EXEMPLE : 10 000 FCFA]).
```

### 62. Nettoyer la voix, la recette
**Quand l'utiliser :** tu veux une voix plus propre dans CapCut.
```
Donne-moi la recette dans CapCut [ordinateur / téléphone] pour améliorer le son de ma voix :
1. La réduction de bruit (où la trouver en général, le nom peut varier)
2. L'amélioration de la voix si elle existe chez moi
3. Le réglage du volume pour que la voix soit forte sans saturer
Pour chaque étape, dis-moi quoi faire si l'option porte la couronne.
Dis-moi aussi comment comparer avant / après pour vérifier que c'est vraiment mieux.
```
Plan B gratuit : réenregistre la voix off au calme (dans une voiture fermée ou sous une couverture, ça marche très bien).

### 63. Choisir le style de musique
**Quand l'utiliser :** tu ne sais pas quelle ambiance mettre.
```
Ma vidéo : [SUJET], [DURÉE] secondes, pour [PUBLIC]. L'émotion que je veux : [EXEMPLE : envie, confiance, fête].
Propose 3 styles de musique qui iraient bien (exemple : afrobeat doux, coupé-décalé instrumental, piano calme), avec pour chacun :
- pourquoi il convient
- le rythme (lent, moyen, rapide)
- les mots-clés à taper pour chercher dans une bibliothèque de musique libre
Ne me cite pas de chansons connues d'artistes : je n'ai pas les droits.
```

### 64. Trouver une musique libre de droits
**Quand l'utiliser :** avant de publier, et surtout avant de booster une vidéo.
```
Je cherche une musique pour une vidéo [commerciale / publicité payante / publication normale] sur [PLATEFORMES].
Explique-moi simplement :
1. Ce qui peut arriver si j'utilise une chanson connue sans droits (son coupé, vidéo bloquée, pub refusée)
2. Où chercher : la bibliothèque de CapCut (filtre ou mention « commercial »), la bibliothèque audio de YouTube, des sites comme Pixabay
3. Ce que je dois lire dans la licence avant de l'utiliser
Ne m'affirme pas qu'une musique précise est libre : dis-moi comment le vérifier moi-même.
```

### 65. Régler la musique sous la voix
**Quand l'utiliser :** la musique couvre ta voix, ou elle est trop faible.
```
Dans CapCut [ordinateur / téléphone], j'ai ma voix et une musique.
Explique-moi en recette numérotée :
1. Comment baisser la musique à environ 10 à 20 % pour que la voix domine
2. Comment faire baisser la musique automatiquement quand je parle (« ducking ») si l'option existe chez moi, en précisant qu'elle peut porter la couronne
3. Le plan B gratuit : faire baisser et remonter la musique à la main avec les images clés (keyframes) de volume
4. Comment faire monter la musique sur les 2 dernières secondes, puis un fondu de sortie
```

### 66. Couper les plans sur le rythme
**Quand l'utiliser :** tu veux que les changements d'image tombent pile sur la musique.
```
Explique-moi comment caler mes coupes sur le rythme de la musique dans CapCut [ordinateur / téléphone] :
- comment mettre des marqueurs sur les temps forts (automatique si disponible, sinon à la main en tapant pendant la lecture)
- comment couper chaque plan exactement sur un marqueur
- combien de temps garder chaque plan pour une musique [lente / rapide]
Précise ce qui peut porter la couronne et donne la méthode manuelle gratuite.
```

### 67. Choisir les effets sonores
**Quand l'utiliser :** tu veux souligner des moments (le prix, une révélation) sans en faire trop.
```
Voici mon plan de montage : [COLLER]
Propose 2 ou 3 effets sonores maximum pour toute la vidéo, aux moments les plus importants.
Pour chacun : à quelle seconde, quel type de son (« whoosh », « ding », clic de caisse...), et pourquoi.
Dis-moi quels mots taper dans la bibliothèque de sons de CapCut pour les trouver.
Rappelle-moi de vérifier la couronne sur chaque son.
```

### 68. Écrire le texte d'une voix off
**Quand l'utiliser :** tu ne veux pas te filmer, seulement parler par-dessus des images.
```
Écris le texte d'une voix off de [DURÉE] secondes pour une vidéo de [SUJET].
Les images seront : [LISTE DES PLANS].
Chaque phrase doit correspondre à un plan, dans l'ordre. Une phrase par ligne, avec entre parenthèses le plan qui va avec.
Écris les nombres en lettres pour faciliter la lecture (exemple : « quinze mille francs »).
Ajoute des pauses avec « ... » là où je dois respirer.
Donne le nombre de mots et la durée estimée.
```
Conseil : enregistre-toi au calme, ou utilise le « texte en voix » de CapCut (choix des voix et couronne selon ta version).

### 69. Ambiance sonore d'un lieu
**Quand l'utiliser :** pour un restaurant, un marché, un salon de coiffure : le son du lieu rend la vidéo vivante.
```
Ma vidéo montre [LIEU, EXEMPLE : mon maquis le soir, ambiance grillade].
J'ai le son réel du lieu sur mes rushes, mais il est fort et en désordre.
Explique-moi comment mélanger : un peu du son réel (grésillement, rires) + ma voix + une musique douce.
Donne des volumes approximatifs pour chaque piste et dis-moi à quels moments laisser le son réel monter seul (2 secondes maximum).
```

### 70. Vérifier le son avant l'export
**Quand l'utiliser :** dernière écoute, juste avant de publier.
```
Donne-moi une checklist de vérification du son en 8 points, à faire juste avant l'export dans CapCut.
Inclure : écouter au casque ET sur le haut-parleur du téléphone, volume de la voix, musique sous la voix, coupures brutales, son qui sature, silence au début, fin de musique propre, droits de la musique.
Pour chaque point, une ligne : ce que je dois entendre si c'est bon.
```

---

# Catégorie 8 : Le style, zooms, transitions, couleurs, charte de marque (prompts 71 à 80)

*La règle d'or : peu d'effets, bien placés. Beaucoup d'effets, de transitions et de modèles portent la couronne : regarde toujours avant de les utiliser.*

### 71. Le bon dosage des effets
**Quand l'utiliser :** tu as envie de tout mettre et tu as peur que ce soit trop chargé.
```
Voici mon plan de montage de [DURÉE] secondes : [COLLER]
Dis-moi où placer, au maximum :
- 2 zooms avant rapides (punch-in) sur les phrases les plus importantes
- 1 transition (une seule, et seulement si elle a un sens)
- 1 effet visuel court (exemple : petit flash au moment du prix)
Pour chacun : la seconde exacte et la raison.
Explique en 2 lignes pourquoi il ne faut pas en mettre plus.
```

### 72. Zoom lent sur photo avec les images clés
**Quand l'utiliser :** tes photos de produits sont figées et ennuyeuses.
```
Explique-moi, en recette numérotée pour CapCut [ordinateur / téléphone], comment faire un zoom lent sur une photo avec les images clés (keyframes) :
- première image clé au début de la photo, taille 100 %
- deuxième image clé à la fin de la photo, taille environ 110 %
Ajoute une variante : un léger glissement de gauche à droite.
Dis-moi comment copier le même mouvement sur toutes mes photos pour gagner du temps, si c'est possible dans ma version.
```
Plan B : une animation de zoom lent sans couronne dans « Animations » fait presque la même chose.

### 73. Le punch-in sur un face caméra
**Quand l'utiliser :** ton face caméra est long et statique.
```
Mon face caméra dure [DURÉE] secondes. Voici mon texte avec les minutages : [COLLER]
Choisis 3 moments pour un zoom avant rapide (punch-in) : les phrases qui doivent frapper.
Pour chacun : la seconde, le zoom (léger : environ 110 à 120 %), et s'il faut revenir à la taille normale après.
Puis donne la recette CapCut pour le faire en coupant le clip et en agrandissant le morceau, sans effet payant.
```

### 74. Ma charte de marque vidéo
**Quand l'utiliser :** tu veux que toutes tes vidéos se ressemblent et qu'on te reconnaisse.
```
Ma marque : [NOM], je vends [PRODUIT] à [PUBLIC] à [VILLE].
Mon ambiance : [EXEMPLE : naturel, africain, haut de gamme / jeune, coloré, drôle].
Mes couleurs actuelles (logo, boutique, emballage) : [COULEURS]
Crée-moi une charte vidéo simple, en 1 page :
- 2 couleurs principales + 1 couleur pour les mots-clés (avec le code couleur, ex. #FF7A1A)
- style des textes à l'écran et des sous-titres
- style de musique
- 3 règles de montage (rythme, effets autorisés, effets interdits)
- la même phrase de fin pour toutes mes vidéos
Tout doit pouvoir se faire dans CapCut sans abonnement.
```

### 75. Les couleurs de l'image (étalonnage simple)
**Quand l'utiliser :** tes vidéos sont ternes, trop sombres ou trop jaunes.
```
Mes vidéos sont [EXEMPLE : trop sombres et un peu jaunes, filmées dans ma boutique avec des néons].
Donne-moi une recette simple dans CapCut [ordinateur / téléphone] pour corriger :
1. L'ajustement automatique s'il existe chez moi (le nom peut varier, il peut porter la couronne)
2. Les réglages à la main : luminosité, contraste, saturation, température (dans quel sens et de combien, approximativement)
3. Un filtre léger sans couronne à 30 à 60 % d'intensité
Rappelle-moi de garder des couleurs de peau naturelles et les vraies couleurs de mes produits : pas de tromperie.
```

### 76. Le même style sur toute la vidéo
**Quand l'utiliser :** tes plans viennent de moments différents et ne se ressemblent pas.
```
Ma vidéo mélange des plans filmés [EXEMPLE : le matin dehors et le soir à l'intérieur]. Ça ne fait pas homogène.
Explique-moi comment donner le même look à tous les plans dans CapCut :
- appliquer un réglage de couleur à toute la vidéo (calque d'ajustement ou équivalent, le nom peut varier)
- corriger d'abord les plans les plus différents
- vérifier en passant d'un plan à l'autre
Donne la méthode gratuite si une option porte la couronne.
```

### 77. Choisir un modèle CapCut sans tomber dans les pièges
**Quand l'utiliser :** tu veux utiliser un modèle tout prêt.
```
Je veux utiliser un modèle (template) de CapCut pour une vidéo de [SUJET].
Donne-moi les 5 vérifications à faire avant de choisir un modèle :
la couronne, la musique (autorisée pour la publicité ou non), le nombre de photos ou vidéos demandées, la durée, et le risque que ma vidéo ressemble à celle de tout le monde.
Puis dis-moi comment personnaliser un modèle pour qu'il ressemble à ma marque ([COULEURS], [STYLE]).
```

### 78. La transition qui a un sens
**Quand l'utiliser :** tu veux UNE belle transition, pas dix.
```
Ma vidéo [SUJET] a un moment clé : [EXEMPLE : passage de l'« avant » à l'« après »].
Propose 3 façons de faire cette transition :
1. Avec une transition de CapCut (type à chercher, à vérifier : couronne ou pas)
2. Sans aucune transition : une coupe franche sur le rythme
3. Une transition « faite à la caméra » (exemple : main devant l'objectif, tourner sur soi)
Pour la troisième, explique comment la filmer avec mon téléphone.
```

### 79. Le logo et le filigrane
**Quand l'utiliser :** tu veux mettre ton logo sans gâcher la vidéo.
```
Je veux mettre mon logo [DESCRIPTION : rond, fond blanc] sur mes vidéos dans CapCut.
Dis-moi :
- où le placer pour qu'il ne soit pas caché par les boutons de TikTok et Reels
- quelle taille et quelle transparence approximatives
- s'il vaut mieux le mettre tout le temps ou seulement au début et à la fin
- comment enlever le fond blanc si mon logo n'est pas transparent (préciser que le détourage peut porter la couronne, et le plan B)
```

### 80. Appliquer le style d'une vidéo réussie à la suivante
**Quand l'utiliser :** une vidéo t'a plu, tu veux refaire le même style très vite.
```
Voici les réglages de style de ma meilleure vidéo : [EXEMPLE : sous-titres blancs contour noir, mots-clés orange, zoom lent sur photos, musique afrobeat douce à 15 %, 1 punch-in sur le prix].
Transforme ça en un paragraphe « STYLE DE MA MARQUE » que je pourrai coller à la fin de tous mes prompts de montage (chemin A, B ou C).
Écris-le comme des consignes claires, numérotées, à l'impératif.
```

---

# Catégorie 9 : Corrections après le premier montage (prompts 81 à 90)

*Rappels : sois précis (où, quoi, comment), termine par « Garde tout le reste identique », et une version = un nouveau nom. Sur le chemin B, chaque version est un nouveau brouillon, enregistré avec `save_draft` et `auto_deploy: false`, puis déposé avec le script d'adaptation (CapCut fermé).*

### 81. La version 2 avec des corrections précises
**Quand l'utiliser :** tu as regardé la v1 avec un papier et tu as noté ce qui ne va pas.
```
Merci. Fais une version 2 avec ces corrections précises :
1. À [SECONDES], la coupe tombe au milieu du mot « [MOT] » : recule-la d'une demi-seconde.
2. Le plan [FICHIER] est trop long : garde seulement de [X] à [Y] secondes.
3. Le texte du prix doit être « [PRIX EXACT] », plus gros.
4. Baisse la musique à 10 %.
Garde tout le reste identique. Nomme le projet « [NOM]-v2 ».
[Chemin B : crée un nouveau brouillon, enregistre avec save_draft et auto_deploy: false, ne touche pas à « [NOM]-v1 ».]
[Chemin C : donne-moi seulement les étapes à refaire, pas toute la recette.]
À la fin, liste les 4 corrections et dis pour chacune si elle est faite.
```

### 82. Raccourcir toute la vidéo
**Quand l'utiliser :** ta vidéo est trop longue (les gens décrochent).
```
Ma vidéo fait [DURÉE ACTUELLE] secondes, je veux [DURÉE VOULUE] secondes maximum.
Voici le plan de montage actuel : [COLLER]
Propose ce qu'il faut enlever ou raccourcir, dans l'ordre du moins important au plus important.
Ne touche pas : à l'accroche, au prix, à l'appel à l'action.
Donne le nouveau plan avec les secondes et vérifie le nouveau total.
Garde tout le reste identique (textes, musique, style).
```

### 83. Rendre le rythme plus rapide
**Quand l'utiliser :** la vidéo est molle, on s'ennuie.
```
Ma vidéo est trop lente. Voici le plan actuel : [COLLER]
Rends-la plus dynamique sans changer le message :
- aucun plan de plus de 3 secondes
- coupe les respirations entre les phrases
- ajoute 1 ou 2 plans d'illustration parmi mes rushes non utilisés : [LISTE]
Donne le nouveau plan avec les secondes. Garde les textes et la musique identiques.
```

### 84. Rendre le rythme plus calme
**Quand l'utiliser :** pour une vidéo d'église, de bien-être, de produit haut de gamme : c'est trop agité.
```
Ma vidéo est trop agitée pour mon public ([PUBLIC]). Voici le plan : [COLLER]
Rends-la plus posée :
- plans de 3 à 5 secondes
- enlève les punch-in et les effets sonores, sauf [CELUI À GARDER]
- remplace les coupes brutales par des fondus courts seulement là où c'est utile (2 maximum)
Garde le texte, la durée totale (environ [DURÉE]) et l'appel à l'action identiques.
```

### 85. Changer l'ordre des plans
**Quand l'utiliser :** l'histoire ne coule pas, ou l'accroche n'est pas assez forte.
```
Dans la v[NUMÉRO], je veux changer l'ordre :
- mets le plan [FICHIER OU DESCRIPTION] tout au début, comme accroche (2 secondes)
- déplace [PLAN] juste après [PLAN]
Tout le reste reste dans le même ordre et avec les mêmes durées.
Montre-moi le nouvel ordre en liste avant de faire la nouvelle version « [NOM]-v[NUMÉRO+1] ».
```

### 86. Corriger un texte faux
**Quand l'utiliser :** un prix, un numéro, une date ou un nom est faux à l'écran. C'est grave : corrige toujours avant de publier.
```
Il y a une erreur à l'écran à [SECONDES] : c'est écrit « [CE QUI EST ÉCRIT] », il faut « [CE QU'IL FAUT] ».
Corrige seulement ce texte dans une nouvelle version « [NOM]-v[NUMÉRO] ».
Puis relis tous les autres textes de la vidéo et vérifie qu'aucun autre prix, numéro ou nom n'est faux.
Garde tout le reste identique.
```
Conseil : pour une seule faute, c'est souvent plus rapide de corriger directement dans CapCut.

### 87. Je n'aime pas, mais je ne sais pas pourquoi
**Quand l'utiliser :** quelque chose cloche et tu n'arrives pas à le dire.
```
J'ai regardé la v[NUMÉRO] de ma vidéo et quelque chose ne me plaît pas, mais je ne sais pas quoi.
Voici le plan de montage : [COLLER]
[ET : quelques captures d'écran ou une description de ce que je ressens : EXEMPLE « ça fait amateur », « on ne comprend pas le produit »]
Pose-moi 5 questions simples, une par une, pour trouver ce qui ne va pas (rythme, son, image, texte, histoire).
Ensuite, propose 3 corrections précises, de la plus importante à la moins importante.
```

### 88. Préparer la liste des corrections à partir de mes notes
**Quand l'utiliser :** tu as noté tes remarques en vrac et tu veux une demande claire.
```
Voici mes notes en vrac après avoir regardé ma vidéo : [EXEMPLE : « musique trop forte au début, le moment où je montre le pot est trop court, pas compris le prix, fin trop rapide »]
Transforme-les en liste de corrections précises et numérotées, avec pour chacune : le moment (en secondes si je l'ai dit, sinon « à préciser »), ce qui ne va pas, ce qu'il faut faire.
Termine par « Garde tout le reste identique » et dis-moi quelles corrections je ferais plus vite moi-même dans CapCut.
```

### 89. Faire une variante pour un autre public
**Quand l'utiliser :** la vidéo marche, tu veux la même pour un autre produit ou un autre public sans tout refaire.
```
Ma vidéo « [NOM]-v[NUMÉRO] » est validée. Je veux une variante « [NOM]-[VARIANTE]-v1 ».
Changements seulement :
- accroche : « [NOUVELLE ACCROCHE] »
- prix : « [NOUVEAU PRIX] »
- remplacer le plan [ANCIEN FICHIER] par [NOUVEAU FICHIER]
Tout le reste identique : ordre, durées, musique, style.
[Chemin B : nouveau brouillon, save_draft avec auto_deploy: false, ne touche pas à la vidéo validée.]
```

### 90. Le contrôle final avant de dire « c'est fini »
**Quand l'utiliser :** dernière version, avant l'export.
```
Voici le plan final de ma vidéo : [COLLER]
Fais un contrôle qualité comme un client exigeant qui découvre la vidéo :
1. Est-ce que je comprends ce qui est vendu en 3 secondes ?
2. Est-ce que je sais combien ça coûte ?
3. Est-ce que je sais exactement quoi faire à la fin ?
4. Y a-t-il un moment où je décroche ?
Réponds oui ou non à chaque question, avec une ligne d'explication.
Puis rappelle-moi de vérifier moi-même dans CapCut : couronnes Pro, fautes, son, durée.
```

---

# Catégorie 10 : Publication et vente (prompts 91 à 100)

### 91. Le texte de publication complet
**Quand l'utiliser :** ta vidéo est exportée, il faut écrire la description.
```
Ma vidéo présente [PRODUIT] à [PRIX], pour [PUBLIC] à [VILLE / PAYS].
Action voulue : [EXEMPLE : écrire « BAZIN » sur WhatsApp / cliquer sur le lien de ma boutique].
Écris-moi :
1. Une première ligne qui donne envie de lire la suite (c'est la seule visible avant « plus »)
2. 3 lignes courtes sur le bénéfice, avec 2 emojis maximum
3. Le prix et l'action, clairement
4. 8 hashtags : 3 larges, 3 de niche, 2 locaux
Tutoiement, français simple, pas de promesse exagérée.
```

### 92. Trois titres pour la même vidéo
**Quand l'utiliser :** pour YouTube Shorts, Facebook ou la couverture de la vidéo.
```
Ma vidéo : [DESCRIPTION EN 2 LIGNES]
Propose 10 titres de 60 caractères maximum :
3 avec une question, 3 avec un chiffre ou un prix, 2 avec un « avant / après », 2 avec une erreur à éviter.
Pas de majuscules partout, pas de faux suspense (« vous ne croirez jamais »).
Indique le nombre de caractères de chaque titre.
Choisis les 3 meilleurs pour un public de [PUBLIC] et dis pourquoi.
```

### 93. Adapter le texte pour chaque plateforme
**Quand l'utiliser :** tu publies la même vidéo partout.
```
Voici mon texte de publication : [COLLER]
Adapte-le pour chaque plateforme :
- TikTok : très court, 3 à 5 hashtags
- Instagram Reels : un peu plus long, hashtags à la fin
- Facebook : plus explicatif, comme si je parlais à mes voisins, pas ou peu de hashtags
- Statut WhatsApp : une seule phrase + l'action
- YouTube Shorts : un titre + 2 lignes de description
Garde le même prix [PRIX] et la même action partout.
```

### 94. Les hashtags qui ont du sens
**Quand l'utiliser :** tu ne sais pas quels hashtags mettre.
```
Mon activité : [ACTIVITÉ], ma ville : [VILLE], mon pays : [PAYS], ma vidéo : [SUJET].
Propose 15 hashtags classés en 3 groupes : larges, de niche, locaux (ville, pays, quartier).
Ne m'invente pas de chiffres de popularité : tu ne peux pas les vérifier.
Dis-moi plutôt comment vérifier moi-même, dans la barre de recherche de TikTok ou Instagram, si un hashtag est utilisé.
```

### 95. Découper une longue vidéo en shorts
**Quand l'utiliser :** tu as un live, une formation, un culte ou une conférence et tu veux plusieurs vidéos courtes.
```
Voici la transcription de ma vidéo longue de [DURÉE] : [COLLER, AVEC LES MINUTAGES SI POSSIBLE]
[OU, chemin B / Claude Code : le fichier est ici : CHEMIN]
Trouve 5 extraits de 20 à 45 secondes qui peuvent vivre seuls, sans le reste de la vidéo.
Pour chaque extrait :
- début et fin (minutage)
- pourquoi il marche seul (une ligne)
- une accroche à mettre en texte à l'écran sur les 3 premières secondes
- un titre court
Classe-les du plus fort au moins fort. Ne coupe jamais au milieu d'une phrase.
```
Conseil : c'est toi qui choisis les extraits à la fin, l'IA ne connaît pas ton business. La fonction « vidéo longue en shorts » de CapCut existe selon ta version et peut porter la couronne : regarde chez toi.

### 96. Un calendrier de publication sur 2 semaines
**Quand l'utiliser :** tu veux publier régulièrement sans te demander chaque jour quoi poster.
```
J'ai [NOMBRE] vidéos prêtes : [LISTE AVEC SUJET DE CHAQUE VIDÉO].
Je publie sur [PLATEFORMES]. Mes clients sont surtout en ligne [EXEMPLE : le soir après 19 h et le dimanche] : [À VÉRIFIER DANS MES STATISTIQUES].
Fais-moi un calendrier sur 14 jours : jour, heure, plateforme, quelle vidéo, quel texte court.
Varie : vente, conseil, coulisses, témoignage. Pas plus d'une vidéo de vente directe sur deux.
```

### 97. Répondre aux commentaires et aux messages
**Quand l'utiliser :** ta vidéo fait réagir et tu veux répondre vite, bien et poliment.
```
Voici des commentaires et messages reçus sous ma vidéo : [COLLER]
Mon produit : [PRODUIT], prix : [PRIX], livraison : [CONDITIONS], contact : [ACTION].
Propose une réponse courte et chaleureuse pour chacun, 2 phrases maximum, avec tutoiement si la personne tutoie.
Pour les questions sur le prix : donne le prix clairement (ne réponds jamais « en privé » seulement).
Pour les critiques : reste calme, remercie, propose une solution.
Ne promets rien que je n'ai pas écrit dans les infos ci-dessus.
```

### 98. Le texte pour booster la vidéo (publicité)
**Quand l'utiliser :** tu veux mettre un petit budget pour faire voir la vidéo à plus de monde.
```
Je veux booster cette vidéo sur [Facebook / Instagram / TikTok] avec un petit budget de [EXEMPLE : 3 000 FCFA par jour pendant 5 jours].
Produit : [PRODUIT], prix : [PRIX], public : [ÂGE, VILLE, CENTRES D'INTÉRÊT].
Écris :
1. Le texte principal de la pub (125 caractères maximum pour la partie visible)
2. Un titre court
3. Le bouton le plus adapté parmi ceux que la plateforme propose en général (« En savoir plus », « Envoyer un message »...)
4. 3 réglages de ciblage simples à essayer
Rappelle-moi de vérifier que la musique est autorisée pour la publicité, et que je ne promets rien de faux.
```

### 99. Le message de statut WhatsApp qui accompagne la vidéo
**Quand l'utiliser :** tu partages ta vidéo dans tes statuts et tes groupes.
```
Je vais partager ma vidéo [SUJET] en statut WhatsApp et dans [NOMBRE] groupes.
Écris-moi :
1. Une légende de statut (1 phrase + l'action)
2. Un message pour les groupes, poli et pas envahissant (3 lignes maximum), qui ne ressemble pas à du spam
3. Un message de relance 2 jours plus tard pour les personnes qui ont vu sans répondre
Prix : [PRIX]. Action : [ACTION]. Tutoiement, ton d'ami, pas de pression.
```

### 100. Le bilan après publication
**Quand l'utiliser :** une semaine après, pour faire mieux la prochaine fois.
```
Voici les résultats de mes [NOMBRE] dernières vidéos : [EXEMPLE : vidéo 1 « savon noir » : 3 200 vues, 12 messages, 2 ventes ; vidéo 2 « coffret » : 800 vues, 1 message, 0 vente]
Pour chaque vidéo, voici l'accroche, la durée et le jour de publication : [COLLER]
Analyse ces chiffres simplement :
1. Ce qui semble marcher, et ce qui semble ne pas marcher
2. 3 hypothèses prudentes (pas de certitudes : il y a peu de vidéos)
3. Une seule chose à changer dans ma prochaine vidéo pour tester
4. Le prompt de script (catégorie 1) que je devrais réutiliser, avec ce que je dois modifier dedans
```

---

## Pour finir

Ces 100 prompts sont des points de départ, pas des formules magiques. Le secret, c'est :
1. **Des détails vrais** (ton produit, ton prix, ta ville, tes clients).
2. **Une seule action** à la fin de chaque vidéo.
3. **Toujours vérifier dans CapCut** : la durée, les textes, les prix, le son, et les couronnes.
4. **Une version = un nom**, et deux allers-retours maximum avec l'IA.

Garde tes meilleurs prompts remplis dans un document : ce sont tes modèles. La dixième vidéo ira beaucoup plus vite que la première.

*CapCut est une marque de son propriétaire. Cette formation est indépendante et non affiliée à CapCut, OpenAI ou Anthropic. VectCutAPI est un projet communautaire non officiel. Les noms de menus, les fonctions Pro (couronne) et la disponibilité des outils changent : vérifie toujours dans ton application.*
