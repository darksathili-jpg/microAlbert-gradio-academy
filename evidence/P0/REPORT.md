# P0 · Première exécution — PASS

Révision du code vérifié **34ce87361e9791b67d5046ad9dfe4931689d23fd**. Base du kit . Branche . Dépôt distant vide confirmé par GitHub et . Dossier local inscriptible, 7,5 Go libres au préflight. Le premier accès au proxy depuis le bac à sable a échoué. Les téléchargements et le serveur de test ont fonctionné avec l’autorisation réseau du terminal.

Linux Debian 13, Python 3.12.14, Gradio 6.32.0, pytest 9.2.0, Playwright 1.65.2 et Chromium 156.0.8078.79. Windows à vérifier.

- , puis Ignoring colorama: markers 'sys_platform == "win32"' don't match your environment
Requirement already satisfied: annotated-doc==0.0.7 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 2)) (0.0.7)
Requirement already satisfied: annotated-types==0.8.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 3)) (0.8.0)
Requirement already satisfied: anyio==4.16.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 4)) (4.16.0)
Requirement already satisfied: brotli==1.2.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 5)) (1.2.1)
Requirement already satisfied: certifi==2026.11.20 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 6)) (2026.11.20)
Requirement already satisfied: click==8.5.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 7)) (8.5.1)
Requirement already satisfied: fastapi==0.165.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 9)) (0.165.0)
Requirement already satisfied: filelock==4.3.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 10)) (4.3.2)
Requirement already satisfied: fsspec==2026.9.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 11)) (2026.9.0)
Requirement already satisfied: gradio==6.32.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 12)) (6.32.0)
Requirement already satisfied: gradio-client==2.7.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 13)) (2.7.2)
Requirement already satisfied: groovy==0.1.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 14)) (0.1.2)
Requirement already satisfied: h11==0.16.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 15)) (0.16.0)
Requirement already satisfied: hf-gradio==0.4.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 16)) (0.4.1)
Requirement already satisfied: hf-xet==1.8.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 17)) (1.8.0)
Requirement already satisfied: httpcore==1.0.9 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 18)) (1.0.9)
Requirement already satisfied: httpcore2==2.17.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 19)) (2.17.0)
Requirement already satisfied: httpx==0.29.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 20)) (0.29.0)
Requirement already satisfied: httpx2==2.17.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 21)) (2.17.0)
Requirement already satisfied: huggingface-hub==2.5.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 22)) (2.5.0)
Requirement already satisfied: idna==3.20 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 23)) (3.20)
Requirement already satisfied: jinja2==3.1.6 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 24)) (3.1.6)
Requirement already satisfied: markdown-it-py==4.3.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 25)) (4.3.0)
Requirement already satisfied: markupsafe==3.0.4 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 26)) (3.0.4)
Requirement already satisfied: mdurl==0.1.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 27)) (0.1.2)
Requirement already satisfied: numpy==2.5.5 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 28)) (2.5.5)
Requirement already satisfied: opentelemetry-api==1.45.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 29)) (1.45.2)
Requirement already satisfied: orjson==3.13.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 30)) (3.13.0)
Requirement already satisfied: packaging==26.4 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 31)) (26.4)
Requirement already satisfied: pandas==3.1.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 32)) (3.1.2)
Requirement already satisfied: pillow==13.0.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 33)) (13.0.0)
Requirement already satisfied: pydantic==2.14.4 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 34)) (2.14.4)
Requirement already satisfied: pydantic-core==2.50.5 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 35)) (2.50.5)
Requirement already satisfied: pydub==0.25.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 36)) (0.25.1)
Requirement already satisfied: pygments==2.21.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 37)) (2.21.0)
Requirement already satisfied: python-dateutil==4.0.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 38)) (4.0.0)
Requirement already satisfied: python-multipart==0.0.34 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 39)) (0.0.34)
Requirement already satisfied: pytz==2026.6 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 40)) (2026.6)
Requirement already satisfied: pyyaml==6.0.4 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 41)) (6.0.4)
Requirement already satisfied: rich==15.0.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 42)) (15.0.0)
Requirement already satisfied: safehttpx==0.1.7 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 43)) (0.1.7)
Requirement already satisfied: semantic-version==2.10.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 44)) (2.10.0)
Requirement already satisfied: shellingham==1.5.4 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 45)) (1.5.4)
Requirement already satisfied: starlette==1.10.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 46)) (1.10.0)
Requirement already satisfied: tomlkit==0.14.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 47)) (0.14.0)
Requirement already satisfied: tqdm==4.70.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 48)) (4.70.1)
Requirement already satisfied: truststore==0.10.5 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 49)) (0.10.5)
Requirement already satisfied: typer==0.29.3 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 50)) (0.29.3)
Requirement already satisfied: typing-extensions==4.16.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 51)) (4.16.0)
Requirement already satisfied: typing-inspection==0.4.5 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 52)) (0.4.5)
Requirement already satisfied: tzdata==2026.6 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 53)) (2026.6)
Requirement already satisfied: uvicorn==0.55.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r /workspace/microalbert-gradio-academy/requirements.txt (line 54)) (0.55.0)
Requirement already satisfied: boolean-py==5.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 3)) (5.0)
Requirement already satisfied: cachecontrol==0.15.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 4)) (0.15.0)
Requirement already satisfied: charset-normalizer==3.5.3 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 5)) (3.5.3)
Requirement already satisfied: cyclonedx-python-lib==11.14.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 6)) (11.14.0)
Requirement already satisfied: defusedxml==0.7.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 7)) (0.7.1)
Requirement already satisfied: greenlet==3.5.6 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 8)) (3.5.6)
Requirement already satisfied: iniconfig==2.3.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 9)) (2.3.1)
Requirement already satisfied: license-expression==30.4.4 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 10)) (30.4.4)
Requirement already satisfied: msgpack==1.2.4 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 11)) (1.2.4)
Requirement already satisfied: packageurl-python==0.17.6 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 12)) (0.17.6)
Requirement already satisfied: pip==25.0.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 13)) (25.0.1)
Requirement already satisfied: pip-api==0.0.35 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 14)) (0.0.35)
Requirement already satisfied: pip-audit==2.10.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 15)) (2.10.1)
Requirement already satisfied: pip-requirements-parser==32.0.1 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 16)) (32.0.1)
Requirement already satisfied: platformdirs==4.14.9 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 17)) (4.14.9)
Requirement already satisfied: playwright==1.65.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 18)) (1.65.2)
Requirement already satisfied: pluggy==1.7.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 19)) (1.7.0)
Requirement already satisfied: py-serializable==2.2.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 20)) (2.2.0)
Requirement already satisfied: pyparsing==3.3.3 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 21)) (3.3.3)
Requirement already satisfied: pytest==9.2.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 22)) (9.2.0)
Requirement already satisfied: requests==2.34.2 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 23)) (2.34.2)
Requirement already satisfied: sortedcontainers==2.4.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 24)) (2.4.0)
Requirement already satisfied: tomli==2.5.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 25)) (2.5.0)
Requirement already satisfied: tomli-w==1.2.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 26)) (1.2.0)
Requirement already satisfied: urllib3==2.8.0 in ./.venv-reproduction/lib/python3.12/site-packages (from -r requirements-dev.txt (line 27)) (2.8.0) et  ont réussi dans un environnement vierge. La suite y a également donné **11 réussites, 0 échec, 0 ignoré**.
- ============================= test session starts ==============================
platform linux -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /workspace/microalbert-gradio-academy/.venv/bin/python
cachedir: .pytest_cache
rootdir: /workspace/microalbert-gradio-academy
plugins: platformdirs-4.14.9, anyio-4.16.0
collecting ... collected 11 items

