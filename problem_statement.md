# Problem Statement — Beat the Dealer

## The table
You sit down at the End-Eval Casino's blackjack table. Each hand you're dealt two
cards and the dealer shows one. The usual goal: get closer to **21** than the
dealer without going over. Each turn you choose to **hit** (take a card),
**stand** (stop), or **double** (double your bet, take exactly one more card, then
stop).

The deck is **infinite** (cards are drawn with replacement), so card-counting does
nothing — this is a pure **policy-learning** problem. It is a Markov Decision
Process you can attack with everything you've learned: value iteration, policy
iteration, Q-learning, Monte-Carlo control, or deep Q-learning.

| Property | Value |
|---|---|
| Actions | **0 = STAND, 1 = HIT, 2 = DOUBLE** |
| Deck | **infinite** (drawn with replacement); P(ten)=4/13, P(ace)=1/13, P(2..9)=1/13 each |
| Dealer | reveals its hole card and **hits below 17, then stands** (stands on soft 17 too) |
| Ace | counts as 11 unless that busts you, then 1 (a "usable ace") |
| Natural blackjack | 21 on your first two cards — **pays 2:1** (the house bonus) |
| Scoring | net chips, **averaged over fixed seeds** (same cards for every team) |

## Chips (your reward)
| Outcome | Chips |
|---|---|
| Win a hand | **+1** (×2 if you doubled) |
| Lose or bust | **−1** (×2 if you doubled) |
| Push (tie) | **0** |
| Natural blackjack | **+2** (paid 2:1) |

Because of the generous 2:1 natural, a well-trained agent finishes **in the
green**. A careless one bleeds chips fast (random play loses ~40 chips per 100
hands).

## What you build
A single file `agent.py` with a class named exactly `Agent`:

```python
STAND, HIT, DOUBLE = 0, 1, 2

class Agent:
    def __init__(self):
        # Build or load your policy here (train offline, or solve the MDP).
        # Runs ONCE, before any hands are dealt. Keep it within the time limit.
        ...

    def act(self, obs):
        player_sum, dealer_card, usable_ace, can_double = obs
        # player_sum  : your hand total, 4..21
        # dealer_card : dealer up-card, 1 = Ace, 2..9 = face value, 10 = any ten
        # usable_ace  : 1 if you hold an Ace counted as 11, else 0
        # can_double  : 1 if DOUBLE is legal this turn (your first action only)
        return STAND  # or HIT, or DOUBLE (only when can_double == 1)
```

The evaluator builds your agent **once**, then deals it hand after hand:

```python
agent = Agent()
chips = 0
for hand in range(N):
    while the hand is live:
        action = agent.act(obs)     # 0 stand / 1 hit / 2 double
    chips += outcome_of_hand        # <- this is your score
```

> Your `act()` is a **fixed policy** during evaluation — it can't keep learning
> between hands. Do all learning in `__init__` or train offline and bake the
> result in. The state space is tiny (a few hundred situations), so **any**
> algorithm — even a deep network — boils down to a small lookup table.

## How you're scored
- **Score = net chips**, averaged over the fixed evaluation seeds. Higher is better.
- Every team plays the **same cards on the same seeds** — a fair, apples-to-apples
  fight, and the same agent always gets the same score.
- We also report your **edge** (chips per 100 hands) and **win rate**.
- The leaderboard keeps each team's **best** run. Resubmit as often as you like.

## Rules
- The class **must** be named `Agent` with an `act(self, obs)` method.
- `act()` must return `0`, `1`, or `2` — and only return `2` (DOUBLE) when `can_double` is 1.
- Only `numpy` + the Python standard library. No internet, file I/O, or extra packages.
- Keep `act()` fast (a lookup, not heavy computation) and any training in
  `__init__` short — there's a per-submission time limit (slow agents are stopped).
- **Any** algorithm is allowed — you are not limited to what was taught in class.

## How to test & submit
- **Offline:** `cd starter && python local_test.py path/to/agent.py` — uses the
  EXACT same environment (`blackjack.py`) and scoring as the live leaderboard.
- **Live:** upload `agent.py` on the website to get your real score + rank.
- **Final/graded:** open a Pull Request — see [README.md](README.md) for the steps.
