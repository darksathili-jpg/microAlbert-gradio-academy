"""Laboratoire 2 : composant Number et validation."""
import gradio as gr

from formation.presentation import lancer

from .calcul import convertir


def creer_interface() -> gr.Interface:
    return gr.Interface(
        fn=convertir,
        inputs=gr.Number(value=None, label="Température (°C)"),
        outputs=[gr.Number(label="Température (°F)"), gr.Textbox(label="État")],
        title="Convertir des Celsius en Fahrenheit",
        submit_btn="Convertir",
        clear_btn="Effacer",
        analytics_enabled=False,
        flagging_mode="never",
    )


if __name__ == "__main__":
    lancer(creer_interface())
