# agent.py  --  Example submission for team "Archit and Utkarsh".
#
# (This is a SAMPLE submission to show the required FORMAT and write-up quality.
# It is NOT a winning agent -- it's an honest work-in-progress that has clawed its
# way to roughly break-even and still leaves plenty on the table. See APPROACH.md.)

STAND, HIT, DOUBLE = 0, 1, 2


class Agent:
    def act(self, obs):
        player_sum, dealer_card, usable_ace, can_double = obs

        # The one double we were confident about: a hard 11.
        if can_double and not usable_ace and player_sum == 11:
            return DOUBLE

        # Soft hands: keep going until a strong total.
        if usable_ace:
            return STAND if player_sum >= 18 else HIT

        # Hard hands.
        if player_sum >= 17:
            return STAND
        if player_sum <= 11:
            return HIT
        # 12..16: we only trust standing against a clearly weak dealer (2-4).
        # (We suspect we should stand vs 5 and 6 too, but didn't confirm it.)
        if 2 <= dealer_card <= 4:
            return STAND
        return HIT
