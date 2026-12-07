Última Ronda — Estudios Vemo

5x5 lines game with 19 fixed paylines, eight paying symbols, multiplier Wild W,
and Scatter S. Three or more Scatters award 10 free spins. The bonus-buy mode
costs 100x the base stake. Free-game Wild values accumulate into a global
multiplier; no free-spin retriggers or sticky symbols are implemented.

The RTP target is 96.20% and the round win cap is 10,000x. Run the official
optimizer for both modes with `run_optimization` enabled in `run.py`; the
bonus-buy mode targets one free-game entry per 100x stake. The optimizer
calibrates lookup-table weights, not the underlying outcome probabilities.
Validate the published tables with `utils/rgs_verification.py` after each
optimization run. A small sample is a format check, not RTP certification.

Readable 500-round JSON samples are included at
`library/books/books_base.json` and `library/books/books_bonus.json`. They are
the first 500 records from the validated published books. For a fresh
production build, the `run.py` defaults are 100,000 compressed rounds per
mode; enable the simulation and optimization flags together when rebuilding
the math library.

The SDK serializes payoutMultiplier as an integer in hundredths of a bet.
