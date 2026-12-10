"""AgentOS de Fabrice : mini agents LinkedIn et Estunn Digit, en API REST et en serveur MCP.

En local :      python app.py        (http://localhost:7777, MCP sur /mcp)
En production : définir AGENTOS_URL, MCP_CONNECT_SECRET, OS_SECURITY_KEY et
                DATABASE_URL (voir README.md), puis ajouter https://<domaine>/mcp
                comme connecteur personnalisé dans claude.ai.
"""

import os

from agno.db.postgres import PostgresDb
from agno.db.sqlite import SqliteDb
from agno.os import AgentOS, AgentOSBuiltinAuth, MCPConfig

from agents import construire_agents

INSTRUCTIONS_MCP = """\
Mini agents de Fabrice. Appelle run_agent avec l'un de ces agent_id.

Projet LinkedIn (personal branding de Fabrice) :
- linkedin-veille : sujets et formats LinkedIn de la semaine, avec sources.
- linkedin-analyste : décisions à partir des statistiques LinkedIn fournies.
- linkedin-redacteur : les 3 posts de la semaine (mardi, mercredi, jeudi 8 h) et une
  amélioration du profil.
- linkedin-createur : brief visuel de chaque post.

Page Facebook Estunn Digit :
- analyste-stats : bilan de la semaine à partir des statistiques Facebook fournies.
- redacteur-calendrier : calendrier de la semaine et légendes finales.
- createur-visuels-voix : briefs visuels et scripts de voix off.
- veille-tendances : tendances de la semaine, avec sources.
Mets dans le message toutes les données utiles (statistiques, lignes du calendrier,
décisions, profil) : les agents n'ont pas accès à LinkedIn, Windsor.ai, vidIQ ni au
calendrier.
Passe toujours le même session_id pour un agent (par exemple « hebdo-linkedin-analyste »)
pour qu'il se souvienne des semaines précédentes.
"""


def creer_db():
    """Postgres en production (DATABASE_URL), SQLite en local."""
    url = os.getenv("DATABASE_URL")
    if not url:
        return SqliteDb(id="estunn-db", db_file="tmp/estunn_agentos.db")
    for prefixe in ("postgres://", "postgresql://"):
        if url.startswith(prefixe):
            url = "postgresql+psycopg://" + url[len(prefixe) :]
            break
    return PostgresDb(id="estunn-db", db_url=url)


def creer_auth_mcp():
    """OAuth intégré pour le connecteur claude.ai, seulement quand l'adresse publique est connue."""
    if not os.getenv("AGENTOS_URL"):
        return None
    if not os.getenv("MCP_CONNECT_SECRET"):
        raise RuntimeError("AGENTOS_URL est défini : définis aussi MCP_CONNECT_SECRET.")
    if not os.getenv("OS_SECURITY_KEY"):
        raise RuntimeError(
            "AGENTOS_URL est défini : définis aussi OS_SECURITY_KEY, sinon l'API REST "
            "serait ouverte à tous sur Internet."
        )
    return AgentOSBuiltinAuth.from_env()


def creer_autorisation():
    """Limite l'accès MCP aux e-mails listés dans OWNER_EMAILS (séparés par des virgules)."""
    emails = {e.strip().lower() for e in os.getenv("OWNER_EMAILS", "").split(",") if e.strip()}
    if not emails:
        return None
    return lambda user_id: bool(user_id) and user_id.lower() in emails


db = creer_db()

agent_os = AgentOS(
    id="estunn-digit-os",
    name="Fabrice AgentOS",
    description="Mini agents IA de Fabrice (LinkedIn et Estunn Digit) pour les tâches planifiées.",
    agents=construire_agents(db),
    db=db,
    mcp=MCPConfig(
        default_tools=True,
        name="Fabrice AgentOS",
        instructions=INSTRUCTIONS_MCP,
        authorize=creer_autorisation(),
    ),
    mcp_auth=creer_auth_mcp(),
)

app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="app:app", host="0.0.0.0", port=int(os.getenv("PORT", "7777")))
