import os
import sys

# ensure the project root is importable
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app

app = create_app()

if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    host = os.environ.get("HOST", "0.0.0.0")
    app.run(host=host, port=int(os.environ.get("PORT", 5000)), debug=debug)
