"""Échantillonner une fonction sur un domaine borné."""
import math
import pandas as pd
import gradio as gr
from formation.presentation import lancer


def echantillonner(amplitude: float | None, points: int | None) -> pd.DataFrame:
    if amplitude is None or points is None or not math.isfinite(amplitude) or not 0 <= amplitude <= 5 or not 3 <= points <= 101:
        raise ValueError("Échantillonnage hors limites.")
    # Inclure les deux extrémités, donc diviser par le nombre d’intervalles.
    x = [-math.pi + 2 * math.pi * i / (points - 1) for i in range(points)]
    return pd.DataFrame({"x": x, "y": [amplitude * math.sin(t) for t in x]})


def creer():
    with gr.Blocks(title="Échantillonner un sinus", analytics_enabled=False) as app:
        gr.Markdown("# Échantillonner un sinus")
        amplitude = gr.Number(value=1, label="Amplitude")
        points = gr.Number(value=21, precision=0, label="Points")
        bouton = gr.Button("Tracer", variant="primary")
        graphe = gr.LinePlot(x="x", y="y", label="Sinus échantillonné", x_title="Angle (rad)", y_title="Valeur")
        bilan = gr.Textbox(label="Bilan numérique", interactive=False)

        def tracer(a, n):
            try:
                donnees = echantillonner(a, n)
            except ValueError as erreur:
                return None, str(erreur)
            maximum = donnees["y"].abs().max()
            return donnees, f"{len(donnees)} points, maximum absolu observé : {maximum:.3f}."

        bouton.click(tracer, [amplitude, points], [graphe, bilan])
    return app


if __name__ == "__main__":
    lancer(creer())
