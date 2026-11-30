"""Exemple minimal Gradio du chapitre 1."""
import gradio as gr

from formation.presentation import lancer

from .carre import calculer_carre


def creer_interface() -> gr.Interface:
    return gr.Interface(
        fn=calculer_carre,
        inputs=gr.Textbox(label="Nombre"),
        outputs=gr.Textbox(label="Résultat"),
        title="Le carré d’un nombre",
        description="Saisissez un nombre, puis sélectionnez Calculer.",
        submit_btn="Calculer",
        clear_btn="Effacer",
        analytics_enabled=False,
        flagging_mode="never",
    )


if __name__ == "__main__":
    lancer(creer_interface())
