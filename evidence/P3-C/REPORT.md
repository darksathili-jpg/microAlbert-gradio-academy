# P3-C · Chapitres 12 à 16

Base `6647906208b3d9ecd52cfac85dafb90200a74e8a`. [CI Windows/Linux et publication du lot B](https://github.com/darksathili-jpg/microAlbert-gradio-academy/actions/runs/46720948213). [Contrôle public et empreinte du lot B](publication-lot-B.log).

| Chapitre | Production | Vérification |
|---|---|---|
| 12 | Client Albert avec catalogue de modèles | Corps JSON, garde de saisie, distinction 401/403/429/503 et délai, identifiant affiché |
| 13 | Chatbot Python à visée pédagogique | Ajout, borne de six tours, deux contextes, remise à zéro |
| 14 | Générateur lié à un événement mis en file | Valeurs cumulées, HTTP d’annulation, reprise |
| 15 | Adaptateur local interchangeable | Simulation au navigateur et contrat HTTP Ollama sur transport fictif |
| 16 | Tuteur déterministe | Saisie vide, indices progressifs, réussite, blocage après fin et reprise |

Gradio 6.32.0 sous Python 3.12.14. [Sources HTTPS vérifiées](sources.tsv). Le document OpenAPI Albert téléchargé mentionne la version 0.9.5 et décrit `GET /v1/models` et `POST /v1/chat/completions`, HTTP Bearer, messages, model et stream. `max_tokens` est transmis comme paramètre supplémentaire. Son interprétation dépend du modèle et n’a pas été vérifiée sur l’instance réelle.

La recette automatisée n’utilise aucun compte Albert, aucune clé et aucun modèle neuronal. Le laboratoire Albert valide un catalogue fictif puis montre le modèle explicitement sélectionné et celui qui est annoncé dans la réponse. L’adaptateur Ollama est testé avec un transport injecté. Les modes facultatifs réels demandent un lancement manuel et une configuration locale. La proposition de modèle 0.5B et les limites de contexte et de génération sont des points de départ, pas une mesure de RAM garantie.

Le test de streaming vérifie un fragment incomplet, attend la confirmation HTTP de l’annulation, puis lance une nouvelle requête. Les tests de chatbot vérifient que l’effacement d’une conversation ne change pas celle d’une autre session.

[Albert fictif](gradio-albert.png) · [Conversation isolée](gradio-conversation.png) · [Tuteur](gradio-tuteur.png)

[Recette Linux](pytest.log) : **241 tests réussis, 0 échec et 0 ignoré**. Commande : `CAPTURES_WEB=/tmp/academy-p3c-verified CHROMIUM_EXECUTABLE=/usr/bin/chromium .venv/bin/python -m pytest -v`. [Chapitre Albert en projection](chapitre-12-projection-1024x768.png).
