# Simple XOX Game

A beginner-friendly Tic-Tac-Toe game using HTML, CSS, JavaScript, Python Flask, and Docker.

## Run without Docker

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000.

## Run with Docker

```bash
docker compose up --build
```

Open http://localhost:8000.

Stop with `Ctrl+C`, or run `docker compose down` in another terminal.

## Game modes

- Two Players: X and O take turns on the same device.
- Play vs Computer: You play X and the computer plays O using random valid moves.

## Note

This intentionally simple starter keeps one game in Python memory. It is designed for local learning and a single active game, not for multiple users playing simultaneously. Restarting the Python app resets the current game.
