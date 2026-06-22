# agent.py  --  Random baseline. The floor. It ignores the cards entirely.
# If your clever agent can't crush this, something is wrong.

import random

STAND, HIT, DOUBLE = 0, 1, 2


class Agent:
    def act(self, obs):
        can_double = obs[3]
        # Pick a legal action at random (only double when it's allowed).
        return random.choice([STAND, HIT, DOUBLE] if can_double else [STAND, HIT])
