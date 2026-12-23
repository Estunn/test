# Guide des connecteurs : relier l'IA à CapCut
*Ressource de la formation « Monte tes vidéos avec l'IA dans CapCut » · mise à jour : 20/12/2026*

Ce guide accompagne les leçons 2.1 à 2.4. Garde-le ouvert à côté de toi pendant l'installation.

Une chose avant de commencer : **tu n'as besoin que d'un seul chemin qui marche.** Si un chemin bloque chez toi, ce n'est pas ta faute. Tu passes au suivant, et le chemin C marche toujours.

---

## 1. Les 3 chemins en un coup d'œil

| | Chemin A : officiel | Chemin B : communautaire | Chemin C : universel |
|---|---|---|---|
| **Outils** | L'app CapCut dans ChatGPT | Claude (app ordinateur) ou Claude Code + le connecteur VectCutAPI | N'importe quelle IA (Claude, ChatGPT, Gemini) + CapCut |
| **Qui monte ?** | CapCut, piloté depuis ChatGPT | Le connecteur fabrique un brouillon CapCut sur ton ordinateur | Toi, en suivant la recette de l'IA |
| **Où ça marche ?** | Aux **États-Unis seulement** au lancement (fin novembre 2026). Chez toi, ça dépend de ton pays et de ton compte | Sur ordinateur. **Testé sur Windows avec CapCut 10.0.0.4298.** Mac pas testé | Partout, même sur téléphone |
| **Officiel ?** | Oui | **Non** (créé par la communauté) | Rien à installer |
| **Ce que ça coûte** | Selon ton compte ChatGPT et ton compte CapCut : regarde dans tes comptes | Le connecteur est gratuit. Claude : selon ton abonnement | Gratuit avec la version gratuite de ton IA, dans ses limites |
| **Difficulté** | Facile | Moyenne (installation une fois, puis une étape de dépôt à chaque projet) | Facile |

**Ma règle :** commence par le chemin qui marche chez toi. Garde toujours le chemin C en secours.

