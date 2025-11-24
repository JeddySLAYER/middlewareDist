# Application de gestion de documents (Flask)

Cette application permet à un utilisateur d'uploader des documents et de les consulter ensuite. Les fichiers sont stockés dans le dossier `uploads/` du projet.

Quick start (Windows PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:FLASK_APP = "app.py"
flask run
```

L'application écoute par défaut sur `http://127.0.0.1:5000`.

Notes:
- Changez `app.secret_key` dans `app.py` pour une valeur sécurisée en production.
- Le dossier `uploads/` est créé automatiquement au premier démarrage.
