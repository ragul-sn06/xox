from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Simple in-memory game state (one local game at a time)
board = [""] * 9
current_player = "X"
mode = "friend"
winner = None
winning_cells = []
draw = False

WIN_LINES = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
    [0, 4, 8], [2, 4, 6]             # diagonals
]


def get_result():
    """Return winner and winning cells, if any."""
    for line in WIN_LINES:
        a, b, c = line
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], line
    return None, []


def game_state():
    global winner, winning_cells, draw
    winner, winning_cells = get_result()
    draw = winner is None and all(board)
    return {
        "board": board,
        "current_player": current_player,
        "winner": winner,
        "winning_cells": winning_cells,
        "draw": draw,
        "mode": mode
    }


def start_game(selected_mode):
    global board, current_player, mode, winner, winning_cells, draw
    board = [""] * 9
    current_player = "X"
    mode = "computer" if selected_mode == "computer" else "friend"
    winner = None
    winning_cells = []
    draw = False
    return game_state()


def make_move(index, player):
    global current_player
    if not isinstance(index, int) or index < 0 or index > 8:
        return False, "Choose a valid cell."
    if winner or draw:
        return False, "The game is already over."
    if board[index]:
        return False, "That cell is already taken."
    if player != current_player:
        return False, "It is not that player's turn."

    board[index] = player
    if not get_result()[0] and not all(board):
        current_player = "O" if player == "X" else "X"
    return True, ""


def computer_move():
    """Easy computer opponent: choose a random empty cell."""
    empty_cells = [i for i, cell in enumerate(board) if not cell]
    if empty_cells:
        make_move(random.choice(empty_cells), "O")


@app.route("/")
def home():
    return render_template("index.html")


@app.post("/api/new-game")
def new_game():
    data = request.get_json(silent=True) or {}
    return jsonify(game_state_for_response(start_game(data.get("mode", "friend"))))


def game_state_for_response(state):
    # Return a copy so clients receive a normal JSON list.
    return {**state, "board": list(state["board"])}


@app.post("/api/move")
def move():
    data = request.get_json(silent=True) or {}
    success, message = make_move(data.get("index"), data.get("player"))
    if not success:
        return jsonify({"error": message, **game_state_for_response(game_state())}), 400

    # In computer mode, O responds automatically after the human plays X.
    if mode == "computer" and not get_result()[0] and not all(board):
        computer_move()

    return jsonify(game_state_for_response(game_state()))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
