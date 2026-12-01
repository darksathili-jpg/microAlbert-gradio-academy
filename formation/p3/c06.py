"""Composition responsive : onglets, lignes et colonnes."""
import gradio as gr
from formation.presentation import lancer


CSS = """
#onglets-conversion button[role="tab"][aria-selected="true"] {
  color: var(--body-text-color);
  background: var(--body-background-fill);
}
"""


def convertir(minutes: float | None) -> str:
    if minutes is None or not 0 <= minutes <= 1440:
        return "Saisissez une durée entre 0 et 1440 minutes."
    return f"{minutes / 60:g} h"


def creer():
    with gr.Blocks(title="Mise en page et navigation", analytics_enabled=False) as app:
        gr.Markdown("# Mise en page et navigation")
        with gr.Tabs(elem_id="onglets-conversion"):
            with gr.Tab("Convertir"):
                # Les colonnes se replient quand l’espace disponible manque.
                with gr.Row():
                    with gr.Column(scale=2, min_width=180):
                        duree = gr.Number(label="Minutes")
                        bouton = gr.Button("Convertir", variant="primary")
                    with gr.Column(scale=1, min_width=160):
                        resultat = gr.Textbox(label="Durée en heures", interactive=False)
                bouton.click(convertir, duree, resultat)
            with gr.Tab("Méthode"):
                gr.Markdown("Divisez par 60. Par exemple, 90 minutes donnent 1,5 heure.")
    return app


if __name__ == "__main__":
    lancer(creer(), css=CSS)
