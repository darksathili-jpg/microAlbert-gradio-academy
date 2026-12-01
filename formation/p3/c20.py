"""Assemblage : domaine testable, adaptateur Gradio et lanceur local."""
import gradio as gr
from formation.p3.bilan import resumer
from formation.presentation import lancer


def creer():
    with gr.Blocks(title="Mini-projet : tableau de mesures", analytics_enabled=False) as app:
        gr.Markdown("# Mini-projet : tableau de mesures\nRéalisez un bilan sur des données fictives.")
        donnees = gr.Textbox(label="Valeurs séparées par des espaces")
        mesure = gr.Radio(["Médiane", "Étendue"], value="Médiane", label="Mesure")
        bouton = gr.Button("Analyser", variant="primary")
        valeur = gr.Number(label="Mesure calculée", interactive=False)
        message = gr.Textbox(label="Bilan", interactive=False)
        bouton.click(resumer, [donnees, mesure], [valeur, message], concurrency_limit=1)
    return app.queue(max_size=4)


if __name__ == "__main__":
    lancer(creer())
