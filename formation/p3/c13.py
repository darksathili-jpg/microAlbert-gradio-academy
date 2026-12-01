"""Historique par session, avec réponse déterministe."""
import gradio as gr
from formation.presentation import lancer


def repondre(texte: str | None, historique: list[dict] | None) -> tuple[list[dict], str]:
    texte = (texte or "").strip()
    if historique is None:
        historique = []
    if not 1 <= len(texte) <= 240:
        return historique, "Saisissez entre 1 et 240 caractères."
    tour = [
        {"role": "user", "content": texte},
        {"role": "assistant", "content": "Simulateur : compte les caractères. Total = " + str(len(texte))},
    ]
    return (historique + tour)[-12:], "Échange ajouté."


def creer():
    with gr.Blocks(title="Historique de conversation", analytics_enabled=False) as app:
        gr.Markdown("# Historique de conversation\nSimulation Python, sans LLM.")
        historique = gr.Chatbot(label="Conversation", render_markdown=False, buttons=[])
        texte = gr.Textbox(label="Message")
        envoyer = gr.Button("Ajouter le message", variant="primary")
        reset = gr.Button("Effacer la conversation")
        etat = gr.Textbox(label="État", interactive=False)
        envoyer.click(repondre, [texte, historique], [historique, etat], concurrency_id="conversation")
        reset.click(lambda: ([], "Historique effacé."), [], [historique, etat], concurrency_id="conversation")
    return app


if __name__ == "__main__":
    lancer(creer())
