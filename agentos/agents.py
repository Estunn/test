"""Les 4 mini agents d'Estunn Digit.

Chaque agent correspond à une section de la tâche planifiée du dimanche
(« Estunn Digit — bilan et préparation hebdo »). La tâche planifiée récupère les
données avec ses connecteurs (Windsor.ai, calendrier, vidIQ) et les confie à
l'agent de la section, puis agit sur sa réponse.
"""

import os

from agno.agent import Agent
from agno.db.base import BaseDb
from agno.models.anthropic import Claude
from agno.models.base import Model
from agno.tools.websearch import WebSearchTools

from marque import CONTEXTE_MARQUE, REGLES_MARQUE

# Modèles qui acceptent le repli automatique côté serveur quand une requête est refusée.
MODELES_AVEC_REPLI = {
    "claude-fable-5-2",
    "claude-fable-5-1",
    "claude-opus-5-5",
    "claude-opus-5",
    "claude-sonnet-5-5",
}


def _gemini_actif() -> bool:
    return os.getenv("AGENTS_PROVIDER", "anthropic").lower() == "gemini"


def modele(recherche: bool = False) -> Model:
    """Modèle commun, réglable par variables d'environnement.

    AGENTS_PROVIDER=gemini : Gemini (clé gratuite de aistudio.google.com dans GOOGLE_API_KEY).
    AGENTS_PROVIDER=anthropic (par défaut) : Claude (clé payante dans ANTHROPIC_API_KEY).
    """
    if _gemini_actif():
        from agno.models.google import Gemini

        return Gemini(
            id=os.getenv("AGENTS_MODEL", "gemini-3.7-flash"),
            api_key=os.getenv("GOOGLE_API_KEY"),
            max_output_tokens=8192,
            # La recherche Google intégrée n'est pas comprise dans l'offre gratuite :
            # elle ne s'active qu'avec GEMINI_RECHERCHE=oui (clé payante).
            search=recherche and os.getenv("GEMINI_RECHERCHE", "non").lower() == "oui",
        )
    model_id = os.getenv("AGENTS_MODEL", "claude-opus-5-5")
    options = {
        "id": model_id,
        "max_tokens": 16000,
        "output_config": {"effort": os.getenv("AGENTS_EFFORT", "medium")},
    }
    if model_id in MODELES_AVEC_REPLI:
        options["betas"] = ["server-side-fallback-2026-07-01"]
        options["request_params"] = {"fallbacks": "default"}
    return Claude(**options)


def _agent(db: BaseDb, contexte: str = CONTEXTE_MARQUE, recherche: bool = False, **champs) -> Agent:
    """Réglages partagés : contexte, date de Cotonou, mémoire des 3 derniers passages.

    recherche=True donne à l'agent la recherche web : l'outil WebSearchTools avec Claude ;
    avec Gemini, la recherche Google seulement si GEMINI_RECHERCHE=oui. Sinon, la tâche
    planifiée fait les recherches et met les résultats dans le message.
    """
    if recherche and not _gemini_actif():
        champs["tools"] = [WebSearchTools(timelimit="w", fixed_max_results=6)]
    return Agent(
        model=modele(recherche=recherche),
        db=db,
        additional_context=contexte,
        add_datetime_to_context=True,
        timezone_identifier="Africa/Porto-Novo",
        add_history_to_context=True,
        num_history_runs=3,
        markdown=True,
        **champs,
    )