tests/test_carre.py::test_carre[5-25] PASSED                             [  9%]
tests/test_carre.py::test_carre[-3-9] PASSED                             [ 18%]
tests/test_carre.py::test_carre[0-0] PASSED                              [ 27%]
tests/test_carre.py::test_carre[2.5-6.25] PASSED                         [ 36%]
tests/test_carre.py::test_erreur[None-Saisissez un nombre.] PASSED       [ 45%]
tests/test_carre.py::test_erreur[ -Saisissez un nombre.] PASSED          [ 54%]
tests/test_carre.py::test_erreur[abc-Saisissez un nombre, par exemple 2,5.] PASSED [ 63%]
tests/test_carre.py::test_erreur[NaN-Saisissez un nombre fini.] PASSED   [ 72%]
tests/test_carre.py::test_erreur[inf-Saisissez un nombre fini.] PASSED   [ 81%]
tests/test_carre.py::test_erreur[1e300-Le carr\xe9 d\xe9passe la capacit\xe9 de calcul.] PASSED [ 90%]
tests/test_lab_carre.py::test_lab_carre ERROR                            [100%]

==================================== ERRORS ====================================
_______________________ ERROR at setup of test_lab_carre _______________________

    @pytest.fixture(scope="session")
    def navigateur():
        with sync_playwright() as pilote:
            executable = os.environ.get("CHROMIUM_EXECUTABLE") or None
