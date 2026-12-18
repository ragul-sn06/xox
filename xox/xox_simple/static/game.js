const cells = document.querySelectorAll(".cell");
const message = document.getElementById("message");
const modeSelect = document.getElementById("mode");
const newGameButton = document.getElementById("new-game");

let gameOver = false;
let currentPlayer = "X";

async function sendRequest(url, data = {}) {
    const response = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "Something went wrong.");
    }
    return result;
}

function showGame(state) {
    gameOver = Boolean(state.winner || state.draw);
    currentPlayer = state.current_player;

    cells.forEach((cell, index) => {
        cell.textContent = state.board[index];
        cell.disabled = gameOver || Boolean(state.board[index]);
        cell.classList.toggle("winner", state.winning_cells.includes(index));
    });

    if (state.winner) {
        message.textContent = `Player ${state.winner} wins!`;
    } else if (state.draw) {
        message.textContent = "It's a draw!";
    } else if (state.mode === "computer") {
        message.textContent = state.current_player === "X" ? "Your turn (X)" : "Computer is playing...";
    } else {
        message.textContent = `Player ${state.current_player}'s turn`;
    }
}

async function startNewGame() {
    try {
        const state = await sendRequest("/api/new-game", { mode: modeSelect.value });
        showGame(state);
    } catch (error) {
        message.textContent = error.message;
    }
}

async function play(index) {
    if (gameOver) return;

    try {
        cells.forEach(cell => cell.disabled = true);
        const state = await sendRequest("/api/move", {
            index: index,
            player: currentPlayer
        });
        showGame(state);
    } catch (error) {
        message.textContent = error.message;
        cells.forEach(cell => cell.disabled = Boolean(cell.textContent));
    }
}

cells.forEach((cell, index) => {
    cell.addEventListener("click", () => play(index));
});

newGameButton.addEventListener("click", startNewGame);
modeSelect.addEventListener("change", startNewGame);

startNewGame();
