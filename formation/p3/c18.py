"""File bornée et limite commune à deux opérations."""
import math
from threading import Lock
from time import sleep

import gradio as gr
from formation.presentation import lancer


def creer():
    actifs = 0
    verrou = Lock()

    def calculer(valeur, operation):
        nonlocal actifs
        if valeur is None or not math.isfinite(valeur) or not abs(valeur) <= 100:
            return "Nombre hors limites."
        with verrou:
            actifs += 1
            concurrents = actifs
        try:
            sleep(0.35)
            resultat = valeur * 2 if operation == "double" else valeur ** 2
            return f"{resultat:g} | tâches actives à l’entrée : {concurrents}"
        finally:
            with verrou:
                actifs -= 1

    with gr.Blocks(title="File et concurrence", analytics_enabled=False) as app:
        gr.Markdown("# File et concurrence\nLes deux actions partagent un travailleur logique.")
        nombre = gr.Number(label="Valeur")
        double = gr.Button("Double", variant="primary")
        carre = gr.Button("Carré")
        resultat = gr.Textbox(label="Résultat et concurrence", interactive=False)
        # Limite commune aux deux dépendances, dans le processus serveur.
        double.click(lambda v: calculer(v, "double"), nombre, resultat,
                     concurrency_limit=1, concurrency_id="calcul")
        carre.click(lambda v: calculer(v, "carre"), nombre, resultat,
                    concurrency_limit=1, concurrency_id="calcul")
    return app.queue(max_size=3)


if __name__ == "__main__":
    lancer(creer())
