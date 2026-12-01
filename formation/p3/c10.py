"""Produire et segmenter une image RVB synthétique."""
import numpy as np
from PIL import Image
import gradio as gr
from formation.presentation import lancer


def segmenter(seuil: int | None) -> tuple[Image.Image, Image.Image, str]:
    if seuil is None or not 0 <= seuil <= 255:
        raise ValueError("Seuil hors limites.")
    pixels = np.zeros((64, 256, 3), dtype=np.uint8)
    pixels[:, :, 0] = np.arange(256, dtype=np.uint8)
    pixels[:, :, 1] = 50
    pixels[:, :, 2] = 150
    # Comparer la composante rouge, sans convertir en niveaux de gris.
    retenus = pixels[:, :, 0] >= seuil
    masque = np.where(retenus, 255, 0).astype(np.uint8)
    return Image.fromarray(pixels), Image.fromarray(masque), f"{int(retenus.sum())} pixels retenus."


def creer():
    with gr.Blocks(title="Un masque sur des pixels RVB", analytics_enabled=False) as app:
        gr.Markdown("# Un masque sur des pixels RVB")
        seuil = gr.Number(value=128, precision=0, label="Seuil rouge")
        bouton = gr.Button("Segmenter", variant="primary")
        source = gr.Image(format="png", label="Dégradé synthétique", interactive=False, buttons=[], alt_text="Dégradé synthétique du canal rouge.")
        masque = gr.Image(format="png", label="Masque binaire", interactive=False, buttons=[], alt_text="Masque : les pixels retenus sont blancs.")
        bilan = gr.Textbox(label="Nombre de pixels retenus", interactive=False)
        def analyser(valeur):
            try:
                return segmenter(valeur)
            except ValueError as erreur:
                return None, None, str(erreur)

        bouton.click(analyser, seuil, [source, masque, bilan])
    return app


if __name__ == "__main__":
    lancer(creer())
