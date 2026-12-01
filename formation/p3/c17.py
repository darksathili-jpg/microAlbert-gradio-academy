"""Entrées binaires locales : texte UTF-8, PNG et WAV PCM bornés."""
from io import BytesIO
import wave

import gradio as gr
from PIL import Image, UnidentifiedImageError
from formation.presentation import lancer

LIMITE = 100_000


def examiner(texte: bytes | None, image: bytes | None, audio: bytes | None) -> str:
    if any(donnee is None or not 1 <= len(donnee) <= LIMITE for donnee in (texte, image, audio)):
        return "Fournissez trois fichiers entre 1 et 100 000 octets."
    try:
        phrase = texte.decode("utf-8")
        with Image.open(BytesIO(image), formats=["PNG"]) as png:
            largeur, hauteur = png.size
            if not (1 <= largeur <= 512 and 1 <= hauteur <= 512):
                return "Dimensions PNG hors limites."
            png.verify()
        with wave.open(BytesIO(audio)) as wav:
            nb = wav.getnframes()
            frequence = wav.getframerate()
            if wav.getnchannels() != 1 or wav.getsampwidth() != 2 or not 8000 <= frequence <= 48000:
                return "Format requis : WAV PCM mono 16 bits, 8 à 48 kHz."
            if not 0 < nb <= 2 * frequence or len(wav.readframes(nb)) != 2 * nb:
                return "Durée WAV hors limites ou données tronquées."
    except (UnicodeError, UnidentifiedImageError, OSError, EOFError, SyntaxError,
            ValueError, wave.Error, Image.DecompressionBombError):
        return "Contenu invalide. Formats attendus : UTF-8, PNG et WAV PCM."
    return f"{len(phrase)} caractères | {largeur} × {hauteur} px | {nb / frequence:.3f} s"


def exemple() -> tuple[bytes, bytes, bytes]:
    png, wav = BytesIO(), BytesIO()
    Image.new("RGB", (16, 8), "gold").save(png, format="PNG")
    with wave.open(wav, "wb") as sortie:
        sortie.setparams((1, 2, 8000, 0, "NONE", "sans compression"))
        sortie.writeframes(b"\x00\x00" * 800)
    return b"Bonjour", png.getvalue(), wav.getvalue()


def creer():
    with gr.Blocks(title="Fichiers texte, image et audio", analytics_enabled=False, delete_cache=(60, 300)) as app:
        gr.Markdown("# Fichiers texte, image et audio\nUtilisez uniquement des données fictives.")
        texte = gr.File(label="Texte UTF-8 fictif", file_types=[".txt"], type="binary", elem_id="fichier-texte")
        image = gr.File(label="Image PNG fictive", file_types=[".png"], type="binary", elem_id="fichier-image")
        audio = gr.File(label="Audio WAV fictif", file_types=[".wav"], type="binary", elem_id="fichier-audio")
        fournir = gr.Button("Analyser les fichiers")
        synthetique = gr.Button("Analyser les exemples synthétiques", variant="primary")
        resultat = gr.Textbox(label="Bilan", interactive=False)
        fournir.click(examiner, [texte, image, audio], resultat)
        synthetique.click(lambda: examiner(*exemple()), [], resultat)
    return app


if __name__ == "__main__":
    lancer(creer(), max_file_size="100kb")
