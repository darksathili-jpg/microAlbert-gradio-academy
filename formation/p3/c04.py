"""Deux actions indépendantes dans un même graphe Blocks."""
import math
import gradio as gr
from formation.presentation import lancer


def transformer(nombre: float | None, operation: str) -> str:
    if nombre is None or not math.isfinite(nombre) or abs(nombre) > 10000:
        return "Saisissez un nombre fini entre −10 000 et 10 000."
    if operation == "double":
        return f"{2 * nombre:g}"
    if operation == "carre":
        return f"{nombre ** 2:g}"
    raise ValueError("Opération inconnue.")


def creer():
    with gr.Blocks(title="Deux actions dans Blocks", analytics_enabled=False) as app:
        gr.Markdown("# Deux actions dans Blocks")
        nombre = gr.Number(label="Nombre")
        double = gr.Button("Doubler", variant="primary")
        carre = gr.Button("Mettre au carré")
        resultat = gr.Textbox(label="Résultat", interactive=False)
        # Chaque clic référence le même composant de sortie.
        double.click(lambda x: transformer(x, "double"), nombre, resultat)
        carre.click(lambda x: transformer(x, "carre"), nombre, resultat)
    return app


if __name__ == "__main__":
    lancer(creer())
