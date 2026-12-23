# Rapport du directeur général
*Formation « Monte tes vidéos avec l'IA dans CapCut » · sous-titre « Connecte l'IA à CapCut : elle monte pour toi, tu retouches, tu publies » · 2e relecture du 23 décembre 2026 : pub v3 et sa voix, page de consultation `livrable/index.html`, décisions de Fabrice du jour (délai Premium, budget, e-mail, paiement et retrait, présentation). Remplace la 1re relecture du même jour.*

**Décisions de Fabrice vérifiées dans tous les documents :**
- **Prix de lancement :** Essentiel 15 000 FCFA, Premium 30 000 FCFA (au lieu de 25 000 et 50 000), jusqu'au 31/01/2027 inclus.
- **Conditions :** pas de remboursement, écrit avant l'achat ; accès à vie.
- **Contenu :** 10 modules, 28 leçons (2+3+4+2+3+3+3+2+3+3), environ 4 h 27 ; bonus 100 prompts + 4 fiches pratiques.
- **Vente :** sur Chariow, bouton « En savoir plus ».
- **Calendrier :** J1 = lundi 18/01/2027, J14 = dimanche 31/01/2027 ; compte à rebours sur Chariow seulement, du 25 au 31/01.
- **Pays :** Cameroun, Côte d'Ivoire, Mali, Burkina Faso, Togo, Bénin.
- **Pas de groupe d'entraide** (ni WhatsApp ni autre) ; **aucun numéro de téléphone** ; support par **estournedigit@gmail.com** et messages privés Facebook / Instagram.
- **Nouveau (23/12) :** délai Premium « sous 3 jours ouvrés après l'envoi de la vidéo » **validé** ; **budget pub fixé par Fabrice** au lancement (06 §5.2 = exemple) ; **retrait des gains** : Revenus → portefeuille Axa Zara → Mobile Money, **MTN de préférence** ; présentation « Estunn Digit » écrite depuis sa vidéo.

**Revérifié sur le web le 23/12/2026 :**
- Retrait Chariow : les gains passent par le portefeuille Axa Zara (72 h au plus), puis retrait vers Mobile Money (MTN, Orange, Wave, Moov selon le pays), minimum 1 $, vérification d'identité nécessaire. Conforme à 06 §2.5.
- Moyens de paiement par pays : seuls la Côte d'Ivoire et le Burkina Faso (Wave) sont confirmés par des pages Chariow ; Cameroun, Mali, Bénin = « attendu », Togo = incertain. 06 le dit honnêtement.

---

## Verdict par livrable (2e passage du 23/12)

| Livrable | Verdict | Commentaire |
|---|---|---|
| `03b_VOIX_OFF_promo.txt` | ✅ validé | 6 phrases, « quatre fiches pratiques », aucun groupe, aucun numéro. |
| `audio/promo_voix_off_Fabrice_v3.mp3` | ✅ validé | « Voix Fabrice », 34,0 s, 303 crédits, généré avec l'accord de Fabrice. |
| `montage/pub_v3.json` + `pub_monte_ia_capcut_v3.mp4` | ✅ validé (contrôle du JSON, pas de lecture vidéo) | **Sous-titres :** les 79 mots reprennent 03b mot pour mot jusqu'à « pratiques. » (nombres écrits en chiffres : 28, 100, 4). **Écran final dès 27,78 s :** « 15 000 FCFA », « 25 000 FCFA » barré, étiquette **« PRIX DE LANCEMENT »**, « CLIQUE SUR « EN SAVOIR PLUS » », mention **« Ordinateur nécessaire · Connexion selon ton pays et ta version de CapCut · Méthode sans connecteur incluse »**. Durée 36 s, voix jusqu'à 34 s. Les phrases « Prix de lancement… » et « Clique sur le bouton… » ne sont pas sous-titrées : l'écran final les affiche, c'est acceptable. Facultatif : cartes ① à ⑤ et musique. |
| `audio/…_v2.mp3`, `pub_v2.json`, `pub_…_v2.mp4` | ❌ périmés | Disent « un groupe d'entraide » : **ne pas diffuser**. |
| `05_COMMUNICATION.md` | ⚠️ corrigé | Délai Premium validé, e-mail partout, aucun numéro, aucun groupe. Corrigé : vidéo de présentation de la page = pub v3 (au lieu de `promo_A.mp4`) ; dernière phrase de « Qui t'accompagne » rendue exacte (« je l'ai construite à partir de ce que j'ai testé moi-même », au lieu de « pour monter mes vidéos plus vite », que le test de 12 s ne prouve pas) et note « sauf la dernière phrase, ajoutée ». |
| `06_MARKETING.md` | ⚠️ corrigé | §2.5 (paiement par pays, retrait Axa Zara → MTN) et §5.2 (budget = exemple) conformes. Corrigé : §2.1 retrait « MTN de préférence » ; §2.2 vidéo = pub v3 ; §8 note sur le numéro retiré ; **§9 « Décisions qui restent » remise à jour** (elle demandait encore de valider le délai Premium, de fournir l'e-mail, de confirmer le budget, de refaire la v2, et parlait d'une « présentation tirée du blog »). |
| `livrable/index.html` | ⚠️ à régénérer (non modifié par moi) | **Conforme :** 28 leçons (somme des modules = 28), 100 prompts, 4 fiches, Premium sous 3 jours ouvrés, offre sans groupe (« pas de groupe » écrit dans Support), aucun numéro de téléphone (recherche sans résultat), e-mail estournedigit@gmail.com (5 fois, seule adresse), « Estunn Digit » et vidéo de présentation, pub v3 + voix v3 + texte de 03b. **À corriger par le constructeur (`outils/construire_livrable.py`, puis relance) :** (1) ligne ≈ 4224 « orthographe « Estunn Digit » à confirmer » : déjà confirmée ; (2) ligne ≈ 4216 « validation du directeur à faire » pour la pub : maintenant validée ; (3) section « État » : reprendre ce rapport (pub v3 validée, budget = Fabrice, retrait MTN) ; (4) « Qui t'accompagne » : reprendre la nouvelle dernière phrase de 05. Les mentions WhatsApp restantes sont des statuts, des exemples de boutique d'élève ou des prompts : pas un groupe d'entraide. |
| Autres livrables (00, 01, 02, 02b, 03, 04, 07, ressources) | inchangés | Verdicts de la 1re relecture du 23/12 maintenus (guide des connecteurs pas encore remettable : 8 [À FINALISER]). |

