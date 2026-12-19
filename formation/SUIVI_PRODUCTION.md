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
