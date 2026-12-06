# makefun-checkers-4kb

English draughts (checkers) engine in <=4096 bytes of Python 3 stdlib.
Entry for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

Bitboard move generation (mandatory captures, multi-jumps, kings),
negamax alpha-beta with transposition table, node-budgeted iterative
deepening, capture quiescence, material/PST/mobility evaluation.
Deterministic: fixed node budget, no clock, no randomness.

Run: `MAKEFUN_ENV_URL=<env> python3 main.py`
Without the env var it plays a short local self-test and exits 0.

Protocol assumed: GET $MAKEFUN_ENV_URL/game returns JSON with `board`
(8x8 grid, 64-char or 32-char string), `turn`, `legal_moves`,
`game_id`, `done`; moves are POSTed to /move as {"move": "c3d4"}.

License: GPL-3.0-only (see LICENSE).