---

## Corrections faites par le directeur (2e passage, 23/12/2026)
1. `05` : vidéo de présentation de la page = `montage/pub_monte_ia_capcut_v3.mp4` ; phrase finale de « Qui t'accompagne » rendue honnête, note d'origine précisée.
2. `06` §2.1 : retrait vers MTN de préférence (Axa Zara → Mobile Money).
3. `06` §2.2 : vidéo de présentation = pub v3.
4. `06` §8 : la mention « numéro WhatsApp pour les questions avant achat » (historique du 20/12) est marquée « retiré le 23/12 ».
5. `06` §9 : liste des décisions restantes remise à jour (délai Premium, e-mail, budget, retrait MTN, présentation, pub v3 sortis de la liste ; ajout des messages WhatsApp 3 et 4).

---

## Bloquants avant le lancement
- [ ] **Script d'adaptation** : copier `deposer_test.py` dans `outils/`, le relire, puis remplacer les [À FINALISER] du guide et des leçons 2.3, 4.3 et 8.2 (avec Claude Code sur le PC de Fabrice).
- [ ] **Tests restants du chemin B** : `add_image`, `add_audio`, `add_video_keyframe`, `add_subtitle` ; déclaration permanente dans Claude / Claude Code ; FFmpeg obligatoire ou non.
- [ ] **Vidéos de référence** (leçon 4.2 et atelier) : 1 ou 2.
- [ ] **Tournage et mise en ligne** des 28 leçons sur Chariow, « Commence ici » (100 prompts + 4 fiches), test d'achat complet (06 §2.8).
- [ ] **Paiement** : moyens affichés à l'écran pour chaque pays ; vérification d'identité et retrait test de 1 $ vers MTN.
- [ ] **Page `livrable/index.html`** à régénérer avec les 4 points ci-dessus (petit travail, pas bloquant pour la vente).

## Ce que Fabrice doit encore fournir ou valider
1. **Leçon 0.1** : voix off à régénérer avec « Voix Fabrice » (coût annoncé avant, environ 300 crédits) ou texte dit face caméra.
2. **Accroches B, C, D de la pub** : seulement si tu le veux, coût annoncé avant chaque génération.
3. **Photo réelle** ou vidéo de présentation sans le filigrane HeyGen (la vidéo actuelle est un avatar HeyGen : c'est honnête tant qu'on ne la présente pas comme une vidéo filmée).
4. **Premium** : format du retour (écrit, vocal, vidéo) et nombre d'allers-retours.
5. **Budget pub** : le montant réel au lancement (06 §5.2 n'est qu'un exemple).
6. **Moyens de paiement** à confirmer à l'écran ou par le chat du support Chariow (Cameroun, Mali, Togo, Bénin, et Burkina hors Wave). Un pays non confirmé n'est pas ciblé.
7. **Support Chariow** : « pas de remboursement » compatible ; fuseau du compte à rebours (« heure d'Abidjan ») ; aucun numéro quand les champs téléphone et WhatsApp sont vides.
8. **Codes promo** : aucun pendant le lancement ?
9. **Messages WhatsApp 3 (groupes d'autres personnes, J6) et 4 (relance)** : les garder ? Tu ne veux pas de groupe WhatsApp ni de numéro visible : si tu postes toi-même dans un groupe, les membres voient ton numéro. Ma recommandation : supprimer le message 3 ou le confier aux administrateurs.
10. **Facebook / Instagram** : vérifier que ta page et ton compte acceptent les messages privés.
11. *(Pour info)* L'agent `.claude/agents/05-marketing.md` parle encore d'« accès au groupe d'entraide » : c'est une configuration, je n'y touche pas.

## Points à vérifier par Fabrice le jour J
- CapCut dans ChatGPT sur ton compte (aujourd'hui États-Unis seulement).
- Prix de CapCut Pro chez toi et fonctions avec couronne.
- Noms des menus de CapCut 10.

---

## Verdict global

**À REPRENDRE** pour le lancement complet : le guide des connecteurs et les leçons 2.3, 4.3, 8.2 attendent le script d'adaptation et les tests ; les leçons ne sont pas tournées.

**✅ BON POUR PRODUCTION dès maintenant :**
- **Pub v3** (`montage/pub_monte_ia_capcut_v3.mp4`) et sa voix : diffusable dès J1 (18/01/2027). La v2 ne l'est pas.
- **Textes de vente** : page Chariow (05), plan marketing et configuration Chariow (06), textes de pub (03, 03b).
- **Tournage** : leçons 0.2, 1.2, 1.3, 2.1, 2.4, 3.x, 4.1, 4.2 (avec une vidéo de référence), 5.x, 6.x, 7.x, 8.1, 8.3, 9.x ; 1.1 avec vérification du nom de l'option ; 2.2 selon ton compte.
- **Remise aux élèves** : 100 prompts, fiche couronne, modèle de plan de montage, checklist d'export.