**Rappel honnête :** ici, on ne génère pas de vidéo (Sora, l'outil vidéo d'OpenAI, est d'ailleurs fermé). Dans les trois chemins, l'IA monte **tes** fichiers : tes vidéos, tes photos, ta voix.

---

## 2. Chemin A : l'app CapCut dans ChatGPT

**Pour qui :** tu as l'application ChatGPT sur ton ordinateur, et tu trouves CapCut dans ses applications.

**Disponibilité (vérifiée le 20/12/2026) :** l'app CapCut a été lancée dans ChatGPT fin novembre 2026, **pour les États-Unis seulement**. Aucune liste officielle d'autres pays n'a été publiée. Ce qui est disponible (fonctions, durée, nombre de fichiers, essai) dépend de ton pays, de ton compte ChatGPT et de ton compte CapCut. Certaines fonctions peuvent demander un abonnement ou des crédits.

### Les étapes
1. Télécharge l'application ChatGPT pour ordinateur depuis le site officiel d'OpenAI. Connecte-toi.
2. Cherche la partie des applications. Le nom peut changer : « Apps », « Applications », « Plugins », ou un bouton d'outils dans la zone de message.
3. Cherche « CapCut ».
4. **Si CapCut apparaît :** clique, connecte ton compte CapCut, lis ce que tu autorises, puis valide seulement si tu es d'accord.
5. **Si CapCut n'apparaît pas :** l'app n'est sans doute pas encore disponible dans ton pays ou sur ton compte. Passe au chemin B ou C. N'installe jamais une « app CapCut » trouvée ailleurs, par exemple un fichier reçu par message.

### Le test (10 secondes)
```
Utilise CapCut pour monter une vidéo test verticale 9:16 de 10 secondes
avec ces 3 fichiers, dans cet ordre : [fichier 1, fichier 2, fichier 3].
Ajoute un texte au début : « Test réussi ».
Donne-moi ensuite le lien ou le moyen d'ouvrir le projet dans CapCut.
```

### À savoir
- Tes fichiers sont envoyés en ligne. Utilise une bonne connexion, en wifi si possible, et n'envoie rien de privé.
- Où apparaît le projet (CapCut en ligne ou CapCut ordinateur) : ça dépend de ton compte. **[À CONFIRMER SUR LE PC : impossible à tester depuis un compte hors États-Unis.]**

---

## 3. Chemin B : Claude + le connecteur VectCutAPI

**Pour qui :** tu as un ordinateur Windows, tu es prêt à faire une installation une seule fois, et tu acceptes de suivre des règles de sécurité à la lettre.

### 3.1 Ce qu'il faut savoir avant
- **Nom du connecteur :** VectCutAPI. **Sa vraie page :** `github.com/sun-guannan/VectCutAPI`.
- **Non officiel :** il a été créé par un développeur de la communauté, pas par CapCut.
- **Gratuit et public :** sous licence Apache-2.0. Il ne demande ni compte, ni clé, ni carte bancaire.
- **Version testée :** `e19f9824d1`. Prends celle-là, pas une autre.
- **Testé chez moi le 19/12/2026 :** Windows, CapCut **10.0.0.4298**. Mac : **pas testé.**
- **Attention aux copies :** sur internet, il existe des copies avec des noms qui se ressemblent. Vérifie l'adresse, et n'installe jamais un fichier reçu par message.

### 3.2 Comment ça marche (en clair)
1. Tu parles à Claude.
2. Claude utilise le connecteur pour fabriquer un **brouillon** de projet CapCut dans le dossier du connecteur.
3. Ce brouillon est dans l'**ancien** format de CapCut. CapCut 10 utilise un format plus récent. Sans adaptation, le projet apparaît dans CapCut avec une durée de **0 s** et ne s'ouvre pas.
4. Le **script d'adaptation** (fourni dans les ressources de la formation) met le brouillon au format de CapCut 10 et le dépose dans ton dossier de brouillons CapCut. Il **refuse d'écraser** un projet qui existe déjà.
5. Tu ouvres CapCut : le projet est là, avec ses plans, ses textes et sa durée.

```
Claude + connecteur  →  brouillon (ancien format)  →  script d'adaptation  →  CapCut 10 ✅
```

### 3.3 Prérequis
| Il te faut | Détail |
|---|---|
| Un ordinateur Windows | C'est le seul système testé. |
| CapCut pour ordinateur | La version testée est la 10.0.0.4298. Pour voir ta version, regarde dans les réglages ou le menu « À propos » de CapCut. |
| Claude pour ordinateur, ou Claude Code | Selon ton abonnement, certaines fonctions de connecteurs peuvent être limitées : regarde dans ton compte. |
| Python **3.10 ou plus récent** | À télécharger sur le site officiel `python.org`. |
| FFmpeg (conseillé) | Pendant le test, FFmpeg a servi à fabriquer les clips d'essai. **[À CONFIRMER SUR LE PC : FFmpeg est-il obligatoire pour le connecteur, ou seulement conseillé ?]** |
| Le script d'adaptation | Fourni dans les ressources de la formation (dossier `outils`). **[À FINALISER : le script `deposer_test.py` doit être copié depuis le PC de test, relu, et ajouté aux ressources.]** |
| Ton dossier de brouillons CapCut | Sur Windows, en général : `C:\Users\<ton nom>\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\` (voir leçon 1.1). Ce chemin peut être changé dans les réglages de CapCut. |
| 30 minutes au calme | Et une copie de sauvegarde de tes rushes. |

### 3.4 Installation, dans un dossier à part
**Idée clé : une boîte fermée.** Le connecteur vit dans son propre dossier, avec son propre Python isolé (on dit un « venv »). Rien ne touche au reste de ton ordinateur. Pour tout enlever un jour, tu supprimes ce dossier.

1. Crée un dossier rien que pour le connecteur, par exemple dans tes Documents : `connecteur-capcut`.
   - Pas dans le dossier de CapCut.
   - Pas dans le dossier de tes vidéos.
2. Télécharge le connecteur, version `e19f9824d1`, dans ce dossier.
   **[À FINALISER : commande exacte de téléchargement de la version testée.]**
3. Dans ce dossier, crée le Python isolé (venv).
   **[À FINALISER : commande exacte de création du venv.]**
4. Installe ce dont le connecteur a besoin, dans ce venv.
   **[À FINALISER : commande exacte d'installation.]**
5. Ne change pas les réglages d'envoi vers internet. Par défaut, ils sont désactivés : tout reste sur ton ordinateur.
6. Copie le script d'adaptation dans un sous-dossier `outils` du dossier du connecteur.
   **[À FINALISER : emplacement exact et mode d'emploi du script.]**

**Astuce :** si tu as Claude Code, tu peux lui demander de faire l'installation en lui donnant ce guide. **Lis chaque commande avant de l'accepter.**

### 3.5 Déclarer le connecteur dans Claude
**Application Claude pour ordinateur :**
1. Ouvre les paramètres. Cherche la partie « Développeur » ou « Extensions » (le nom peut changer).
2. Choisis l'option pour modifier la configuration, ou pour ajouter un connecteur.
3. Colle le bloc de configuration ci-dessous. Il dit à Claude où se trouvent le Python isolé et le programme du connecteur.
   **[À FINALISER : bloc de configuration exact pour l'application Claude.]**
4. Enregistre. **Ferme complètement Claude, puis rouvre-le.**
5. Dans une nouvelle conversation, ouvre la liste des outils. Tu dois voir les 11 outils du connecteur.

**Claude Code :**
- Ouvre Claude Code dans le dossier de ta vidéo, puis ajoute le connecteur.
  **[À FINALISER : commande exacte d'ajout du connecteur dans Claude Code.]**

**[À CONFIRMER SUR LE PC :** pendant le test du 19/12, le connecteur a été lancé à part. La déclaration permanente dans l'application Claude et dans Claude Code n'a pas encore été testée.**]**

**Les 11 outils :** `create_draft` · `add_video` · `add_audio` · `add_image` · `add_text` · `add_subtitle` · `add_effect` · `add_sticker` · `add_video_keyframe` · `get_video_duration` · `save_draft`

Les 4 que tu utiliseras le plus : `create_draft` (créer le projet), `add_video` (poser un plan), `add_text` (texte à l'écran), `save_draft` (enregistrer).

### 3.6 Les règles de sécurité (à suivre à chaque fois)

| Règle | Pourquoi |
|---|---|
| **1. CapCut fermé pendant le dépôt.** | CapCut pourrait réécrire ses fichiers pendant que le script dépose le brouillon. |
| **2. Toujours `save_draft` avec `auto_deploy: false`.** | Par défaut, `save_draft` copie lui-même le brouillon dans CapCut. Et s'il reçoit le nom d'un projet qui existe déjà, **il supprime ce projet** avant de copier. Avec `auto_deploy: false`, il enregistre de son côté, sans rien déposer. |
| **3. Dépôt uniquement avec le script d'adaptation.** | Il met le brouillon au format de CapCut 10, et il **refuse d'écraser** un projet existant. |
| **4. Un nouveau nom à chaque fois.** | Exemple : `PUB-pagnes-v1`, puis `PUB-pagnes-v2`. Jamais le nom d'un projet qui existe. |
| **5. Garde le dossier des médias du brouillon.** | Le projet CapCut va chercher tes vidéos dans le dossier du connecteur (sous-dossier `assets` du brouillon). Si tu le supprimes ou le déplaces, il y aura des médias manquants. |
| **6. Ignore les liens « draft_url ».** | Le connecteur peut renvoyer un lien vers un site extérieur. En local, il ne sert à rien. **Ne l'ouvre pas.** |
| **7. Ne touche pas à tes anciens projets.** | Certains projets CapCut sont enregistrés dans un format chiffré, illisible. Le chemin B sert seulement à créer des projets **nouveaux**. |
| **8. Après chaque mise à jour de CapCut : refais le test.** | Tout dépend de la version de CapCut. Une mise à jour peut casser l'étape d'adaptation. |

À coller au début de chaque demande à Claude :
```
Règles : utilise save_draft avec auto_deploy: false. Ne dépose rien dans CapCut,
je le ferai avec le script d'adaptation. N'utilise jamais le nom d'un projet
CapCut qui existe déjà. Ne m'envoie pas de lien vers un site extérieur.
Avant de lancer, explique-moi en 3 lignes ce que tu vas faire.
```

### 3.7 Le test « TEST-connexion »
1. Ferme CapCut complètement.
2. Envoie ce prompt à Claude :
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
3. Lis ce que Claude va faire avant d'accepter. Vérifie que `save_draft` est bien utilisé avec `auto_deploy: false`.
4. Lance le script d'adaptation pour déposer « TEST-connexion » dans ton dossier de brouillons.
   **[À FINALISER : commande exacte pour lancer le script d'adaptation.]**
5. Ouvre CapCut. « TEST-connexion » doit apparaître, avec une durée **différente de 0 s**.
6. Ouvre-le. Vérifie les plans, le texte, la durée (environ 9 s) et la lecture.

### 3.8 Dépannage

| Ce que tu vois | La cause probable | Ce que tu fais |
|---|---|---|
| Le projet apparaît avec **0 s** et ne s'ouvre pas | **L'adaptation a été oubliée** : c'est la sortie brute du connecteur | Ferme CapCut. Dépose le brouillon avec le script d'adaptation, **sous un nouveau nom**. |
| 0 s alors que tu as bien utilisé le script, juste après une mise à jour de CapCut | Le nouveau CapCut a peut-être changé de format | Ne fais pas de vrai projet. Regarde si ce guide a été mis à jour, et signale-le par l'e-mail de service client de la boutique. Utilise le chemin C en attendant. |
| Le projet n'apparaît pas du tout | Mauvais dossier de brouillons, ou CapCut était ouvert pendant le dépôt | Vérifie le chemin des brouillons (leçon 1.1 et réglages de CapCut). Ferme CapCut, redépose, puis rouvre CapCut. |
| Le script refuse de déposer | Un projet porte déjà ce nom : le script te protège | Choisis un nouveau nom (`-v2`, `-v3`…). |
| Le projet s'ouvre mais des médias manquent | Le dossier des médias du brouillon a été déplacé ou supprimé, ou les noms de fichiers ont des accents ou des espaces | Remets le dossier à sa place, ou renomme tes fichiers (tirets, sans accents) et refais le brouillon. |
| Claude ne voit pas les 11 outils | Claude n'a pas été redémarré, ou le bloc de configuration est faux | Ferme complètement Claude et rouvre-le. Vérifie le bloc de configuration. |
| Claude te donne un lien « draft_url » | Comportement normal du connecteur | Ne l'ouvre pas. Le brouillon est sur ton ordinateur. |
| Ton ancien projet a disparu | `save_draft` a été lancé sans `auto_deploy: false`, avec le nom d'un projet existant | C'est pour ça que la règle 2 existe. Regarde ta sauvegarde. À partir de maintenant, `auto_deploy: false` à chaque fois. |
| Rien ne marche après tout ça | Version de CapCut, système ou installation différente | Pas grave du tout : passe au chemin C. Envoie ton message d'erreur par l'e-mail de service client de la boutique ou en message privé Facebook / Instagram. |

### 3.9 Ce qui a été testé, et ce qui ne l'a pas été

| Élément | Statut | Détail |
|---|---|---|
| Windows + CapCut 10.0.0.4298 | ✅ Testé le 19/12/2026 | |
| Le serveur du connecteur démarre et propose les 11 outils | ✅ Testé | Lancé à part, en dehors de la configuration de Claude |
| Brouillon 9:16, 1080×1920, 30 i/s, 12 s, 3 clips + 1 titre | ✅ Testé | Avec 3 clips d'essai (pas de vraie vidéo) |
| Sortie brute du connecteur dans CapCut 10 | ❌ Ne s'ouvre pas | Visible dans la liste, mais 0 s |
| Brouillon passé par le script d'adaptation | ✅ S'ouvre | CapCut l'a réenregistré avec tout son contenu |
| `add_image`, `add_audio`, `add_video_keyframe` (images, son, zooms) | ⚠️ Pas testé | À valider avec la pub du module 8 |
| `add_subtitle`, `add_effect`, `add_sticker`, `get_video_duration` | ⚠️ Pas testé séparément | |
| Déclaration permanente dans l'application Claude | ⚠️ Pas testé | |
| Déclaration dans Claude Code | ⚠️ Pas testé | |
| FFmpeg obligatoire ou non | ⚠️ À confirmer | |
| Mac | ⚠️ Pas testé | Ni le chemin des brouillons, ni le script d'adaptation |
| Autres versions de CapCut (8.x, 9.x, autres 10.x) | ⚠️ Pas testé | |
| CapCut sur téléphone | ❌ Non concerné | Le chemin B marche seulement sur ordinateur |

---

## 4. Chemin C : la recette de montage (marche partout)

**Pour qui :** tout le monde. Sur ordinateur ou sur téléphone, avec n'importe quelle IA, même en version gratuite.

**Le principe :** l'IA réfléchit, tes mains exécutent. Tu donnes ton script et la liste de tes fichiers. L'IA te rend une recette numérotée, et tu la suis dans CapCut. Ça te demande un peu plus de clics, mais aucune installation.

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

**Deux astuces :**
- Tu bloques ? Envoie à ton IA une capture d'écran de ta timeline CapCut, si elle peut lire les images. Elle te dira où cliquer.
- Pour aller encore plus vite : remplis d'abord le **modèle de plan de montage** (voir `MODELE_PLAN_DE_MONTAGE.md`) et colle-le dans le prompt.

---

## 5. Ta checklist de fin de module 2
- ☐ Chemin A : CapCut trouvé dans ChatGPT + vidéo test ouverte
- ☐ Chemin B : 11 outils visibles dans Claude + « TEST-connexion » déposé avec le script d'adaptation et ouvert dans CapCut (durée différente de 0 s)
- ☐ Chemin C : recette de montage obtenue et exécutée

**Une seule case cochée suffit pour continuer.**

---
*Ce guide sera mis à jour à chaque changement important (nouvelle version de CapCut, disponibilité du chemin A dans d'autres pays, nouvelle version du connecteur). Regarde toujours la date en haut de la page.*
