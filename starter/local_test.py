"""
local_test.py  --  Test your agent.py OFFLINE before you upload it.

    python local_test.py                 # tests ./agent.py
    python local_test.py simple_strategy.py   # tests a specific file

This uses the EXACT same environment (blackjack.py) and scoring as the live
leaderboard, so the numbers here line up with your real score (any difference is
just the number of hands/seeds, which you can match below).
"""

import importlib.util
import os
import random
import sys

import numpy as np

# Make blackjack.py importable whether you run this from the repo root or from
# inside starter/ (it lives one level up, at the repo root).
_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (_HERE, os.path.dirname(_HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from blackjack import play_hand

# Match these to the server defaults for comparable numbers. Fewer hands here =
# faster local iteration (the leaderboard averages more for a steadier score).
HANDS = 20_000
SEEDS = list(range(10))
TRAIN_SEED = 12345


def load_agent(path):
    spec = importlib.util.spec_from_file_location("student_agent", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "Agent"):
        raise SystemExit("ERROR: your file must define a class named `Agent`.")
    return mod.Agent


def score(AgentClass):
    np.random.seed(TRAIN_SEED)
    random.seed(TRAIN_SEED)
    agent = AgentClass()                      # built once, then frozen

    nets = []
    for seed in SEEDS:
        env_rng = np.random.default_rng(seed)
        np.random.seed(seed)
        random.seed(seed)
        net = 0.0
        for _ in range(HANDS):
            delta, _label = play_hand(agent, env_rng)
            net += delta
        nets.append(net)
    return float(np.mean(nets)), nets


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "agent.py"
    AgentClass = load_agent(path)

    chips_mean, nets = score(AgentClass)
    edge = 100.0 * chips_mean / HANDS

    print("=" * 52)
    print(f"  Testing: {path}")
    print(f"  {HANDS} hands x {len(SEEDS)} seeds (2:1 naturals, dealer stands on 17)")
    print("=" * 52)
    print(f"  Net chips (avg over seeds) : {chips_mean:+10.1f}")
    print(f"  Edge (chips per 100 hands) : {edge:+10.3f}")
    print(f"  Per-seed chips             : {[round(n) for n in nets]}")
    print("-" * 52)
    if edge > 0:
        print("  You're in the GREEN — the casino is paying you. Nice.")
    elif edge > -1:
        print("  Almost break-even. Squeeze out a bit more edge.")
    else:
        print("  You're bleeding chips. Is your policy actually sensible?")
    print("=" * 52)
