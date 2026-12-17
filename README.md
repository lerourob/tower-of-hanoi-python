# Tower of Hanoi (Les Tours de Hanoï) — Python / Turtle

An interactive graphical version of the classic **Tower of Hanoi** puzzle game developed in **Python** using the standard `turtle` library.

## Features
- **Interactive Gameplay:** Choose the number of disks ($n$), enter your player name, and move disks between the three towers via dialog prompts.
- **Move Validation & Victory Detection:** Prevents illegal moves (placing a larger disk on top of a smaller one, selecting empty towers) and checks win conditions automatically.
- **Move Limit & Timer:** Tracks remaining moves (limit set to $2^n - 1 + 2n$), displays the optimal number of moves ($2^n - 1$), and measures total game duration.
- **Graphical Rendering:** Draws the board, poles, and disks dynamically with `turtle`, including edge-case handling (e.g., $n = 0$ or negative inputs).
- **Replay Loop & Undo Helpers:** Option to play again after a game ends, plus move-history and undo helper functions (`dernierCoup`, `annulerDernierCoup`).

## Prerequisites
No external packages are required — the script only uses Python's standard library:
- `Python 3`
- `turtle` (built-in GUI module)
- `time`

## How to Run

```bash
python3 LeRoux_projet.py

