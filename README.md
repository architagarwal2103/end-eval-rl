# End-Eval Casino — Reinforcements Are In (Submissions)

Welcome to the **blackjack-bot challenge**, the RL end-evaluation. You build an
agent that learns to play blackjack — **hit, stand, or double** — and we deal it
thousands of hands at the End-Eval Casino. The agent that walks away with the
most **chips** tops the leaderboard. Teams of **2**.

> **Practice table (live leaderboard):** https://end-eval.onrender.com
> Upload your `agent.py` there as often as you like to test it and climb the board.
>
> **This repo is for your FINAL graded submission**, via Pull Request.

The deck is infinite, so this is a pure **policy-learning** problem — exactly the
kind of MDP you can solve with **value iteration, policy iteration, Q-learning,
Monte-Carlo, or deep Q-learning**. The house pays a natural blackjack **2:1**, so
a well-trained agent finishes **in the green**.

---

## Quick start

1. Read the **[problem statement](problem_statement.md)**.
2. Copy **[`starter/agent_template.py`](starter/agent_template.py)** → `agent.py` and fill it in.
   Peek at **[`starter/simple_strategy.py`](starter/simple_strategy.py)** for a sensible
   (but weak) first rule, and **[`starter/random_baseline.py`](starter/random_baseline.py)**
   for the floor. These are starting points, **not** solutions — the winning policy is yours to build.
3. Test it offline against the exact same table the leaderboard uses:
   ```bash
   cd starter
   python local_test.py simple_strategy.py      # or your own agent.py
   ```
4. Upload it on the website to see your real score and rank.
5. When you're happy, **submit via Pull Request** (below).
6. Want ideas and questions to push into the green? See **[HINTS.md](HINTS.md)**.

You only need **Python 3** and **numpy** (`pip install numpy`).

---

## What you build

A single file `agent.py` with a class named exactly `Agent`:

```python
STAND, HIT, DOUBLE = 0, 1, 2

class Agent:
    def __init__(self):
        # build or load your policy (train offline, or solve the MDP here)
        ...

    def act(self, obs):
        player_sum, dealer_card, usable_ace, can_double = obs
        return STAND  # 0 STAND / 1 HIT / 2 DOUBLE (DOUBLE only when can_double == 1)
```

See **[problem_statement.md](problem_statement.md)** for the full rules, the
observation format, and how scoring works.

---

## How to submit (Pull Request)

1. **Fork** this repository (top-right "Fork" button) and clone your fork:
   ```bash
   git clone https://github.com/<your-username>/end-eval-rl.git
   cd end-eval-rl
   ```
2. Inside **`submissions/`**, make **one folder** named with **both members' first
   names**, joined by `" and "`. Example:
   ```
   submissions/Archit and Utkarsh/
   ```
3. Put exactly **two files** in your folder:

   | File | What it is |
   |------|------------|
   | `agent.py` | Your final agent (the `Agent` class — same format as the template). |
   | `APPROACH.md` | Your write-up: the algorithm, **why** you chose it, what else you tried, and your results. A PDF is fine too. |

   See **[`submissions/Archit and Utkarsh/`](submissions/Archit%20and%20Utkarsh)** for a complete example.
4. Commit and push to your fork:
   ```bash
   git add "submissions/Your Name and Their Name"
   git commit -m "Submission: <Your Team Name>"
   git push origin main
   ```
5. Open a **Pull Request** into this repo. Title it `Submission: <Your Team Name>`
   and fill in the checklist that appears.

### Submission rules
- Folder name = **first names of both members**, e.g. `Archit and Utkarsh`.
- Exactly one `agent.py` + one write-up (`APPROACH.md` or PDF). Nothing else.
- Only edit files **inside your own folder**. Don't touch other teams' folders or the starter kit.
- `agent.py` must define a class named exactly **`Agent`** with an `act(self, obs)` method.
- `act()` must return `0`, `1`, or `2`, and only return `2` (DOUBLE) when `can_double` is 1.
- Only `numpy` + the Python standard library. No internet, no file I/O, no extra packages.
- Keep `act()` fast and any training in `__init__` short — there's a per-submission time limit.

**Deadline:** none for now — submissions are **open, upload any time**. Your mentor
will announce the cut-off for the graded round.

Good luck — may the best agent clean out the house.
