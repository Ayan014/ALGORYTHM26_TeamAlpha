"""
Optional WSGI entry point (PythonAnywhere or any WSGI host).

On Render/Railway you do NOT need this file: run `gunicorn app:app` from the backend/ folder.
On PythonAnywhere: set PROJECT_HOME below to your backend folder and point the Web tab's
WSGI configuration at this file.
"""
import os
import sys

PROJECT_HOME = os.path.dirname(os.path.abspath(__file__))
if PROJECT_HOME not in sys.path:
    sys.path.insert(0, PROJECT_HOME)

from dotenv import load_dotenv  # noqa: E402
load_dotenv(os.path.join(PROJECT_HOME, ".env"))

from app import app as application  # noqa: E402,F401
