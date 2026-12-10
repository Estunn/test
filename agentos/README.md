# AgentOS Estunn Digit : 4 mini agents IA

Un serveur [AgentOS (Agno)](https://docs.agno.com/agent-os) avec 4 mini agents, un par section
de la tâche planifiée du dimanche « Estunn Digit — bilan et préparation hebdo ».

| Agent (`agent_id`) | Rôle | Section de la tâche du dimanche |
| --- | --- | --- |
| `veille-tendances` | Tendances de la semaine, avec sources (recherche web) | 0. Veille (nouvelle) |
| `analyste-stats` | Bilan chiffré, meilleurs et moins bons posts, décisions | 1. Audit et 2. Ajustement |
| `redacteur-calendrier` | Lignes du calendrier et légendes finales | 3. Calendrier et 4. Contenus (textes) |
| `createur-visuels-voix` | Briefs visuels, prompts d'image, scripts de voix off « Adina » | 4. Contenus (visuels et voix) |

## Comment ça marche

```
Tâche planifiée du dimanche (Claude)
 ├─ récupère les données : Windsor.ai, calendrier (Claude Docs), vidIQ
 ├─ appelle chaque mini agent via le connecteur « Estunn Digit AgentOS » (MCP)
 │     └─ AgentOS (ton serveur) ─ agents Agno ─ API Claude
 └─ agit sur leurs réponses : met à jour le calendrier, crée visuels, voix et brouillons
```

- Les agents **n'ont pas accès** à Windsor.ai, vidIQ ni au calendrier : la tâche planifiée leur
  envoie les données dans le message.
- Chaque agent se souvient de ses 3 derniers passages (même `session_id` chaque semaine), donc
  l'analyste compare avec les semaines précédentes.
- Les agents ne publient et ne programment rien.

## Ce qu'il te faut

1. **Une clé API Anthropic** : sur console.anthropic.com, rubrique API Keys. Elle est facturée à
   part de ton abonnement Claude. Avec Claude Opus 5.5 (4 $ par million de jetons en entrée,
   20 $ en sortie), compte environ 2 à 5 $ par mois pour 4 agents qui tournent une fois par
   semaine. C'est une estimation : surveille la page Usage de la console.
2. **Un hébergement public en HTTPS**. Les étapes ci-dessous utilisent
   [Railway](https://railway.com) (environ 5 $ par mois). Render, Fly.io ou un VPS marchent
   aussi avec le `Dockerfile`.

## Déploiement sur Railway

1. Sur Railway : **New Project → Deploy from GitHub repo**, choisis ce dépôt. Dans les réglages
   du service, mets **Root Directory** = `agentos` (Railway détecte le `Dockerfile`).
2. Dans le même projet : **New → Database → PostgreSQL**.
3. Dans le service : **Settings → Networking → Generate Domain**. Note l'adresse, par exemple
   `https://estunn-agentos.up.railway.app`.
4. Dans **Variables**, ajoute (modèle complet dans `.env.example`) :
   - `ANTHROPIC_API_KEY` : ta clé Anthropic.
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
2. Nom : `Estunn Digit AgentOS`. URL : `https://<ton-domaine>/mcp`. Laisse vides les champs
   facultatifs « OAuth Client ID » et « Client Secret ».
3. Sur la page de connexion qui s'ouvre : tape `MCP_CONNECT_SECRET` et ton e-mail (le même que
   dans `OWNER_EMAILS`).
4. Ajoute ce connecteur à la tâche planifiée du dimanche, puis remplace son prompt par celui de
   [`tache-dimanche.md`](tache-dimanche.md).

**Facultatif, os.agno.com** : pour discuter avec tes agents dans l'interface web d'Agno, ajoute
ton serveur sur [os.agno.com](https://os.agno.com) avec son adresse et `OS_SECURITY_KEY`.

## En local

```bash
cd agentos
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...
python app.py            # http://localhost:7777, MCP sur http://localhost:7777/mcp
```

En local, sans `AGENTOS_URL`, le point MCP n'accepte que les requêtes de la machine elle-même.

## Modifier les agents

- Marque, couleurs, règles communes : `marque.py`.
- Rôle et consignes de chaque agent : `agents.py`.
- Modèle et effort : variables `AGENTS_MODEL` (par défaut `claude-opus-5-5`) et `AGENTS_EFFORT`
  (`low`, `medium`, `high`, `xhigh`, `max` ; par défaut `medium`).
- Si une requête est refusée par les filtres de sécurité, l'API bascule automatiquement sur un
  autre modèle Claude (repli côté serveur, activé dans `agents.py`).