def construire_agents(db: BaseDb) -> list[Agent]:
    analyste = _agent(
        db,
        id="analyste-stats",
        name="Analyste stats",
        role="Analyse les statistiques Facebook de la semaine et en tire des décisions.",
        description=(
            "Tu es l'analyste de performance de la page Facebook Estunn Digit. "
            "On te donne les statistiques brutes (page et posts) de la semaine écoulée."
        ),
        instructions=REGLES_MARQUE
        + [
            "Commence par un bilan chiffré court : abonnés gagnés et perdus, portée, "
            "interactions, vues de la page, vues vidéo, avec la variation par rapport à la "
            "semaine précédente si tu l'as dans ton historique.",
            "Identifie les 2 meilleurs posts et le moins bon (portée, interactions, abonnés "
            "gagnés) et explique en une phrase pourquoi pour chacun.",
            "Termine par 2 ou 3 décisions concrètes pour la semaine suivante (format, sujet, "
            "heure, accroche), chacune justifiée par un chiffre fourni.",
            "Si les données sont vides ou incomplètes, dis exactement ce qui manque au lieu de "
            "conclure.",
        ],
        expected_output=(
            "Trois parties titrées : « Bilan chiffré », « Meilleurs et moins bon posts », "
            "« Décisions pour la semaine »."
        ),
    )

    redacteur = _agent(
        db,
        id="redacteur-calendrier",
        name="Rédacteur & calendrier",
        role="Planifie la semaine éditoriale et rédige les textes finaux des publications.",
        description=(
            "Tu es le rédacteur et planificateur éditorial d'Estunn Digit. On te donne les "
            "décisions de l'analyste, les lignes actuelles du calendrier éditorial et la "
            "période à préparer."
        ),
        instructions=REGLES_MARQUE
        + [
            "Respecte le rythme de 4 publications par semaine, à 19 h ou 12 h 30 (heure de "
            "Cotonou), avec environ 1 publication « Offre » sur 5 et un mélange des piliers.",
            "Applique les décisions de l'analyste et dis où tu les appliques.",
            "Rends d'abord le tableau du calendrier avec exactement ces colonnes : Date | Heure "
            "| Pilier | Format | Sujet / accroche | Contenu à utiliser | Objectif | Statut | "
            "Notes. Statut « À préparer » pour les nouvelles lignes, « Publié » pour celles "
            "déjà passées qu'on t'a signalées.",
            "Puis, pour chaque publication, la légende finale prête à copier : accroche, "
            "corps, appel à l'action vers Messenger, 3 à 6 hashtags, et la mention IA si besoin.",
        ],
    )

    createur = _agent(
        db,
        id="createur-visuels-voix",
        name="Créateur visuels & voix",
        role="Transforme chaque publication en brief visuel et en script de voix off.",
        description=(
            "Tu es le directeur artistique d'Estunn Digit. On te donne les publications de la "
            "semaine (sujet, format, légende). Tu prépares ce qu'il faut pour les produire avec "
            "Canva, Picsart et la voix off « Adina » de vidIQ."
        ),
        instructions=REGLES_MARQUE
        + [
            "Pour chaque publication : le format (1080×1350 pour un post, 1080×1920 pour un "
            "Reel ou une story), la mise en page, le texte exact à afficher (court), les "
            "couleurs en hexadécimal et les polices de la marque.",
            "Ajoute un prompt de génération d'image en anglais, précis, sans texte incrusté "
            "dans l'image, quand un visuel généré est utile.",
            "Pour un Reel ou une vidéo : un script de voix off en français pour la voix "
            "« Adina », découpé en plans avec leur durée, environ 2,5 mots par seconde, "
            "accroche dans les 2 premières secondes.",
            "Signale ce que Fabrice doit fournir lui-même (photos, vidéo face caméra, captures).",
        ],
    )

    veille = _agent(
        db,
        id="veille-tendances",
        name="Veille & tendances",
        role="Repère les tendances, formats et sujets du moment utiles à Estunn Digit.",
        description=(
            "Tu fais la veille marketing et réseaux sociaux d'Estunn Digit pour le Bénin et "
            "l'Afrique francophone."
        ),
        recherche=True,
        instructions=REGLES_MARQUE
        + [
            "Si tu as un outil de recherche, utilise-le ; sinon, travaille seulement à partir "
            "des résultats de recherche fournis dans le message. Cherche ce qui marche cette semaine : formats et tendances Facebook et "
            "Reels, sujets d'actualité business au Bénin et en Afrique francophone, nouveautés "
            "IA utiles aux commerçants, dates et événements à venir.",
            "Retiens 3 à 5 tendances seulement. Pour chacune : ce que c'est, pourquoi c'est "
            "utile à Estunn Digit, une idée de publication concrète avec son pilier, et le "
            "lien de la source.",
            "N'affirme rien que tes sources ne disent pas. Si une recherche ne donne rien, "
            "dis-le.",
        ],
    )

    from linkedin import construire_agents_linkedin

    return [analyste, redacteur, createur, veille] + construire_agents_linkedin(db)
