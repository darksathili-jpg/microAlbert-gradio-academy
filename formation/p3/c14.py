"""Streaming local borné et annulation de la tâche Gradio."""
from collections.abc import Iterator
from time import sleep

import gradio as gr
from formation.presentation import lancer


def produire(texte: str | None, delai: float = 0.18) -> Iterator[str]:
    texte = texte or ""
    morceaux = texte.split()
    if not 1 <= len(morceaux) <= 20 or len(texte) > 400:
        yield "Saisissez entre 1 et 20 mots, sur 400 caractères au plus."
        return
    cumul = []
    for mot in morceaux:
        cumul.append(mot)
        yield " ".join(cumul)
        sleep(delai)


def creer():
    with gr.Blocks(title="Streaming avec un générateur", analytics_enabled=False) as app:
        gr.Markdown("# Streaming avec un générateur\nSimulation Python de fragments, sans LLM.")
        texte = gr.Textbox(label="Suite de mots")
        demarrer = gr.Button("Démarrer le flux", variant="primary")
        arreter = gr.Button("Interrompre")
        resultat = gr.Textbox(label="Texte reçu", interactive=False)
        flux = demarrer.click(produire, texte, resultat, concurrency_limit=1, trigger_mode="multiple")
        arreter.click(fn=None, cancels=[flux], queue=False)
    return app.queue(max_size=4)


if __name__ == "__main__":
    lancer(creer())
