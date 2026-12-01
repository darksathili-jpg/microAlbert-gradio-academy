"""Changement de valeur et enchaînement conditionnel."""
import math
import gradio as gr
from formation.presentation import lancer


def verifier(nombre: float | None) -> float:
    if nombre is None or not math.isfinite(nombre) or not 0 <= nombre <= 100:
        raise gr.Error("Saisissez une valeur entre 0 et 100.", visible=False, print_exception=False)
    return nombre


def calculer(nombre: float) -> str:
    return f"{2 * nombre:g}"


def creer():
    with gr.Blocks(title="Événements et dépendances", analytics_enabled=False) as app:
        gr.Markdown("# Événements et dépendances")
        nombre = gr.Number(label="Valeur")
        indication = gr.Textbox(label="Brouillon", interactive=False)
        bouton = gr.Button("Valider et calculer", variant="primary")
        valeur_validee = gr.State()
        etat = gr.Textbox(label="Validation", interactive=False)
        sortie = gr.Textbox(label="Dernier calcul réussi", interactive=False)
        # input réagit aux interventions de l’utilisateur, sans lancer le calcul.
        nombre.input(lambda x: "Brouillon modifié", nombre, indication, queue=False)
        validation = bouton.click(verifier, nombre, valeur_validee)
        validation.success(calculer, valeur_validee, sortie)
        validation.success(lambda: "Valeur acceptée.", [], etat)
        validation.failure(lambda: "Saisissez une valeur entre 0 et 100.", [], etat)
    return app


if __name__ == "__main__":
    lancer(creer())
