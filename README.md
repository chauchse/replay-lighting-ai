# REPLAY Lighting AI
Prototype v0.1.0. Télécharger `dist/REPLAY-LIGHTING-PROMPT.md`, le joindre à une IA, décrire la scène, enregistrer le JSON, puis ouvrir Lumières > Studio > Importer (à côté de Exporter la scène). Simuler, sauvegarder et associer au morceau. Exemple : « Fond bleu doux, accents orange sur la grosse caisse à 110 BPM ». Aucun abonnement spécifique au projet; limites de chaque IA applicables.

## Maintenance
Python 3.10+ : `pip install -r requirements.txt`, `python scripts/build.py`, `python -m unittest discover -s tests`, `python scripts/validate.py examples/static.json`. Recompiler après chaque changement. Contrat observé dans les archives Toolbox et DMX fournies : catalogue 1, scène 2, Studio 1.0.0-rc.1 (documentation). Le schéma catalogue est identique dans les deux archives. Le schéma individuel est dérivé de ses définitions et du lecteur importScene de Toolbox. Les exemples sont synthétiques; demo_keyboard_zone exige une configuration locale. Le validateur ne remplace ni le Studio ni le moteur réel.

## Publication
Gitea maître, GitHub miroir public après revue des droits et de l'historique, via Push Mirror. Ne pas publier les archives sources, secrets, patchs privés ou identifiants. Licence à confirmer avant publication; aucun droit de redistribution des sources amont n'est présumé. CI proposée à adapter au runner existant. Aucun dépôt distant configuré par ce projet.
