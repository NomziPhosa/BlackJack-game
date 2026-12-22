# BlackJack-game
A modular command-line Blackjack game in Python featuring dynamic Ace (11 or 1) score adjustment, automated dealer  draw logic  (&lt;17), and a multi-round replay loop.

# CLI Blackjack (Python)

A command-line implementation of the classic card game Blackjack built in Python. Designed with modular helper functions for card dealing, dynamic score calculation, and end-of-game reporting.

## Features
* **Dynamic Ace Handling:** Automatically converts Aces from `11` to `1` when a hand exceeds `21`, supporting multi-Ace hands without premature busts.
* **Standard Dealer Logic:** Follows casino rules where the computer draws until reaching a score of at least `17`.
* **Natural 21 Detection:** Immediately detects and awards wins on an initial two-card `21`.
* **Multi-Round Play:** Clean state resets between rounds so you can play consecutive games seamlessly.

## Project Structure
* `main.py` — Core game loop, player/dealer turn logic, and score evaluation.
* `art.py` — ASCII art logo displayed at the start of each round.

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/NomziPhosa/BlackJack-game.git
   cd BlackJack-game
   ```
2. Run the game (requires Python 3):
   ```bash
   python main.py
   ```