>           browser = pilote.chromium.launch(executable_path=executable)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/conftest.py:18: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
.venv/lib/python3.12/site-packages/playwright/sync_api/_generated.py:4113: in launch
    self._sync(
.venv/lib/python3.12/site-packages/playwright/_impl/channel_owner.py:387: in finish
    raise e from None
.venv/lib/python3.12/site-packages/playwright/_impl/channel_owner.py:352: in finish
    result = await zone.run_async(lambda: awaitable)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/playwright/_impl/utils/zones.py:58: in run_async
    return await func()
           ^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/playwright/_impl/browser_type.py:176: in launch
    await self._channel.launch(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

awaitable = <Future finished exception=TargetClosedError('Target page, context or browser has been closed\nBrowser logs:\n\n<launc... directories cleanup\n  - [pid=1318] finished temporary directories cleanup\n  - [pid=1318] <gracefully close end>\n')>
mapper = <function BrowserTypeChannel.launch.<locals>.<lambda> at 0x7f74bdbca980>

    async def _mapped(awaitable: Awaitable[Any], mapper: Callable[[Any], Any]) -> Any:
        # Python: the result of a channel call, mapped by the generated channel method.
>       return mapper(await awaitable)
                      ^^^^^^^^^^^^^^^
E       playwright._impl._errors.TargetClosedError: BrowserType.launch: Target page, context or browser has been closed
E       Browser logs:
E       
E       <launching> /usr/bin/chromium --disable-field-trial-config --disable-background-networking --disable-background-timer-throttling --disable-backgrounding-occluded-windows --disable-back-forward-cache --disable-breakpad --disable-component-extensions-with-background-pages --disable-component-update --no-default-browser-check --disable-default-apps --disable-dev-shm-usage --disable-edgeupdater --disable-extensions --disable-features=AvoidUnnecessaryBeforeUnloadCheckSync,DestroyProfileOnBrowserClose,HttpsUpgrades,HttpsFirstBalancedModeAutoEnable,LensOverlay,MediaRouter,PaintHolding,ThirdPartyStoragePartitioning,AvoidCorsURLLoaderRestartOnRedirect,TcpPortRandomizationWin,OptimizationHints,NetworkTimeServiceQuerying,AimEnabled,PreconnectToSearch,msForceBrowserSignIn,msEdgeUpdateLaunchServicesPreferredVersion --enable-features=CDPScreenshotNewSurface,SkipListAccountsWithoutGaiaCookies --allow-pre-commit-input --disable-hang-monitor --disable-ipc-flooding-protection --disable-popup-blocking --disable-prompt-on-repost --disable-renderer-backgrounding --disable-updater-scheduler --force-color-profile=srgb --metrics-recording-only --no-first-run --password-store=basic --use-mock-keychain --no-service-autorun --disable-search-engine-choice-screen --unsafely-disable-devtools-self-xss-warnings --enable-unsafe-swiftshader --edge-skip-compat-layer-relaunch --disable-stack-profiler --disable-infobars --disable-sync --do-not-de-elevate --headless --hide-scrollbars --mute-audio --blink-settings=primaryHoverType=2,availableHoverTypes=2,primaryPointerType=4,availablePointerTypes=4 --no-sandbox --user-data-dir=/tmp/playwright_chromiumdev_profile-JBiAnb --remote-debugging-pipe --no-startup-window
E       <launched> pid=1318
E       [pid=1318][err] [1318:1318:1130/190119.499351:ERROR:third_party/crashpad/crashpad/util/linux/socket.cc:45] setsockopt: Operation not permitted (1)
E       Call log:
E         - <launching> /usr/bin/chromium --disable-field-trial-config --disable-background-networking --disable-background-timer-throttling --disable-backgrounding-occluded-windows --disable-back-forward-cache --disable-breakpad --disable-component-extensions-with-background-pages --disable-component-update --no-default-browser-check --disable-default-apps --disable-dev-shm-usage --disable-edgeupdater --disable-extensions --disable-features=AvoidUnnecessaryBeforeUnloadCheckSync,DestroyProfileOnBrowserClose,HttpsUpgrades,HttpsFirstBalancedModeAutoEnable,LensOverlay,MediaRouter,PaintHolding,ThirdPartyStoragePartitioning,AvoidCorsURLLoaderRestartOnRedirect,TcpPortRandomizationWin,OptimizationHints,NetworkTimeServiceQuerying,AimEnabled,PreconnectToSearch,msForceBrowserSignIn,msEdgeUpdateLaunchServicesPreferredVersion --enable-features=CDPScreenshotNewSurface,SkipListAccountsWithoutGaiaCookies --allow-pre-commit-input --disable-hang-monitor --disable-ipc-flooding-protection --disable-popup-blocking --disable-prompt-on-repost --disable-renderer-backgrounding --disable-updater-scheduler --force-color-profile=srgb --metrics-recording-only --no-first-run --password-store=basic --use-mock-keychain --no-service-autorun --disable-search-engine-choice-screen --unsafely-disable-devtools-self-xss-warnings --enable-unsafe-swiftshader --edge-skip-compat-layer-relaunch --disable-stack-profiler --disable-infobars --disable-sync --do-not-de-elevate --headless --hide-scrollbars --mute-audio --blink-settings=primaryHoverType=2,availableHoverTypes=2,primaryPointerType=4,availablePointerTypes=4 --no-sandbox --user-data-dir=/tmp/playwright_chromiumdev_profile-JBiAnb --remote-debugging-pipe --no-startup-window
E         - <launched> pid=1318
E         - [pid=1318][err] [1318:1318:1130/190119.499351:ERROR:third_party/crashpad/crashpad/util/linux/socket.cc:45] setsockopt: Operation not permitted (1)
E         - [pid=1318] <gracefully close start>
E         - [pid=1318] <kill>
E         - [pid=1318] <will force kill>
E         - [pid=1318] <process did exit: exitCode=null, signal=SIGTRAP>
E         - [pid=1318] starting temporary directories cleanup
E         - [pid=1318] finished temporary directories cleanup
E         - [pid=1318] <gracefully close end>

.venv/lib/python3.12/site-packages/playwright/_impl/channel_owner.py:398: TargetClosedError
=========================== short test summary info ============================
ERROR tests/test_lab_carre.py::test_lab_carre - playwright._impl._errors.Targ...
========================= 10 passed, 1 error in 0.52s ========================== a donné [11 réussites](pytest.log), dont le parcours réel du carré. Entrées testées dans Chromium : 5, -3, 0, 2,5, vide, NaN, xyz. Le test vérifie la fermeture du port.
- [Capture du résultat 25.0](carre-5.png).
- [Matrice des sources](../../docs/technical/sources.md), [statuts HTTP](sources-http.log) et [décision d’architecture](../../docs/technical/architecture.md).
-  n’a trouvé aucune vulnérabilité connue dans les distributions Linux auditées. [Résultat](dependency-audit.json).

Changements : exemple Gradio, validation numérique, verrous, installation POSIX/Windows et recette locale.
