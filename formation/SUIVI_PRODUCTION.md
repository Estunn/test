# Suivi de production : qui a fait quoi, qui reçoit

Chaque agent ajoute sa fiche en bas quand il a fini. Le destinataire relit, renvoie si besoin, puis continue.

**Circuit :** Rédacteur → Créateur de visuels → Monteur → Directeur général · Communication → Marketing → (script pub au Monteur) → Directeur général.

## Modèle de fiche
```
### [date] Agent : …
- Livré : fichiers…
- Points à vérifier : …
- Destinataire : …
```

---

### [19/12/2026] Installation sur le PC de Fabrice et test du connecteur MCP CapCut (Claude Code)
- **Équipe installée pour tous les projets :** les 6 agents dans `C:\Users\DELL\.claude\agents\`, la skill dans `C:\Users\DELL\.claude\skills\equipe-production-video\`. Vérifié avec une nouvelle session Claude Code : directeur, redacteur-formation, createur-visuels, monteur-video, communication, marketing sont reconnus.
- **Correction :** l'agent `communication` n'était pas chargé. Sa description contient « formation : script », et ces deux-points cassent l'en-tête. La description est maintenant entre guillemets dans `.claude/agents/04-communication.md` et dans `skills/agents-claude-code.zip`.
- **CapCut (rien modifié dans les projets existants) :**
  - version **10.0.0.4298** (CapCut, Bytedance) ;
  - programme : `C:\Users\DELL\AppData\Local\CapCut\Apps\10.0.0.4298\CapCut.exe` (anciennes versions encore présentes : 8.9.1, 9.2.8, 9.8.0, 10.0.0.4287) ;
  - brouillons : `C:\Users\DELL\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\` (réglage CapCut `currentCustomDraftPath`). Il y avait 20 projets ; ceux de CapCut 10 sont au format `draft_content.json` (JSON lisible pour les récents, chiffré pour 1120).
- **Vidéos de référence :** aucune pour l'instant (Fabrice n'en a pas encore). À lister dès qu'il y aura un dossier.
- **Connecteur testé :** [VectCutAPI](https://github.com/sun-guannan/VectCutAPI) (communautaire, **non officiel**, gratuit, Apache-2.0, 2 435 étoiles, version figée `e19f9824d1`).
  - Installé à part dans `Desktop\CLOUDE DOCS\test-mcp-capcut\`, avec un Python isolé (`venv`). Il n'est pas ajouté à la configuration de Claude, ne demande ni clé ni compte, et l'envoi vers le nuage est désactivé (par défaut). Coût : 0 F.
  - Le serveur MCP démarre et propose 11 outils : create_draft, add_video, add_audio, add_image, add_text, add_subtitle, add_effect, add_sticker, add_video_keyframe, get_video_duration, save_draft.
  - Test réalisé : 3 clips d'essai créés avec FFmpeg (pas de vidéo de Fabrice), puis un brouillon 1080×1920, 30 i/s, 12 s (3 clips + titre « TEST MCP VectCut ») créé via MCP. Ce brouillon a été déposé dans CapCut sous deux **nouveaux** noms : « TEST MCP VectCut » (sortie brute) et « TEST MCP VectCut (CapCut 10) » (copie avec `draft_content.json` et métadonnées corrigées). CapCut était fermé pendant le dépôt.
  - **Vérifié avec Fabrice le 19/12/2026 vers 10 h, sur CapCut 10.0.0.4298**, à partir des traces que CapCut a laissées dans les fichiers :
    - « TEST MCP VectCut (CapCut 10) » : **✅ s'ouvre**. CapCut l'a ouvert à 10:06, puis réenregistré à 10:08 dans son propre format (dossier `Timelines`, couverture `draft_cover.jpg`). Tout le contenu est conservé : 9:16, 12 s, 3 clips, titre « TEST MCP VectCut ». La couverture montre « CLIP 1 » avec le titre en bas.
    - « TEST MCP VectCut » (sortie brute) : **⚠️ non confirmé**. Il apparaît dans la liste de CapCut, mais avec une durée de 0 s, et CapCut n'a rien écrit dans son dossier. Il n'a donc pas été ouvert, ou n'a pas pu l'être. Fabrice pensait que les deux s'ouvraient.
  - **Conclusion pour la formation (chemin B) :** avec CapCut 10, la sortie brute de VectCutAPI ne suffit pas. Il faut l'étape d'adaptation (`draft_content.json` + métadonnées), faite par `outils\deposer_test.py`.
- **Points à vérifier / pièges :**
  - Le connecteur écrit l'ancien format CapCut (`draft_info.json`, version d'app 6.5.0). CapCut 10 utilise `draft_content.json`, d'où la variante « CapCut 10 ».
  - La sortie brute garde les métadonnées du modèle de l'auteur (nom « 0707 », chemin macOS).
  - `save_draft` copie par défaut le brouillon dans CapCut (`auto_deploy` vaut vrai). Si on lui donne `project_name` avec le nom d'un projet existant, il **supprime ce projet** avant de copier. Règle : toujours `auto_deploy: false`, puis déposer avec `test-mcp-capcut\outils\deposer_test.py`, qui refuse d'écraser un projet.
  - Les vidéos du brouillon pointent vers `test-mcp-capcut\brouillons\…\assets\` : ne pas supprimer ce dossier tant que les projets test servent.
  - Les liens « draft_url » renvoyés pointent vers un site tiers (install-ai-guider.top) : ils sont inutiles en local, ne pas les ouvrir.
- **Destinataire :** monteur vidéo (chemin B de la formation), puis directeur général.

### [20/12/2026] Agent : rédacteur pédagogique (intégration du test VectCutAPI dans les scripts)
- **Livré :**
  - `formation/02_SCRIPTS_LECONS.md` : tous les « [À CONFIRMER SUR LE PC DU CLIENT] » remplacés par les faits du test du 19/12/2026.
    - 1.1 : chemin des brouillons Windows (`C:\Users\<nom>\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\`), dossier caché AppData (astuce : coller le chemin dans la barre d'adresse), chemin modifiable dans les réglages, consigne « regarder sans toucher ».
    - 2.3 réécrite : VectCutAPI (lien, non officiel, gratuit, sans compte ni clé, dossier à part + venv, version testée), les 11 outils, l'étape d'adaptation pour CapCut 10 (sortie brute = 0 s, ne s'ouvre pas ; version adaptée = s'ouvre avec tout son contenu), règles de sécurité (CapCut fermé, `save_draft` avec `auto_deploy: false` puis dépôt par le script qui refuse d'écraser, nouveau nom, dossier des médias, liens « draft_url », anciens projets chiffrés, retester après chaque mise à jour), prompt de test et dépannage mis à jour.
    - 4.3 et 8.2 : étapes du chemin B avec `auto_deploy: false` + dépôt par le script d'adaptation, contrôle « durée différente de 0 s », nouveau nom à chaque version.
    - Cohérence : mode d'emploi (l. 15), 2.1 (tableau + « trois vérités »), 2.4 (checklist), 4.1 (début de prompt chemin B), note de fin réécrite.
  - `formation/01_PROGRAMME.md` : chemin communautaire (VectCutAPI + étape d'adaptation pour CapCut 10) et bonus « guide + script d'adaptation ».
  - Le script d'adaptation est cité comme « le script d'adaptation (fourni dans les ressources de la formation) » ; ni son contenu ni ses commandes n'ont été inventés.
- **Points à vérifier :**
  - **[À FINALISER]** (5 endroits dans 2.3, 4.3, 8.2) : commandes de téléchargement de la version e19f9824d1, de création du venv et d'installation, bloc de configuration pour l'application Claude, commande d'ajout dans Claude Code, commande pour lancer `deposer_test.py`. **Ne pas tourner 2.3, 4.3 (chemin B) ni 8.2 avant de les avoir.**
  - **[À CONFIRMER SUR LE PC]** : nom de l'option « emplacement des brouillons » dans CapCut 10 ; FFmpeg obligatoire ou non ; déclaration permanente du connecteur dans l'application Claude et dans Claude Code (le 19/12, le serveur MCP a été lancé à part) ; **images, audio et zooms (add_image, add_audio, add_video_keyframe) non testés** : à valider avec la pub du module 8 (6 images d'Awa + voix off + musique) ; Mac non testé.
  - La leçon 2.3 est plus dense qu'avant : elle risque de dépasser 12 min au tournage. Si c'est le cas, garder les règles de sécurité à l'écran et renvoyer les explications détaillées vers le guide, ou passer la durée à 14 min (et mettre à jour le total du module 2 dans `01_PROGRAMME.md`).
  - Tournage : flouter le nom de session Windows dans le chemin des brouillons ; ne jamais montrer ni ouvrir un lien « draft_url ».
  - Aucune voix off des leçons 1.1, 2.3, 4.3, 8.2 n'existait encore : rien à mettre à jour de ce côté.
- **Destinataire :** monteur vidéo.

### [20/12/2026] Agent : communication
- **Livré :** `formation/05_COMMUNICATION.md` : page de vente Chariow (titre, sous-titre, description courte, accroche, pour qui / pas pour qui, ce que tu sauras faire, 7 étapes, programme 10 modules / 28 leçons / environ 4 h 25, bonus dont « 100 prompts pour monter avec l'IA dans CapCut », ce qu'il faut avoir dont un ordinateur Windows ou Mac, offres, garanties réelles, foire aux questions de 14 questions dont « Est-ce officiel ? » et « Est-ce que ça marche dans mon pays ? », appel à l'action), calendrier organique sur 14 jours (Facebook, Instagram, TikTok, statut WhatsApp) avec ses conditions de départ, 5 messages WhatsApp et 1 e-mail de lancement.
- **Relu pour la cohérence :** `03_VIDEO_PROMO.md` et `03b_VOIX_OFF_promo.txt` (titre, 28 leçons, prix, bonus et mentions d'honnêteté conformes). Une seule correction : dans l'annonce longue de 03, « Paiement Mobile Money accepté » devient « Paiement Mobile Money ou carte, sur ma boutique Chariow ». La voix off n'a pas été modifiée.
- **Faits utilisés :** prix et contenu de `01_PROGRAMME.md` uniquement. Test du 19/12 présenté tel quel : test court (3 clips d'essai, 12 s), Windows, CapCut 10, le projet s'ouvre après une étape d'adaptation. Aucun témoignage, aucun chiffre de résultat, aucune urgence inventée.
- **Points à vérifier / décisions pour le marketing :**
  - Les emplacements `[DATE DE FIN DÉCIDÉE PAR FABRICE]` (fin du prix de lancement), remboursement et durée d'accès sont laissés vides : à remplir seulement si Fabrice décide une vraie règle, sinon supprimer ces lignes.
  - Mode de livraison sur Chariow (e-mail, espace client, page de remerciement) et moyens Mobile Money réellement proposés par pays : à confirmer sur chariow.com, puis compléter la question « Comment je reçois la formation ? ».
  - La FAQ et l'e-mail disent que l'étape d'adaptation pour CapCut 10 est expliquée : il faut donc que la leçon 2.3 et le guide des connecteurs l'intègrent (outil `deposer_test.py` ou équivalent remis aux élèves). Sinon, adapter ces phrases.
  - Chemin B sur Mac : pas encore testé. La FAQ renvoie au guide pour ce qui est vérifié sur chaque système.
  - FAQ « Mes vidéos sont-elles envoyées sur Internet ? » : vraie pour VectCutAPI avec l'envoi vers le nuage désactivé. À revoir si un autre connecteur est retenu.
  - Le calendrier J3 (capture du test), J9 (extrait de la démo 0.1) et J10 (avant / après) demandent de vraies captures : ne publier que des écrans réels.
  - Pas de lancement avant que le bonus « 100 prompts » et le guide des connecteurs soient rédigés (rappel du directeur). Premium : Fabrice confirme qu'il corrige lui-même chaque vidéo finale.
  - 03 garde l'objectif « Envoyer un message » ; avec Chariow, le marketing peut choisir un lien direct vers la page de vente. Le statut de 03 (« Aucune génération lancée ») ne correspond plus aux fichiers présents dans `formation/audio/` (dont `promo_voix_off_Fabrice.mp3`) : à mettre à jour par le monteur ou le directeur.
- **Destinataire :** marketing

### [20/12/2026] Agent : marketing
- **Livré :** `formation/06_MARKETING.md` : vérifications Chariow sourcées (27 + 2 sources), offre Essentiel / Premium (prix, net après commission, bonus, ce qui justifie le prix), configuration pas à pas de la boutique et du produit « Cours », tunnel pub → page Chariow → paiement → espace client → groupe, plan de lancement 14 jours aligné sur le calendrier de 05, boost Meta et TikTok (budget, ciblage, seuils, couper / augmenter), suivi des ventes, liste des changements faits, décisions restantes.
- **Vérifié sur Chariow (aide officielle, lue par extraits de recherche) :** commission 15 % (10 % au-delà de 5 000 $ cumulés) ; cartes + Mobile Money (Côte d'Ivoire confirmée : Wave, Orange Money, Moov, MTN, Djamo, carte ; autres pays à vérifier dans le tableau de bord) ; produit « Cours » avec vidéo téléversée sur Chariow, lien YouTube / Vimeo ou iframe ; accès dans l'espace client portal.chariow.com (e-mail + code) ; codes promo ; variantes de prix avec lien de paiement propre ; pixel Meta natif ; compte à rebours ; Chariow n'est pas partie à la transaction et aucune règle trouvée n'oblige à rembourser. **Non trouvé, à vérifier dans le tableau de bord :** liste des pays et moyens par pays, message de page de succès pour un Cours, prix barré, pixel TikTok, texte complet des conditions sur les remboursements et litiges.
- **Décision prise :** bouton de la pub = **« En savoir plus » vers la page Chariow** (Meta en objectif Trafic, optimisation « vues de la page de destination », pixel pour compter les achats), plus « Envoyer un message ». TikTok via **Promote** (le minimum d'Ads Manager, plus de 20 $/jour par groupe, dépasse le budget). Semaine 1 = 21 000 FCFA comme validé ; semaine 2 conditionnelle, plafond proposé 56 000 FCFA.
- **Décisions de Fabrice appliquées dans 05 et 06 :** prix de lancement jusqu'au 31/01/2027 inclus puis prix normal ; pas de remboursement écrit avant l'achat (offres, sous le bouton, FAQ, e-mail) ; accès à vie et mises à jour ; Premium corrigé par Fabrice lui-même (délai « à confirmer par Fabrice ») ; 4 h 27, leçons de 6 à 14 min, module 2 = 41 min.
- **Changements dans la communication :** 03b inchangée (validée). 03 : script et accroches inchangés ; statut corrigé ; annonces passées à « En savoir plus » ; section 5 remplacée par un renvoi vers 06. 05 : description courte, bloc de preuve « Testé avant de te le vendre », bloc « Qui t'accompagne » à remplir par Fabrice, FAQ livraison / remboursement / durée d'accès, sous le bouton. Détail dans 06, section 8.
- **Pour le monteur vidéo :** script plan par plan (`03_VIDEO_PROMO.md`, section 1), accroches A-D (section 3) et voix off (`03b_VOIX_OFF_promo.txt`) **validés sans changement**. Vérifier que `formation/audio/promo_voix_off_Fabrice.mp3` lit exactement le texte de 03b (sinon, régénération seulement après annonce du coût et accord de Fabrice). Exporter promo_A à D. La pub ne cite pas la date du 31/01 : ne pas l'ajouter à l'écran.
- **Points à vérifier :** J1 au plus tard le 18/01/2027 pour que les 14 jours restent au prix de lancement ; le 01/02/2027, passer les prix à 25 000 / 50 000 et couper les pubs à 15 000 ; test d'achat complet (06, 2.8) avant J1 ; compatibilité « pas de remboursement » à confirmer auprès du support Chariow ; espaces réservés restants : numéro WhatsApp, bloc « Qui t'accompagne », délai Premium.
- **Décisions restant à Fabrice :** date de J1, délai et format de la correction Premium, groupe (WhatsApp ou Telegram, durée promise), budget pub et plafond, pays ciblés, numéro WhatsApp public, bloc « Qui t'accompagne », hébergement des vidéos, compte à rebours en dernière semaine, codes promo, bonne prise de voix off.
- **Destinataires :** monteur vidéo (script et voix off de la pub), puis directeur général (l'ensemble : 03, 03b, 05, 06).

### [20/12/2026] Agent : directeur général (relecture finale)
- **Livré :** `formation/RAPPORT_DIRECTEUR.md` (remplace celui du 16/12) : verdict par livrable, corrections, bloquants, manques, décisions de Fabrice, verdict global.
- **Correction des fiches précédentes :** `formation/audio/promo_voix_off_Fabrice.mp3` lit l'**ANCIEN texte de la pub**. Il ne correspond pas à `03b_VOIX_OFF_promo.txt` et ne doit pas être monté (les fiches du marketing et de la communication demandaient seulement de le « vérifier »). Même chose pour `lecon_0-1_voix_off_Fabrice.mp3`, qui lit l'ancien texte de la leçon 0.1. `promo_voix_off_Tony.mp3` est un ancien essai avec une autre voix : à ne pas utiliser. **Nouvelle voix off de la pub : environ 315 crédits ElevenLabs, seulement avec l'accord de Fabrice.**
- **Corrigé moi-même :**
  - 01 : vente sur Chariow et conditions de Fabrice.
  - 03 : statut de la voix off.
  - 04 : boutons V13, V14 et V15 passés à « En savoir plus » ou alignés sur la page, en-tête, renvoi vers le boost.
  - 05 : script d'adaptation dans le bonus, « Commence ici », mention de non-affiliation.
  - 06 : voix off, seuil de commission contradictoire.
  - 02 : notes sur la voix off en 0.1 et au module 8, « Plugins » en 2.2, chiffres sans preuve retirés en 0.2 et 9.3, « en quelques minutes » retiré en 8.2.
  - 00 : chemin A aux États-Unis seulement (vérifié sur le web le 20/12).
  - `livrable/index.html` : marquée comme ancienne version, lecteurs audio marqués « ancien texte ».
- **Verdict global : À REPRENDRE.** Les textes sont bons, mais il manque la voix off de la pub (donc la pub montée), les 100 prompts, le guide des connecteurs, le script d'adaptation (pas de dossier `outils/`), les vidéos de référence et la page de consultation à jour. Les [À FINALISER] des leçons 2.3, 4.3 et 8.2 bloquent leur tournage. Tout le reste est bon pour le tournage.
- **Renvois :**
  - **Rédacteur pédagogique** : rédiger les 100 prompts et le guide des connecteurs. Avec Claude Code sur le PC de Fabrice : copier et relire `deposer_test.py` dans `outils/`, puis remplacer les [À FINALISER].
  - **Monteur vidéo** : après l'accord de Fabrice et la nouvelle voix off, monter promo_A à D et recaler les temps sur l'audio réel. Tester `add_image`, `add_audio` et `add_video_keyframe` pour la leçon 8.2.
  - **Constructeur de la page `livrable/`** : reconstruire la page à partir des fichiers actuels.
- **Destinataire :** Fabrice (décisions regroupées dans le rapport, section « Décisions restant à Fabrice »).

### [23/12/2026] Monteur vidéo : pub v2 montée (avec accord de Fabrice pour la voix)
- Livré : `formation/audio/promo_voix_off_Fabrice_v2.mp3` (« Voix Fabrice », eleven_v4, 34,8 s, 301 crédits ElevenLabs, texte exact de 03b) ; `formation/montage/pub_v2.json` (réglages) ; `formation/montage/pub_monte_ia_capcut_v2.mp4` (1080×1920, 30 i/s, 36,5 s), monté avec `outils/montage_pub.py`.
- Plans calés sur la vraie voix : 01_probleme 0–2,6 s · 03_tournage 2,6–4,7 · 02_declic 4,7–11,2 · 04_montage 11,2–23,55 · 05_succes 23,55–28,5 · 06_appel_action + écran prix dès 28,5 s (15 000 FCFA, 25 000 barré, « CLIQUE SUR « EN SAVOIR PLUS » »).
- Contrôle : images extraites à 1, 9, 16, 25, 31 et 35,5 s ; sous-titres lisibles, mots-clés en couleur, écran prix correct.
- Écarts avec la fiche de montage 03 : pas de cartes numérotées ① à ⑤ ni de musique (à ajouter dans CapCut si souhaité) ; plans calés sur la voix réelle au lieu des temps théoriques.
- Destinataire : directeur général.

### [23/12/2026] Agent : rédacteur pédagogique (ressources élèves)
- **Livré** (dossier créé `formation/ressources/`, documents datés du 20/12/2026 comme demandé) :
  - `GUIDE_CONNECTEURS.md` : les 3 chemins (tableau). A = app CapCut dans ChatGPT, États-Unis seulement au lancement, revérifié sur le web : aucune extension annoncée. B = VectCutAPI : non officiel, version e19f9824d1, testé sur Windows avec CapCut 10.0.0.4298, Mac pas testé. Pour B : prérequis (Python 3.10+, FFmpeg conseillé), installation dans un dossier à part avec venv, déclaration dans Claude, 8 règles de sécurité expliquées, bloc de règles à coller, test « TEST-connexion », dépannage en 9 cas (dont 0 s = adaptation oubliée, et le refus d'écraser), tableau testé / pas testé en 13 lignes. C = recette de montage. Checklist de fin de module 2.
  - `FICHE_COURONNE.md` : comment repérer la couronne ou le badge Pro, 3 réflexes, 16 fonctions IA avec une case « couronne chez toi ? » et un plan B sans abonnement, prompt « signale le Pro ». La fiche n'affirme jamais qu'une fonction est gratuite. Prix Pro US : environ 19,99 $.
  - `MODELE_PLAN_DE_MONTAGE.md` : fiche de la vidéo et tableau vierge (temps, image, texte, voix, son, transition), puis un exemple rempli : pub de 30 s, 9 plans, pour une boutique de pagnes fictive à Lomé (6 yards à 12 000 F, présenté comme prix d'exemple), avec le prompt du chemin C.
  - `CHECKLIST_EXPORT.md` : checklist contenu et technique, réglages CapCut (1080p, 30 i/s, MP4), tableau pour TikTok, Reels, Shorts, Facebook (Reels et fil 4:5), statut WhatsApp, zone sûre expliquée. « Vérifie dans l'application » partout où les valeurs changent.
- **Faits revérifiés sur le web (23/12/2026) :**
  - Statut WhatsApp : 90 s maximum selon l'aide de WhatsApp (c'était 60 s avant).
  - YouTube Shorts : jusqu'à 3 min.
  - Instagram Reels : les sources se contredisent (3, 15 ou 20 min), donc aucun chiffre n'est donné.
  - Chemin A : toujours États-Unis seulement.
- **Rien d'inventé :** commandes et contenu du script laissés en **[À FINALISER]**.
  - Téléchargement de la version e19f9824d1.
  - Création du venv.
  - Installation.
  - Emplacement et mode d'emploi du script.
  - Bloc de configuration pour l'application Claude.
  - Ajout dans Claude Code.
  - Lancement du script d'adaptation.
  - Copie de `deposer_test.py` dans les ressources.
- **[À CONFIRMER SUR LE PC]** :
  - FFmpeg obligatoire ou non.
  - Déclaration permanente du connecteur dans Claude et dans Claude Code.
  - Endroit où le projet du chemin A apparaît (impossible à tester hors États-Unis).
- **Points à vérifier :**
  - Le guide n'est pas remettable aux élèves tant que les [À FINALISER] restent. Il faut le faire avec Claude Code sur le PC de Fabrice.
  - L'exemple de pagnes est fictif : prix et quartier (Bè) sont des exemples.
  - Les zones sûres sont données en repères approximatifs.
  - Le bonus « 100 prompts » n'est toujours pas rédigé (hors de cette commande).
- **Destinataire :** directeur général.

### [23/12/2026] Agent : rédacteur pédagogique (bonus « 100 prompts »)
- **Livré :** `formation/07_BONUS_100_PROMPTS.md`, « 100 prompts pour monter avec l'IA dans CapCut ».
  - En tête : mode d'emploi en 6 points (remplir les [CROCHETS], donner des détails vrais, quel chemin pour quels prompts, demander une correction précise avec « Garde tout le reste identique », 2 allers-retours maximum, une version = un nom) et rappel honnête (l'IA peut se tromper, toujours vérifier dans CapCut ; on regarde la couronne et on n'affirme jamais qu'une fonction est gratuite ; chemin B non officiel avec ses règles ; Sora fermé ; données privées).
  - 10 catégories de 10 prompts, numérotés de 1 à 100 (vérifié : 100 titres). Pour chacun : un titre, « quand l'utiliser », le prompt dans un bloc de code avec des [CROCHETS], et souvent un conseil ou un plan B.
  - Exemples locaux : pagnes à Dantokpa, maquis à Angré, salon à Yopougon, téléphones à Adjamé, couture à Bamako et Ouagadougou, cosmétiques à Douala, église à Akpakpa, gâteaux, langues locales. Prix en FCFA.
  - Mention de non-affiliation en fin de document.
- **Cohérence avec les leçons :** les prompts 1, 11, 34, 41, 51 et 81 reprennent ceux des leçons 3.1, 3.2, 4.2, 2.4, 5.2 et 4.3, avec de légers ajouts (vérifier le total des durées, compte rendu final).
- **Catégorie 3 (chemin B) :**
  - Seuls les noms des outils VectCutAPI sont utilisés (create_draft, add_video, add_text, add_subtitle, add_audio, add_image, add_video_keyframe, get_video_duration, save_draft), avec un seul réglage nommé : `auto_deploy: false`.
  - **Aucun autre nom de paramètre n'est inventé.** Les prompts demandent à Claude de lire les réglages de chaque outil et de dire si un réglage n'existe pas. La recherche web du 23/12 n'a trouvé que des copies du README chez des tiers, sans liste fiable des paramètres.
  - Partout : nom de projet tout neuf, CapCut fermé, dépôt par le script d'adaptation, pas de lien « draft_url ».
- **Points à vérifier :**
  - **[À CONFIRMER SUR LE PC]** : add_image (prompt 25), add_audio (26), add_video_keyframe (27) et add_subtitle (28) n'ont pas été testés. Il faut aussi savoir si add_subtitle accepte un fichier .srt. Le prompt 40 (extraire des images avec Claude Code) a peut-être besoin de FFmpeg.
  - Le prompt 29 renvoie au script d'adaptation, dont la commande est encore [À FINALISER] dans le guide.
  - Les noms de fonctions CapCut (supprimer les silences, ducking, karaoké, vidéo longue en shorts, ajustement automatique) sont toujours donnés comme « le nom peut varier, peut porter la couronne ». À revérifier le jour J.
  - Le prompt 98 donne un exemple de budget de pub (3 000 FCFA par jour). Ce n'est qu'un exemple, différent du budget de lancement de Fabrice (06).
  - Prompt 61 : « micro à moins de 10 000 FCFA » est un ordre de grandeur, à vérifier ou à retirer.
- **Destinataire :** directeur général.

### [23/12/2026] Agent : marketing (décisions de lancement de Fabrice)
- **Livré :** `05_COMMUNICATION.md`, `06_MARKETING.md`, `03_VIDEO_PROMO.md`, `04_VISUELS.md` mis à jour. Dans `RAPPORT_DIRECTEUR.md`, la liste des décisions en attente est mise à jour : ce qui est décidé est retiré, ce qui reste est listé.
- **Décisions appliquées :**
  - **Dates.** J1 = lundi 18/01/2027, J14 = dimanche 31/01/2027. Les vraies dates sont dans les calendriers de 05 et 06. J+1 = lundi 01/02 : changement de prix et retrait du compte à rebours.
  - **Correction Premium.** « Sous 3 jours ouvrés après l'envoi de la vidéo », marqué *proposé, à valider par Fabrice* (offre, FAQ, e-mail, 06). Un onglet de suivi des délais est ajouté (06, section 7).
  - **Groupe d'entraide.** WhatsApp, avec [DURÉE DU GROUPE À CONFIRMER PAR FABRICE] partout. Plus aucune mention de Telegram pour le groupe ; le bot d'alertes de vente Telegram, qui sert seulement à Fabrice, est conservé.
  - **Pays.** Ordre Cameroun, Côte d'Ivoire, Mali, Burkina Faso, Togo, Bénin. Deux ensembles Meta : Cameroun + Côte d'Ivoire à 60 % (8 400 FCFA en semaine 1), les 4 autres à 40 % (5 600 FCFA). Le Bénin sort en premier si un pays doit être retiré. Les totaux sont inchangés : 21 000 en semaine 1, plafond de 56 000. Règle de rééquilibrage à J7 sur les vrais chiffres. Pour TikTok Promote, 2 ou 3 pays au plus par promotion.
  - **Aucun numéro.** Tous les [NUMÉRO WHATSAPP DE FABRICE] sont retirés de 03, 05 et 06. Les questions passent par la FAQ, le contact de la boutique (estournedigit@gmail.com) et les messages privés Facebook / Instagram. Le plan B « Messages » passe de WhatsApp à Messenger / Instagram Direct, parce qu'une conversation WhatsApp ouverte par une pub montre le numéro. La checklist de 04 interdit tout numéro et tout espace réservé sur les visuels. Pub v2 du monteur contrôlée : aucun numéro.
  - **Vidéos.** Hébergées sur Chariow (« Cours »).
  - **Compte à rebours.** Du 25 au 31/01/2027, fin à 23 h 59. Ce fuseau est à vérifier : à 23 h 59 GMT, il est déjà 0 h 59 le 1er février à Douala et à Cotonou, donc la page dira « heure d'Abidjan ».
  - **Présentation.** [PRÉSENTATION DE FABRICE À COLLER], rien d'inventé.
- **Vérifié sur l'aide Chariow le 23/12/2026 (sources [S30] à [S33] dans 06) :**
  - Paiement confirmé pour la Côte d'Ivoire (déjà) et pour le **Burkina Faso (Wave)**.
  - **Cameroun, Mali, Togo, Bénin : rien de publié par Chariow pour ces pays, donc « à vérifier dans le tableau de bord »** (ou par le chat du support), avant de les cibler.
  - Contact vendeur : onglet Service client (Communication), où le vendeur peut mettre un e-mail, un téléphone ou un WhatsApp ; **on ne remplit que l'e-mail**. Chaque boutique a aussi une page d'aide intégrée (`/help`), et le support Chariow répond par chat et par e-mail. **Aucun formulaire de contact vers le vendeur trouvé : à vérifier dans le tableau de bord.**
- **Points d'attention pour Fabrice :**
  - Dans un groupe WhatsApp, les membres voient en principe le numéro de l'administrateur. Il en va de même pour le message 3 posté dans des groupes. Si ton numéro doit rester privé, utilise un numéro dédié ou demande aux administrateurs de partager le lien.
  - Vérifier que les champs téléphone et WhatsApp vides dans Chariow n'affichent aucun numéro ailleurs (test 2.8).
- **Inchangés :** script plan par plan, accroches, texte de voix off (03b). Rien à refaire pour le monteur.
- **Restent à Fabrice :** valider le délai Premium, la durée du groupe et son numéro, la présentation et la photo, l'e-mail de service client, le budget et la répartition 60 / 40, les moyens de paiement des 4 pays non confirmés, les codes promo.
- **Destinataire :** directeur général.

### [23/12/2026] Agent : directeur général (relecture pub v2, 100 prompts, ressources, décisions de lancement)
- **Livré :** `formation/RAPPORT_DIRECTEUR.md` (remplace celui du 20/12) : un verdict par livrable, les corrections, les bloquants et la liste finale de ce que Fabrice doit fournir ou valider.
- **Décision de Fabrice appliquée ce jour : pas de groupe d'entraide** (ni WhatsApp ni autre).
  - Le groupe est retiré de 01, 02, 03, 03b, 05, 06 et `ressources/GUIDE_CONNECTEURS.md`. Il était déjà absent de 04, de 07 et des 3 autres ressources.
  - L'offre propose maintenant « 4 fiches pratiques » : guide des connecteurs, fiche couronne, modèle de plan de montage, checklist d'export.
  - Le support passe par l'e-mail de service client de la boutique et les messages privés Facebook / Instagram.
  - 03b et 03 disent exactement : « Vingt-huit leçons, cent prompts pour monter avec l'IA dans CapCut, et quatre fiches pratiques. »
  - *Les fiches plus haut (marketing du 23/12 : « groupe sur WhatsApp », « Inchangés : voix off 03b ») sont donc dépassées sur ce point.*
- **Pub v2 contrôlée (JSON) : ❌ à refaire, Fabrice s'en charge.**
  - Ce qui est conforme : texte identique à l'ancien 03b, écran prix juste, 36,5 s, aucun numéro.
  - Ce qui ne va pas : elle dit « un groupe d'entraide ». L'écran final n'a pas la mention d'honnêteté (« Ordinateur nécessaire · Connexion selon ton pays et ta version de CapCut · Méthode sans connecteur incluse ») ni l'étiquette « PRIX DE LANCEMENT ».
  - Nouvelle voix : environ 300 crédits ElevenLabs.
- **Autres corrections :**
  - 07 et guide : phrase sur Sora rendue exacte.
  - 07, prompt 61 : budget micro mis en crochets.
  - Guide : « environ 10 minutes de plus » retiré.
  - 02 : faux numéro « 07 00 00 00 00 » remplacé par un crochet.
- **Validé :**
  - 07 (100 prompts, règles VectCutAPI respectées, aucun paramètre inventé) ;
  - fiche couronne, modèle de plan de montage, checklist d'export (statut WhatsApp de 90 s revérifié sur le web) ;
  - dates 18 au 31/01/2027, 6 pays, aucun numéro, compte à rebours du 25 au 31/01 sur Chariow seulement.
- **Verdict global : À REPRENDRE.** Il reste : la pub v3 et sa voix ; `deposer_test.py` et les [À FINALISER] (guide, leçons 2.3, 4.3, 8.2) ; les tests add_image / add_audio / add_video_keyframe / add_subtitle ; les vidéos de référence ; le tournage ; `livrable/index.html`.
- **Renvois :**
  - **Fabrice** : la voix off et la pub v3.
  - **Rédacteur, avec Claude Code sur le PC** : le script et les commandes.
  - **Monteur** : la v3 avec la mention d'honnêteté et « PRIX DE LANCEMENT » sur l'écran final, si Fabrice le lui confie.
  - **Constructeur de `livrable/`** : la page à reconstruire.
- **Destinataire :** Fabrice.

### [23/12/2026] Monteur vidéo : pub v3 (sans groupe d'entraide)
- Livré : `formation/audio/promo_voix_off_Fabrice_v3.mp3` (« Voix Fabrice », eleven_v4, 34,0 s, 303 crédits, texte exact du nouveau 03b) ; `formation/montage/pub_v3.json` ; `formation/montage/pub_monte_ia_capcut_v3.mp4` (1080×1920, 36 s).
- Corrigé par rapport à la v2 : « quatre fiches pratiques » au lieu du groupe ; écran final avec l'étiquette « PRIX DE LANCEMENT » et la mention « Ordinateur nécessaire · Connexion selon ton pays et ta version de CapCut · Méthode sans connecteur incluse » (outil `montage_pub.py` : champs `badge` et `note`).
- Contrôle : images à 1, 9, 16, 25, 29 et 35 s, textes lisibles, prix correct, aucun numéro.
- La v2 (voix et vidéo) est périmée : ne pas diffuser.
- Destinataire : directeur général.

### [23/12/2026] Décisions de Fabrice intégrées (coordination)
- E-mail de service client de la boutique : estournedigit@gmail.com (fourni par Fabrice pour affichage public) → 05, 06.
- Correction Premium : « sous 3 jours ouvrés » **validé** → marqueurs « à valider » retirés de 05 et 06.
- Budget pub : Fabrice le fixe lui-même au lancement ; les montants de 06 §5.2 deviennent un exemple de départ.
- Paiement (06 §2.5) : recherche web du 23/12 → Cameroun (MTN MoMo, Orange Money), Bénin (MTN MoMo, Moov Money), Mali (Orange, Moov, non officiel), Togo (Flooz / T-Money non confirmés chez Chariow : le plus incertain). Retrait des gains : portefeuille Axa Zara → Mobile Money, MTN de préférence (choix de Fabrice) [S34]-[S36].
- Présentation : bloc « Qui t'accompagne » de 05 écrit depuis la vidéo de Fabrice (formation/presentation/).

### [23/12/2026] Page de consultation reconstruite
- `livrable/index.html` reconstruite (28 leçons, 100 prompts, 4 fiches, pub v3, présentation de Fabrice, calendrier 18-31/01/2027, sans groupe, aucun numéro). Script de reconstruction : `outils/construire_livrable.py`.
- Artifact « Formation vidéo IA » mis à jour (version 1798045247-9a5b) avec la pub v3, la voix v3 et la vidéo de présentation ; anciens MP3 retirés.
- 02 (note de la leçon 8.1) et RAPPORT_DIRECTEUR.md mis à jour : pub v3 et page livrées, à valider par le directeur.

### [23/12/2026] Agent : directeur général (2e passage : pub v3, page de consultation, décisions du jour)
- **Livré :** `formation/RAPPORT_DIRECTEUR.md` réécrit (verdict par livrable et verdict global).
- **Pub v3 : ✅ validée** (contrôle du JSON) : 79 mots de sous-titres identiques à 03b jusqu'à « quatre fiches pratiques » ; écran final à 27,78 s avec 15 000 FCFA, 25 000 barré, « PRIX DE LANCEMENT », « CLIQUE SUR « EN SAVOIR PLUS » » et la mention d'honnêteté ; voix v3 « Voix Fabrice » (34 s). La v2 reste interdite de diffusion.
- **Décisions du 23/12 vérifiées dans 05 et 06 :** délai Premium validé, e-mail estournedigit@gmail.com, budget fixé par Fabrice (5.2 = exemple), paiement par pays avec incertitudes dites, retrait Axa Zara → Mobile Money MTN (revérifié sur l'aide Chariow).
- **Corrigé :** 05 (vidéo de la page = pub v3 ; dernière phrase de « Qui t'accompagne » rendue honnête) ; 06 (§2.1 retrait MTN, §2.2 pub v3, §8 numéro marqué retiré, §9 décisions restantes remise à jour).
- **`livrable/index.html` : ⚠️ à régénérer, non modifiée.** Conforme sur 28 leçons, 100 prompts, offre sans groupe, aucun numéro, seul e-mail = estournedigit@gmail.com, Estunn Digit, pub v3. Périmé : « orthographe Estunn Digit à confirmer », « validation du directeur à faire » pour la pub, section « État », dernière phrase de « Qui t'accompagne ».
- **Verdict global : À REPRENDRE** (script d'adaptation, tests du chemin B, tournage). **Bon pour production :** pub v3, textes de vente 03/03b/05/06, 100 prompts et 3 fiches.
- **Renvois :** constructeur de `livrable/` → relancer `outils/construire_livrable.py` ; Fabrice → messages WhatsApp 3 et 4, photo réelle, format du retour Premium, retrait test de 1 $ vers MTN.
- **Destinataire :** Fabrice.

### [23/12/2026] Monteur vidéo : génériques animés des leçons (motion design, 0 crédit)
- **Livré (code)** : `outils/motion_lecon/gabarit.html` (page 1920×1080, fonction `render(t)`), `outils/motion_lecon/rendu.js` (capture image par image avec Playwright + ffmpeg), `outils/motion_lecon/planche.sh` (planche de contrôle de 6 images).
- **Livré (vidéos)** dans `formation/montage/lecons/` : `lecon_0-1_intro.mp4`, `lecon_0-1_fin.mp4`, `lecon_2-3_intro.mp4`, `lecon_2-3_fin.mp4`, `lecon_4-3_intro.mp4`, `lecon_4-3_fin.mp4`. Format : 1920×1080, 30 i/s, H.264, avec une piste son AAC muette pour faciliter le collage dans CapCut. Durées : intro 4 s, fin 3 s.
- **Contenu** :
  - fond bleu nuit #0F1B2D avec une grille qui dérive ;
  - timeline de montage dont les clips (orange, vert, sable) glissent et s'emboîtent, avec une tête de lecture ;
  - fil lumineux du nœud « IA » au nœud « CapCut », parcouru par une impulsion ;
  - « MODULE X » en orange tapé à la machine, puis le titre du module ;
  - numéro de la leçon en vert et titre en sable, qui montent mot par mot ;
  - fin de leçon : « LEÇON SUIVANTE → X.Y », le titre de la leçon suivante, puis « FORMATION · Monte tes vidéos avec l'IA dans CapCut » ; les clips repartent et l'image se fond au noir.
- **Respect des consignes** : police Montserrat ; aucun logo (« CapCut » est du texte simple) ; aucun numéro de téléphone ; aucun groupe.
- **Usage** : `node outils/motion_lecon/rendu.js --lecon 5.2`. Le script lit le module, le titre et la leçon suivante dans `01_PROGRAMME.md`. Il accepte aussi des valeurs forcées : `--module`, `--titre`, `--suivante`, `--suivante-num`, `--mode intro|fin`. Pour les 28 leçons, compter environ 25 s de rendu par leçon. Pour la 9.3, la fin affiche « Fin de la formation : à toi de publier ! ».
- **Contrôle** :
  - planches de 6 images par vidéo regardées ;
  - 1re passe : le titre de la formation touchait le nœud IA, les halos apparaissaient avant les nœuds, il y avait un trou sous « LEÇON SUIVANTE » et la flèche était trop petite ;
  - 2e passe : tout est corrigé, aucun texte coupé, aucun chevauchement, contraste correct.
- **À faire à la main dans CapCut** : placer l'intro au début de chaque leçon et la fin à la fin. Option : ajouter un petit son libre de droits (« whoosh ») sur l'intro, car la piste son est muette.
- **Destinataire :** directeur général.

### [23/12/2026] Monteur vidéo (session principale) : pub v4 en motion design
- Livré : `formation/montage/pub_motion_v4.mp4` (1080×1920, 30 i/s, 36 s, voix « Voix Fabrice » v3, son 48 kHz à −14 LUFS). Moteur : `outils/motion_pub/pub.html` (fonction `render(t)`), `rendre.js` (capture Playwright + ffmpeg), `apercu.js` (images fixes), `mots_v3.json`. 0 crédit.
- Scènes calées sur la voix : téléphone bloqué / vidéos qui dorment / bulles « IA » balayées / « Ici, l'IA monte TES vidéos dans CapCut » / connexion ordi → IA → CapCut (ChatGPT, Claude en texte, aucun logo) / script, rushes, consigne envoyés / timeline analysée puis montée / étapes ouvrir-retoucher-publier / compteurs 28, 100, 4 / carte prix (PRIX DE LANCEMENT, 25 000 barré, 15 000 FCFA) / bouton « EN SAVOIR PLUS » + mention d'honnêteté.
- Contrôle : 9 images vérifiées, textes lisibles, aucun numéro, aucun groupe.
- Remarque : pas de musique (à ajouter dans CapCut si souhaité). Destinataire : directeur général.

### [23/12/2026] Monteur vidéo : génériques de toutes les leçons (28/28, 0 crédit)
- **Livré** dans `formation/montage/lecons/` : intro (4 s) et fin (3 s) des 25 leçons restantes (0.2, 1.1 à 1.3, 2.1, 2.2, 2.4, 3.1, 3.2, 4.1, 4.2, 5.1 à 5.3, 6.1 à 6.3, 7.1, 7.2, 8.1 à 8.3, 9.1 à 9.3), soit 50 nouveaux fichiers. Avec 0.1, 2.3 et 4.3, cela fait **56 fichiers** : `lecon_X-Y_intro.mp4` et `lecon_X-Y_fin.mp4` pour les 28 leçons. Tous les fichiers ont été vérifiés avec ffprobe : 1920×1080, 30 i/s, H.264 et piste AAC muette.
- **Rendu** : `node outils/motion_lecon/rendu.js --lecon X.Y`. Les titres viennent de `01_PROGRAMME.md`. La fin de la 9.3 affiche « Fin de la formation : à toi de publier ! ».
- **Contrôle (planches de 6 images regardées)** :
  - échantillon d'une leçon sur cinq : 0.2, 2.2, 4.1, 6.2 et 8.2 ;
  - tous les titres longs, de 70 caractères ou plus : 1.1, 2.1, 2.4, 5.3, 6.3, 7.1, 9.1 et 9.3 ;
  - fins qui annoncent un titre long : 0.2, 5.2, 8.3 et 9.2, ainsi que la fin de la 9.3.
  - Résultat : les titres passent sur 2 lignes, sans débordement, sans mot coupé et sans chevauchement avec les nœuds IA/CapCut ou la timeline. Les titres de module les plus longs (modules 2, 4 et 5) tiennent aussi sur une ligne.
- **Corrections** : aucune. Le gabarit n'a pas été modifié et aucune leçon n'a été refaite.
- **À faire à la main dans CapCut** : placer l'intro au début et la fin à la fin de chaque leçon. Option : ajouter un son « whoosh » libre de droits sur l'intro.
- **Destinataire :** directeur général.

### [23/12/2026] Monteur vidéo (session principale) : accroches B, C, D en motion design — voix gratuite
- Décision de Fabrice (23/12) : **ne plus dépenser de crédits ElevenLabs** pour les accroches ; utiliser une voix gratuite.
- Voix : Piper (logiciel libre, local, sans compte), voix française « Tom » (fr_FR-tom-medium). Testée contre « UPMC » : Tom plus clair (contrôle Whisper). Limite : Piper prononce mal « l'IA » ; le sous-titre et le texte à l'écran l'écrivent correctement. Fichiers : `formation/audio/accroches/`.
- Vidéos : `formation/montage/pub_motion_v4_accroche_B.mp4` (ciseaux barrés, « Arrête de tout monter toi-même »), `_C.mp4` (robot / tortue, « L'IA peut monter tes vidéos dans CapCut. Toi, tu montes encore à la main ? »), `_D.mp4` (horloge, « 22 h, et tu montes encore ta vidéo du jour ? »). Chaque accroche (~5 s) remplace les 4,45 premières secondes de la pub v4 ; la suite garde « Voix Fabrice ». Durées ~36,3–36,8 s.
- Outil : `outils/motion_pub/rendre_accroche.js` + mode accroche dans `pub.html`. 0 crédit.
- Remarque : la voix change entre l'accroche (Tom) et la suite (Fabrice). À tester en A/B contre la v4 ; si une accroche gagne, Fabrice pourra la réenregistrer lui-même au téléphone (gratuit) pour garder une seule voix.
- Destinataire : directeur général.

### [23/12/2026] Monteur vidéo (session principale) : musique de fond
- Demande de Fabrice : ajouter un son de fond pour animer.
- Musique composée par code (`outils/musique/fond.py`) : 112 BPM, accords La mineur / Fa / Do / Sol, kick, clap, basse, arpèges ; « whoosh » sur chaque changement de scène, « impact » à l'arrivée du prix. Libre de droits (aucune source externe), 0 crédit. Fichier : `formation/audio/musique_fond_pub.wav`.
- Mixage (`outils/musique/mixer.sh`) : musique baissée automatiquement sous la voix (ducking), −14 LUFS. Voix vérifiée intelligible (transcription Whisper).
- Livrés : `pub_motion_v4_musique.mp4` (version à publier) et `pub_motion_v4_accroche_{B,C,D}_musique.mp4`. Les versions sans musique restent disponibles.
- Destinataire : directeur général.
