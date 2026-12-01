"""Variables de thème et CSS localisé par identifiant explicite."""
import gradio as gr
from formation.presentation import lancer

STYLE = """
#panneau-microalbert {
  border: 2px solid var(--body-text-color);
  border-radius: 0.65rem;
  padding: clamp(0.7rem, 3vw, 1.4rem);
}
"""


def creer():
    with gr.Blocks(title="Thème et CSS", analytics_enabled=False) as app:
        gr.Markdown("# Thème et CSS")
        with gr.Column(elem_id="panneau-microalbert"):
            gr.Markdown("Le contour suit la couleur du texte du thème.")
            bouton = gr.Button("Vérifier le panneau", variant="primary")
            etat = gr.Textbox(label="État du panneau", interactive=False)
            bouton.click(lambda: "Panneau accessible au clavier.", [], etat)
    return app


if __name__ == "__main__":
    lancer(creer(), css=STYLE)
