# tiny-checkers-engine

A compact (< 4 KB) standard-library Python 3.13 English Draughts (8x8 checkers) engine built for the [make.fun `tiny-checkers-01-run-20261201`](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty.

## Features
- **32-bit bitboard** move generation (men, kings, multi-jump captures, promotion stops multi-jump).
- **Deterministic Iterative Deepening** (22,000-node budget per move, no wall-clock dependency).
- **Negamax Alpha-Beta Pruning** with **Transposition Table**, **Quiescence Search** on captures, and **Killer Move** ordering.
- **Positional & Endgame Evaluation**: material, center control, back-rank guard, advancement, and trade-down bonus.
