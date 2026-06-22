# agent.py  --  YOUR submission goes in a class named exactly `Agent`.

STAND, HIT, DOUBLE = 0, 1, 2


class Agent:
    """Your blackjack agent.

    The evaluator builds your agent ONCE, then deals it many hands:

        agent = Agent()                       # do any training/setup here
        for each hand:
            while the hand is live:
                action = agent.act(obs)       # 0 STAND / 1 HIT / 2 DOUBLE
            ...chips are added up -> that's your score.

    Your act() is a FIXED policy during evaluation (it can't keep learning between
    hands), so do all your learning in __init__ or train offline and bake the
    result in here.
    """

    def __init__(self):
        # TODO: build or load your policy here. For a tabular method you might
        # compute / load a dict mapping observations to actions. For a neural net,
        # load your trained weights. Keep this fast (a hard time limit applies).
        pass

    def act(self, obs):
        # obs = (player_sum, dealer_card, usable_ace, can_double)
        #   player_sum  : your hand total, 4..21
        #   dealer_card : dealer up-card, 1 = Ace, 2..9 face value, 10 = any ten
        #   usable_ace  : 1 if you hold an Ace counted as 11, else 0
        #   can_double  : 1 if DOUBLE (2) is legal this turn (first action only)
        #
        # Return 0 (STAND), 1 (HIT), or 2 (DOUBLE — only when can_double == 1).
        raise NotImplementedError
