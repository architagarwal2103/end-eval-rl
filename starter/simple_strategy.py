# agent.py  --  "Mimic the dealer" (a very simple baseline).
#
# This agent plays exactly like the dealer is forced to: keep hitting until the
# hand reaches 17, then stop. It NEVER doubles and it completely IGNORES the
# dealer's up-card and your usable ace.
#
# It's miles better than random, but it still loses chips overall. Ask yourself
# WHY, and you'll have your first real improvements:
#   - Is hitting a 16 against a dealer 6 really a good idea?
#   - You're throwing away the DOUBLE action entirely. When is it worth using?
#   - The dealer's up-card tells you a lot. Should your decision depend on it?

STAND, HIT, DOUBLE = 0, 1, 2


class Agent:
    def act(self, obs):
        player_sum = obs[0]
        return HIT if player_sum < 17 else STAND
