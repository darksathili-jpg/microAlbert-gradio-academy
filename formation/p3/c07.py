"""Compteur avec état propre à chaque session."""
import gradio as gr
from formation.presentation import lancer


def incrementer(compteur: int) -> tuple[int, str]:
    nouveau = min(compteur + 1, 10)
    return nouveau, str(nouveau)


def creer():
    with gr.Blocks(title="État et sessions", analytics_enabled=False) as app:
        gr.Markdown("# État et sessions")
        compteur = gr.State(0)
        affiche = gr.Textbox(value="0", label="Compteur", interactive=False)
        ajouter = gr.Button("Ajouter", variant="primary")
        reset = gr.Button("Réinitialiser")
        # On renvoie l’état et sa représentation visible comme deux sorties.
        ajouter.click(incrementer, compteur, [compteur, affiche], concurrency_limit=1, concurrency_id="compteur")
        reset.click(lambda: (0, "0"), [], [compteur, affiche], concurrency_id="compteur")
    return app


if __name__ == "__main__":
    lancer(creer())
