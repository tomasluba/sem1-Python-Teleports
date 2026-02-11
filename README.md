# sem1-Python-Teleports

Console-based board game implemented in Python as a university programming project.

## Description

This project implements a snake-style board game with teleport mechanics.  
The player moves across a two-dimensional board using dice rolls.  
Special fields (teleports) can move the player forward or backward.

The board size is configurable (from 5x5 to 10x10).

## Features

- Adjustable board size (n from 5 to 10)
- Snake-like movement pattern (alternating row direction)
- Random dice roll (1–6)
- Positive teleports (move forward)
- Negative teleports (move backward)
- Exact roll required to win
- Console-based board visualization

## Game Logic Overview

- The board is represented as a 2D matrix.
- A helper function converts 2D coordinates into linear positions.
- Movement respects alternating row direction.
- Teleports are randomly generated with logical constraints.
- The game ends when the player reaches the goal field.

## How to Run

Make sure you have Python 3 installed.

```bash
python3 Teleports_source_code.py
