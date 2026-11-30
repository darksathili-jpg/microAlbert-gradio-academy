import os
import socket
import subprocess
import sys
import time
from contextlib import contextmanager
from urllib.error import URLError
from urllib.request import urlopen

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def navigateur():
    with sync_playwright() as pilote:
        executable = os.environ.get("CHROMIUM_EXECUTABLE") or None
        browser = pilote.chromium.launch(executable_path=executable)
        try:
            yield browser
        finally:
            browser.close()


@pytest.fixture
def serveur(tmp_path):
    @contextmanager
    def lancer(module):
        with socket.socket() as reserve:
            reserve.bind(("127.0.0.1", 0))
            port = reserve.getsockname()[1]
        url = f"http://127.0.0.1:{port}"
        environnement = dict(os.environ, GRADIO_SERVER_PORT=str(port),
                             GRADIO_ANALYTICS_ENABLED="False", GRADIO_SHARE="False",
                             PYTHONIOENCODING="utf-8")
        journal = tmp_path / "serveur.log"
        with journal.open("w+", encoding="utf-8") as sortie:
            processus = subprocess.Popen(
                [sys.executable, "-u", "-m", module],
                env=environnement,
                stdout=sortie,
                stderr=subprocess.STDOUT,
            )
            try:
                limite = time.monotonic() + 30
                while time.monotonic() < limite and processus.poll() is None:
                    try:
                        with urlopen(url + "/config", timeout=1) as reponse:
                            assert reponse.status == 200
                        break
                    except (URLError, TimeoutError):
                        time.sleep(0.1)
                else:
                    sortie.seek(0)
                    pytest.fail(sortie.read())
                yield url
            finally:
                if processus.poll() is None:
                    processus.terminate()
                    try:
                        processus.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        processus.kill()
                        processus.wait(timeout=5)
                with socket.socket() as controle:
                    assert controle.connect_ex(("127.0.0.1", port)) != 0

    return lancer
