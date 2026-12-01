"""Validation côté serveur avant calcul et sortie textuelle."""
import gradio as gr
from formation.presentation import lancer

UNITES = {"m": 1.0, "cm": 0.01, "mm": 0.001}


def convertir(longueur: float | None, unite: str) -> str:
    facteur = UNITES.get(unite) if isinstance(unite, str) else None
    if facteur is None:
        return "Unité hors catalogue."
    if type(longueur) not in (int, float) or not 0 <= longueur <= 100_000:
        return "Longueur hors limites."
    return f"{longueur * facteur:g} m"


def creer():
    with gr.Blocks(title="Validation côté serveur", analytics_enabled=False) as app:
        gr.Markdown("# Validation côté serveur\nLe formulaire et le calcul vérifient le même contrat.")
        longueur = gr.Number(label="Longueur")
        unite = gr.Dropdown(list(UNITES), value="cm", label="Unité")
        bouton = gr.Button("Convertir", variant="primary")
        resultat = gr.Textbox(label="Longueur en mètres", interactive=False)
        bouton.click(convertir, [longueur, unite], resultat)
    return app


if __name__ == "__main__":
    lancer(creer())
