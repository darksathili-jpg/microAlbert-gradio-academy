"""Laboratoire 3 : une fonction avec deux entrées et trois sorties."""
import gradio as gr

from formation.presentation import lancer

from .calcul import resumer


def creer_interface() -> gr.Interface:
    return gr.Interface(
        fn=resumer,
        inputs=[
            gr.Textbox(label="Nombres séparés par des espaces"),
            gr.Radio(["Moyenne", "Médiane"], value="Moyenne", label="Mesure"),
        ],
        outputs=[
            gr.Number(label="Effectif", precision=0),
            gr.Number(label="Valeur de la mesure"),
            gr.Textbox(label="État"),
        ],
        title="Statistiques d’une liste",
        submit_btn="Calculer",
        clear_btn="Effacer",
        analytics_enabled=False,
        flagging_mode="never",
    )


if __name__ == "__main__":
    lancer(creer_interface())
