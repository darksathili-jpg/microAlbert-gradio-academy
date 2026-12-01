"""Adaptateurs locaux : simulation légère et Ollama facultatif."""
import os
import re
from collections.abc import Callable

import gradio as gr
import httpx
from formation.presentation import lancer

FICHES = {
    "interface": "Interface relie une fonction à des composants d’entrée et de sortie.",
    "queue": "La file borne le nombre de tâches en attente.",
    "state": "State conserve une valeur par session côté serveur.",
}


def simulation(texte: str) -> str:
    mots = set(re.findall(r"\w+", texte.lower()))
    for terme, fiche in FICHES.items():
        if terme in mots:
            return fiche
    return "Aucune fiche correspondante dans la simulation locale."


def appeler_ollama(client: httpx.Client, modele: str, texte: str) -> str:
    try:
        reponse = client.post("/api/chat", json={
            "model": modele, "messages": [{"role": "user", "content": texte}],
            "stream": False, "options": {"num_ctx": 1024, "num_predict": 128}, "keep_alive": "0",
        })
        reponse.raise_for_status()
        message = reponse.json()["message"]["content"]
        return message if isinstance(message, str) else "Réponse locale inattendue."
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        return "Ollama indisponible ou modèle local absent."


def produire(adaptateur: Callable[[str], str], texte: str | None) -> str:
    texte = (texte or "").strip()
    if not 1 <= len(texte) <= 500:
        return "Saisissez entre 1 et 500 caractères."
    return adaptateur(texte)


def creer(adaptateur: Callable[[str], str], modele: str):
    with gr.Blocks(title="Adaptateurs pour modèles locaux", analytics_enabled=False) as app:
        gr.Markdown("# Adaptateurs pour modèles locaux")
        gr.Textbox(label="Adaptateur sélectionné", value=modele, interactive=False)
        texte = gr.Textbox(label="Instruction locale")
        bouton = gr.Button("Exécuter", variant="primary")
        resultat = gr.Textbox(label="Résultat", interactive=False)
        bouton.click(lambda saisie: produire(adaptateur, saisie), texte, resultat, concurrency_limit=1)
    return app.queue(max_size=4)


if __name__ == "__main__":
    modele = os.environ.get("ACADEMY_OLLAMA_MODEL")
    if modele:
        with httpx.Client(base_url="http://127.0.0.1:11434", timeout=30, trust_env=False) as client:
            lancer(creer(lambda texte: appeler_ollama(client, modele, texte), f"Ollama : {modele}"))
    else:
        lancer(creer(simulation, "Simulation Python, sans modèle neuronal"))
