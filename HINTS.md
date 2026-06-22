# Hints, Clues & Questions

There is **no worked solution in this repo** — figuring out the winning policy is
the whole point. What you do get: a sensible-but-weak baseline
(`starter/simple_strategy.py`), the floor (`starter/random_baseline.py`), and the
nudges below. You know enough to crack this — **value & policy iteration**,
**Q-learning**, **deep Q-learning**, and **policy gradients** all apply here.

## The big picture

Blackjack with an infinite deck is a small, **fully-known** MDP: a handful of states,
three actions, and card odds that never change (a ten is 4× as likely as any other
rank; an ace is 1/13). That single fact opens two very different roads — and they
should arrive at the *same* policy.

- **You know the dynamics.** When you know exactly how the world responds to each
  action, do you really need to *learn* the values by trial and error, or can you
  **compute** them? Which class of algorithm is built for "known model, solve for
  the values"? You've seen it.

- **You'd rather not assume the dynamics.** You could instead **play hands and
  learn** — keep an estimate for each (state, action) and nudge it toward what you
  actually observe. What's the update rule for that? What do you do when the state
  is just a 4-tuple — how would you store the estimates?

Either way, your agent is built once and then frozen, so bake the result into a
fast lookup. (A neural net is allowed too — but if it's slow, evaluate it on every
state once and store the answers.)

## Questions worth answering

1. The weak baseline (`simple_strategy.py`) hits until 17 and **never doubles**. Run
   it: why does it still *lose*? Which specific decisions is it getting wrong?
2. For a hard 16 vs a dealer 10, is it better to stand (probably lose) or hit
   (probably bust)? Can you estimate both outcomes rather than guess?
3. The **dealer's up-card** matters a lot. A dealer showing 5 or 6 busts far more
   often than one showing 10. How should that change whether you stand on a stiff 14?
4. **Doubling** is only legal on your first action and doubles the stakes. On which
   starting totals is the extra card worth the extra risk?
5. **Soft hands** (a usable ace) can't bust on a single hit. Should you ever treat a
   soft 17 the same as a hard 17?
6. A **natural pays 2:1** here — a big slice of the available edge. You don't decide
   on naturals, but what does that bonus imply about how aggressive "good" play can
   afford to be?
7. If you *learn* a policy, how do you know it has **converged** rather than just
   wandered? How many hands is enough — and how would you check?
8. Why does the leaderboard average over many seeds? How can you do the same locally
   so you're measuring skill, not a lucky shoe? (Read `local_test.py`.)

## A good workflow
1. Run `python local_test.py simple_strategy.py` and `random_baseline.py` — note the
   two scores so you know the range you're working in.
2. Start from the weak baseline, change **one idea at a time** (the questions above
   are your to-do list), and re-run `local_test.py`.
3. Keep what helps. When you've got something strong, upload it to the website for
   your real rank.
4. Write down *what you tried and why* as you go — that's literally your `APPROACH.md`.
