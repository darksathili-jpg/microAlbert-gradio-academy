"""Machine à états pédagogique avec indices gradués."""
import gradio as gr
from formation.presentation import lancer

INDICES = (
    "Cherchez d’abord le nombre d’intervalles entre cinq points.",
    "Il y a quatre intervalles. Divisez la longueur 8 par ce nombre.",
    "Le pas est 2, car 8 / 4 = 2.",
)


def etape(reponse: str | None, niveau: int, fini: bool) -> tuple[int, bool, str]:
    if fini:
        return niveau, fini, "Activité terminée. Recommencez pour un nouvel essai."
    texte = (reponse or "").strip()
    if texte in {"2", "2.0", "2,0"}:
        return niveau, True, "Exact. Il y a quatre intervalles et chacun mesure 2."
    if not texte or len(texte) > 100:
        return niveau, fini, "Saisissez une réponse courte avant de demander un indice."
    nouvel_etat = niveau + 1
    return nouvel_etat, nouvel_etat == len(INDICES), INDICES[niveau]


def creer():
    with gr.Blocks(title="Tuteur à indices gradués", analytics_enabled=False) as app:
        gr.Markdown("# Tuteur à indices gradués\nCinq points également espacés couvrent un segment de longueur 8. Quel est le pas ?\n\nRègles pédagogiques déterministes, sans LLM.")
        niveau = gr.State(0)
        fini = gr.State(False)
        saisie = gr.Textbox(label="Votre réponse")
        bouton = gr.Button("Proposer", variant="primary")
        reset = gr.Button("Recommencer")
        aide = gr.Textbox(label="Retour pédagogique", interactive=False)
        bouton.click(etape, [saisie, niveau, fini], [niveau, fini, aide], concurrency_id="tutorat")
        reset.click(lambda: (0, False, "", ""), [], [niveau, fini, aide, saisie], concurrency_id="tutorat")
    return app


if __name__ == "__main__":
    lancer(creer())
