# Approach — Archit and Utkarsh

**Final result (local, 20,000 hands × 10 seeds):** ≈ **−10 chips**, edge **−0.5
chips / 100 hands**, win rate ≈ 42%. We're essentially at break-even and still
climbing.

> This is an example write-up to show the level of detail we expect: tell the story
> of what you tried, why, and what the numbers did — not just the final answer.

## 1. How we framed it
The state is `(player_sum, dealer_card, usable_ace, can_double)` and the deck is
infinite, so this is a fixed, fully-known MDP. We decided to build up our intuition
by hand first and measure every change with `local_test.py` before reaching for a
heavier algorithm.

## 2. What we tried, in order
- **Random** (the floor): about **−42 / 100 hands**. Useful only as a sanity check.
- **Mimic the dealer** (hit until 17, then stand): jumped to about **−3.7 / 100**.
  A huge gain for a one-line rule — but still firmly in the red.
- **Add the double on a hard 11:** doubling when we're most likely to make 21
  recovered roughly another point of edge.
- **Stand on stiff hands (12–16) against a weak dealer:** this was the biggest
  single idea. When the dealer shows 2–6 it busts often, so standing on a 14 and
  letting the dealer break beats hitting into a likely bust. We only trusted it
  against 2–4 (where we were sure), which got us to about **−0.5 / 100** — basically
  break-even.

## 3. Where we're stuck (and what we'd do next)
We know we're leaving chips on the table:
- We almost certainly should **stand vs dealer 5 and 6** as well, not just 2–4 — we
  just didn't pin down the exact line.
- We **ignore doubling** everywhere except hard 11 (what about 10? soft hands?).
- We treat **soft hands** crudely (`stand on 18+`), which can't be right against
  every dealer card.

Rather than keep guessing these close calls, our plan is to **stop hand-tuning and
let the values decide** — either compute them from the known card model, or learn
them by simulating hands and updating value estimates until the policy stops
changing. That should turn our red −0.5 into a comfortable green.

## How to reproduce
```bash
cd starter
python local_test.py "../submissions/Archit and Utkarsh/agent.py"
```
