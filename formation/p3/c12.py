"""Albert : protocole réel, transport fictif par défaut."""
import os
from collections.abc import Callable

import gradio as gr
import httpx
from formation.presentation import lancer

ORIGINE = "https://albert.api.etalab.gouv.fr"
MODELE_FICTIF = "exercice-fictif"


def transport_fictif(requete: httpx.Request) -> httpx.Response:
    if requete.method == "GET" and requete.url.path == "/v1/models":
        return httpx.Response(200, json={"data": [{"id": MODELE_FICTIF, "type": "text-generation"}]})
    if requete.method != "POST" or requete.url.path != "/v1/chat/completions":
        return httpx.Response(404, json={"error": "Route fictive inconnue."})
    return httpx.Response(200, json={
        "model": MODELE_FICTIF,
        "choices": [{"message": {"content": "Réponse déterministe. Aucun modèle distant appelé."}}],
    })


def modele_disponible(client: httpx.Client, modele: str) -> str:
    reponse = client.get("/v1/models")
    reponse.raise_for_status()
    catalogue = reponse.json()["data"]
    if not any(item["id"] == modele and item["type"] == "text-generation" for item in catalogue):
        raise ValueError("Le modèle configuré est absent du catalogue texte.")
    return modele


def envoyer(client: httpx.Client, modele: str, question: str | None) -> tuple[str, str]:
    texte = (question or "").strip()
    if not 1 <= len(texte) <= 500:
        return "Saisissez entre 1 et 500 caractères.", "Aucun appel"
    try:
        reponse = client.post("/v1/chat/completions", json={
            "model": modele, "messages": [{"role": "user", "content": texte}],
            "stream": False, "max_tokens": 128,
        })
        reponse.raise_for_status()
        contenu = reponse.json()
        resultat = contenu["choices"][0]["message"]["content"]
        identifiant = contenu["model"]
        if not isinstance(resultat, str) or not isinstance(identifiant, str):
            raise ValueError
        return resultat, identifiant
    except httpx.TimeoutException:
        return "Délai dépassé.", "Modèle renvoyé indisponible"
    except httpx.HTTPStatusError as erreur:
        statut = erreur.response.status_code
        message = {
            401: "Authentification refusée.",
            403: "Accès au modèle refusé.",
            429: "Quota ou débit dépassé.",
        }.get(statut, f"Le service a répondu HTTP {statut}.")
        return message, "Modèle renvoyé indisponible"
    except httpx.RequestError:
        return "Connexion impossible.", "Modèle renvoyé indisponible"
    except (ValueError, KeyError, TypeError, IndexError):
        return "Réponse inattendue.", "Modèle renvoyé indisponible"


def creer(inferer: Callable[[str], tuple[str, str]], modele: str, reel: bool):
    with gr.Blocks(title="Albert API", analytics_enabled=False) as app:
        gr.Markdown("# Albert API")
        gr.Markdown("Appel Albert réel. Utilisez des exemples fictifs." if reel else
                    "Mode fictif : structure du protocole Albert, sans accès distant.")
        gr.Textbox(label="Modèle sélectionné", value=modele, interactive=False)
        question = gr.Textbox(label="Question fictive", max_lines=5)
        bouton = gr.Button("Envoyer", variant="primary")
        resultat = gr.Textbox(label="Réponse", interactive=False)
        modele_reponse = gr.Textbox(label="Modèle renvoyé par l’API", interactive=False)
        bouton.click(inferer, question, [resultat, modele_reponse])
    return app


if __name__ == "__main__":
    reel = os.environ.get("ACADEMY_ALBERT_REAL") == "1"
    if reel:
        cle = os.environ.get("ALBERT_API_KEY")
        modele = os.environ.get("ALBERT_MODEL")
        if not cle or not modele:
            raise SystemExit("Configurez ALBERT_API_KEY et ALBERT_MODEL sur la machine locale.")
        options = {"headers": {"Authorization": f"Bearer {cle}"}}
    else:
        modele = MODELE_FICTIF
        options = {"transport": httpx.MockTransport(transport_fictif)}
    with httpx.Client(base_url=ORIGINE, timeout=8, **options) as client:
        try:
            modele_disponible(client, modele)
        except (httpx.HTTPError, ValueError, KeyError, TypeError):
            raise SystemExit("Impossible de vérifier le modèle texte dans le catalogue Albert.") from None
        lancer(creer(lambda texte: envoyer(client, modele, texte), modele, reel))
