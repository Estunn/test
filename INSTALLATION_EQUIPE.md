# Installer l'équipe d'agents de Fabrice

L'équipe existe sous deux formes :
- **les 6 agents** (`.claude/agents/`), utilisés par **Claude Code** ;
- **le skill** `equipe-production-video` (`skills/equipe-production-video.zip`), utilisé par **Claude** dans le chat (site, app ordinateur, téléphone).

Les noms des menus peuvent varier selon la version de l'application.

## 1. Claude dans le chat (claude.ai, app ordinateur, app téléphone)
1. Télécharge `skills/equipe-production-video.zip` depuis GitHub (dépôt `estunn/test`, branche `claude/hopeful-darwin-29i7gk`).
2. Sur claude.ai : **Paramètres → Capacités** (ou « Fonctionnalités »). Active l'**exécution de code** si elle ne l'est pas.
3. Dans la partie **Skills** : **Importer un skill** → choisis le fichier zip.
4. Active le skill. Il est lié à ton compte : tu le retrouves sur le site, l'app ordinateur et l'app téléphone.
5. Pour l'utiliser : « Fais travailler l'équipe de production sur … ».

## 2. Claude Code sur ton PC (Windows)
Pour que les agents marchent dans **tous** tes projets :
1. Ouvre le dossier `C:\Users\TON_NOM\.claude\` (crée-le s'il n'existe pas ; il peut être caché).
2. Crée dedans un dossier `agents` et copies-y les 6 fichiers `.md` du dossier `.claude/agents/` (ou décompresse `skills/agents-claude-code.zip` dans `C:\Users\TON_NOM\.claude\`).
3. Crée aussi `C:\Users\TON_NOM\.claude\skills\equipe-production-video\` et mets-y `SKILL.md`.
4. Redémarre Claude Code et tape `/agents` : tu dois voir directeur, redacteur-formation, createur-visuels, monteur-video, communication, marketing.

Pour ce projet seulement : il suffit de cloner le dépôt, les agents sont déjà dans `.claude/agents/`.

## 3. Claude Code sur le web ou le téléphone (sessions en ligne)
Rien à installer : les agents sont dans le dépôt, ils se chargent automatiquement dans chaque session ouverte sur `estunn/test`.

## Le circuit de travail
```
Rédacteur → Créateur de visuels → Monteur ──┐
                                            ├──→ Directeur général → Fabrice
Communication → Marketing ──────────────────┘
          (le script pub validé part aussi au Monteur)
```
Chaque agent laisse sa fiche dans `formation/SUIVI_PRODUCTION.md` en disant à qui il transmet.
