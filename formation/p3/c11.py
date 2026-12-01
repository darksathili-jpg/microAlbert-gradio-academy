"""Client HTTP borné et serveur d’exercice en boucle locale."""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from threading import Thread

import gradio as gr
import httpx
from formation.presentation import lancer

REPERTOIRE = {"Brest": 14, "Lille": 12}
SCENARIOS = {"Normal": "ok", "Indisponible": "503", "Contenu invalide": "invalide"}


def lire_temperature(client: httpx.Client, ville: str, scenario: str) -> str:
    if ville not in REPERTOIRE or scenario not in SCENARIOS:
        return "Choix inconnu."
    try:
        reponse = client.get("/temperature", params={"ville": ville, "scenario": SCENARIOS[scenario]})
        reponse.raise_for_status()
        resultat = reponse.json()
    except httpx.TimeoutException:
        return "Délai dépassé."
    except httpx.HTTPStatusError as erreur:
        return f"Service indisponible (HTTP {erreur.response.status_code})."
    except httpx.RequestError:
        return "Connexion impossible."
    except ValueError:
        return "Réponse JSON invalide."
    temperature = resultat.get("temperature") if isinstance(resultat, dict) else None
    if type(temperature) is not int:
        return "Structure JSON invalide."
    return f"{ville} : {temperature} °C (donnée fictive)."


class MeteoFictive(BaseHTTPRequestHandler):
    def do_GET(self):
        from urllib.parse import parse_qs, urlsplit

        route = urlsplit(self.path)
        params = parse_qs(route.query)
        ville = params.get("ville", [""])[0]
        cas = params.get("scenario", [""])[0]
        if route.path != "/temperature" or ville not in REPERTOIRE:
            statut, corps = 404, b"{}"
        elif cas == "503":
            statut, corps = 503, b"{}"
        elif cas == "invalide":
            statut, corps = 200, b"?"
        else:
            statut, corps = 200, json.dumps({"temperature": REPERTOIRE[ville]}).encode()
        self.send_response(statut)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def log_message(self, format, *args):
        return


@contextmanager
def service_fictif():
    with ThreadingHTTPServer(("127.0.0.1", 0), MeteoFictive) as service:
        fil = Thread(target=service.serve_forever, daemon=True)
        fil.start()
        try:
            yield f"http://127.0.0.1:{service.server_port}"
        finally:
            service.shutdown()
            fil.join()


def creer(client: httpx.Client):
    with gr.Blocks(title="Client REST et réponses invalides", analytics_enabled=False) as app:
        gr.Markdown("# Client REST et réponses invalides\nService météo fictif sur cette machine.")
        ville = gr.Dropdown(list(REPERTOIRE), value="Brest", label="Ville")
        scenario = gr.Dropdown(list(SCENARIOS), value="Normal", label="Scénario")
        bouton = gr.Button("Interroger le service", variant="primary")
        resultat = gr.Textbox(label="Réponse", interactive=False)
        bouton.click(lambda v, s: lire_temperature(client, v, s), [ville, scenario], resultat)
    return app


if __name__ == "__main__":
    with service_fictif() as adresse, httpx.Client(base_url=adresse, timeout=1, trust_env=False) as client:
        lancer(creer(client))
