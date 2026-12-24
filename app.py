import os
from pathlib import Path
import sys

sys.pycache_prefix = str(Path(__file__).resolve().parent / "__pycache__")

from dotenv import load_dotenv
from flask import Flask
from sojapa import registrar_rotas

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "sojapa-dev-local")
registrar_rotas(app)

if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "1") == "1"
    port = int(os.getenv("PORT", "5000"))
    app.run(debug=debug, port=port)
