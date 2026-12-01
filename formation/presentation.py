"""Présentation commune des laboratoires locaux."""
import gradio as gr


def lancer(interface: gr.Blocks, **options) -> None:
    theme = gr.themes.Base(font="system-ui", font_mono="monospace").set(
        button_primary_background_fill="#ffd447",
        button_primary_background_fill_dark="#ffd447",
        button_primary_background_fill_hover="#ffdf73",
        button_primary_background_fill_hover_dark="#ffdf73",
        button_primary_text_color="#17243a",
        button_primary_text_color_dark="#17243a",
        button_primary_text_color_hover="#17243a",
        button_primary_text_color_hover_dark="#17243a",
    )
    interface.launch(
        server_name="127.0.0.1",
        share=False,
        footer_links=[],
        run_history=False,
        **({"theme": theme} | options),
    )
