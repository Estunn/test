# AgentOS de Fabrice : mini agents IA

Un serveur [AgentOS (Agno)](https://docs.agno.com/agent-os) avec deux équipes de mini agents,
une par projet. Chaque agent correspond à une section d'une tâche planifiée Claude.

### Projet LinkedIn (personal branding) — tâche du lundi « LinkedIn Fabrice — préparation hebdo »

| Agent (`agent_id`) | Rôle | Section de la tâche du lundi |
| --- | --- | --- |
| `linkedin-veille` | Sujets et formats de la semaine, avec sources (recherche web) | 1. Veille |
| `linkedin-analyste` | Bilan des statistiques LinkedIn et décisions | 2. Analyste |
| `linkedin-redacteur` | 3 posts (mardi, mercredi, jeudi 8 h) et une amélioration du profil | 3. Rédacteur & calendrier |
| `linkedin-createur` | Brief visuel de chaque post pour Canva | 4. Créateur visuels |

Contexte et règles : `linkedin.py` (parcours de Fabrice, piliers, ton ; aucune invention de
diplôme, d'expérience ni de chiffre ; les agents ne publient jamais rien).

### Page Facebook Estunn Digit — tâche du dimanche (inchangée pour l'instant)

| Agent (`agent_id`) | Rôle |
| --- | --- |
| `veille-tendances` | Tendances de la semaine, avec sources |
| `analyste-stats` | Bilan chiffré, meilleurs et moins bons posts, décisions |
| `redacteur-calendrier` | Lignes du calendrier et légendes finales |
| `createur-visuels-voix` | Briefs visuels, prompts d'image, scripts de voix off « Adina » |

La tâche du dimanche n'appelle pas encore ces agents. Le prompt prêt à l'emploi est dans
[`tache-dimanche.md`](tache-dimanche.md), à utiliser plus tard si tu le souhaites.

## Deux façons de faire tourner les agents

1. **Sans serveur (déjà en place, gratuit)** : la tâche planifiée du lundi lance elle-même un
   sous-agent par section, avec les mêmes consignes. Rien à installer.
2. **Avec ce serveur AgentOS** : la tâche appelle les agents de ce serveur par le connecteur
   « Fabrice AgentOS ». Les agents gardent une mémoire d'une semaine à l'autre. Avec Gemini,
   le modèle est gratuit.

La tâche du lundi utilise le serveur s'il est connecté et répond, sinon elle revient seule à la
façon 1.

## Comment ça marche

```
Tâche planifiée Claude (lundi LinkedIn, ou dimanche Facebook)
 ├─ récupère les données : profil LinkedIn (lecture seule), calendrier (Claude Docs), stats
 ├─ appelle chaque mini agent via le connecteur « Fabrice AgentOS » (MCP)
 │     └─ AgentOS (ton serveur) ─ agents Agno ─ Gemini (gratuit) ou Claude (payant)
 └─ agit sur leurs réponses : met à jour le calendrier, prépare visuels et brouillons
```

- Les agents **n'ont pas accès** à LinkedIn, Windsor.ai, vidIQ ni au calendrier : la tâche
  planifiée leur envoie les données dans le message.
- Chaque agent se souvient de ses 3 derniers passages (même `session_id` chaque semaine), donc
  l'analyste compare avec les semaines précédentes.
- Les agents ne publient et ne programment rien.

## Ce qu'il te faut (version gratuite)

1. **Une clé Gemini gratuite** : sur [aistudio.google.com](https://aistudio.google.com), connecte-toi
   avec un compte Google, puis **Get API key → Create API key**. Pas de carte bancaire.
   Limites à connaître : un nombre de requêtes par minute et par jour (largement suffisant pour
   une tâche par semaine), et sur l'offre gratuite Google peut utiliser les échanges pour
   améliorer ses produits. N'y mets donc rien de confidentiel.
2. **Un hébergement public en HTTPS** : [Render](https://render.com) (gratuit, étapes
   ci-dessous), ou Railway (environ 5 $ par mois, sans mise en veille).
3. **Facultatif, une base Postgres gratuite** : [Neon](https://neon.tech). Sans elle, la mémoire
   des agents est effacée à chaque redémarrage du serveur.

## Déploiement gratuit sur Render

Hugging Face demande maintenant un abonnement PRO pour ce type de serveur. Render a une offre
gratuite sans carte bancaire.

1. Crée un compte sur [render.com](https://render.com) avec ton compte GitHub, et autorise Render
   à lire ce dépôt.
2. **New → Web Service**, choisis ce dépôt, puis :
   - Branch : `claude/bold-newton-yc7wrb` (ou `main` une fois la branche fusionnée).
   - Root Directory : `agentos`. Language : **Docker**.
   - Instance Type : **Free**.
3. Dans **Environment Variables** (Render fournit `PORT` tout seul) :
   - `AGENTS_PROVIDER` = `gemini` ; `GOOGLE_API_KEY` = ta clé Gemini.
   - `AGENTOS_URL` = `https://<nom-du-service>.onrender.com` (l'adresse s'affiche en haut de la
     page du service ; tu peux l'ajouter après le premier déploiement).
   - `MCP_CONNECT_SECRET`, `OS_SECURITY_KEY`, `AGENTOS_MCP_SIGNING_KEY` : trois mots de passe
     différents d'au moins 32 caractères.
   - `OWNER_EMAILS` : ton e-mail.
   - `DATABASE_URL` : l'adresse de ta base Neon (conseillé, voir plus bas).
4. **Create Web Service**, attends **Live**, puis ouvre
   `https://<nom-du-service>.onrender.com/mcp/server-card`.

Limites honnêtes de l'offre gratuite :
- Le serveur **s'endort après 15 minutes sans requête** et met environ une minute à se réveiller.
  Si le réveil est trop lent le lundi, la tâche passe aux sous-agents (façon 1).
- Le disque est effacé à chaque mise en veille : sans `DATABASE_URL`, les agents oublient les
  semaines précédentes. La base Postgres gratuite de Render expire après 30 jours ; prends plutôt
  [Neon](https://neon.tech) (gratuite, sans carte) et colle son adresse de connexion dans
  `DATABASE_URL`.

## Déploiement sur Railway (payant, sans mise en veille)

1. Sur Railway : **New Project → Deploy from GitHub repo**, choisis ce dépôt. Dans les réglages
   du service, mets **Root Directory** = `agentos` (Railway détecte le `Dockerfile`).
2. Dans le même projet : **New → Database → PostgreSQL**.
3. Dans le service : **Settings → Networking → Generate Domain**. Note l'adresse, par exemple
   `https://estunn-agentos.up.railway.app`.
4. Dans **Variables**, ajoute (modèle complet dans `.env.example`) :
   - `AGENTS_PROVIDER` = `gemini` et `GOOGLE_API_KEY`, ou `ANTHROPIC_API_KEY` si tu préfères
     Claude (payant, environ 2 à 5 $ par mois en plus).
   - `AGENTOS_URL` : l'adresse de l'étape 3, sans `/mcp` ni barre finale.
   - `MCP_CONNECT_SECRET`, `OS_SECURITY_KEY`, `AGENTOS_MCP_SIGNING_KEY` : trois secrets
     différents, chacun généré avec `openssl rand -base64 32` (ou un générateur de mots de
     passe, 32 caractères minimum).
   - `DATABASE_URL` : `${{Postgres.DATABASE_URL}}` (référence à la base de l'étape 2).
   - `OWNER_EMAILS` (conseillé) : ton e-mail, pour que toi seul puisses utiliser les agents.
5. Redéploie. Ouvre `https://<ton-domaine>/mcp/server-card` : la page doit lister les outils
   `run_agent`, `get_agentos_config`, etc.

Le serveur refuse de démarrer si `AGENTOS_URL` est défini sans `MCP_CONNECT_SECRET` ou sans
`OS_SECURITY_KEY` : sans eux, n'importe qui pourrait utiliser tes agents (et ta clé API).

## Connecter AgentOS à Claude

1. Dans claude.ai : **Paramètres → Connecteurs → Ajouter un connecteur personnalisé**.
2. Nom : `Fabrice AgentOS`. URL : `https://<ton-domaine>/mcp`. Laisse vides les champs
   facultatifs « OAuth Client ID » et « Client Secret ».
3. Sur la page de connexion qui s'ouvre : tape `MCP_CONNECT_SECRET` et ton e-mail (le même que
   dans `OWNER_EMAILS`).
4. Ajoute ce connecteur à la tâche planifiée du lundi « LinkedIn Fabrice — préparation hebdo »
   (page de la tâche dans claude.ai, rubrique des connecteurs). Son prompt sait déjà l'utiliser.

**Facultatif, os.agno.com** : pour discuter avec tes agents dans l'interface web d'Agno, ajoute
ton serveur sur [os.agno.com](https://os.agno.com) avec son adresse et `OS_SECURITY_KEY`.

## En local

```bash
cd agentos
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export AGENTS_PROVIDER=gemini GOOGLE_API_KEY=...
python app.py            # http://localhost:7777, MCP sur http://localhost:7777/mcp
```

En local, sans `AGENTOS_URL`, le point MCP n'accepte que les requêtes de la machine elle-même.

## Modifier les agents

- Projet LinkedIn (parcours, piliers, règles, agents) : `linkedin.py`.
- Estunn Digit (marque, couleurs, règles) : `marque.py` ; ses agents : `agents.py`.
- Fournisseur : `AGENTS_PROVIDER` = `gemini` (gratuit) ou `anthropic` (par défaut, payant).
- Avec Gemini gratuit, les agents de veille ne cherchent pas eux-mêmes sur le web (la recherche
  Google de Gemini est payante) : la tâche planifiée fait les recherches et leur envoie les
  résultats. `GEMINI_RECHERCHE=oui` active la recherche Google avec une clé payante.
- Modèle : `AGENTS_MODEL` (par défaut `gemini-3.7-flash` avec Gemini, `claude-opus-5-5` avec
  Claude). Effort (Claude seulement) : `AGENTS_EFFORT`, par défaut `medium`.
- Avec Claude, si une requête est refusée par les filtres de sécurité, l'API bascule automatiquement sur un
  autre modèle Claude (repli côté serveur, activé dans `agents.py`).
