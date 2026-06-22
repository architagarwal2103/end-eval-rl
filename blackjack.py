"""
The End-Eval Casino blackjack environment.

This is a single-player game of blackjack against a dealer. Your job is to build
an Agent whose policy maximises the chips it walks away with over many hands.

THE TABLE RULES (fixed, public — there is no hidden information here):
  * Infinite deck. Every card is drawn fresh, so card-counting does nothing —
    this is a pure policy-learning problem (exactly the MDP you can solve with
    value/policy iteration, Q-learning, Monte-Carlo, or DQN).
        P(a 10/J/Q/K) = 4/13,  P(Ace) = 1/13,  P(each of 2..9) = 1/13.
  * You start with 2 cards; the dealer shows 1 of theirs (the up-card).
  * Actions:  0 = STAND,  1 = HIT,  2 = DOUBLE.
      - HIT   : take another card. Go over 21 and you bust (lose your bet).
      - STAND : stop; the dealer then plays.
      - DOUBLE: double your bet, take exactly ONE card, then stop. Only allowed
                on your very first decision of the hand (obs[3] == can_double).
  * An Ace counts as 11 ("usable") unless that would bust you, in which case it
    counts as 1.
  * Dealer reveals the hole card and HITS until reaching 17, then STANDS (it
    stands on a soft 17 too).
  * A "natural" (21 on your first two cards) beats everything except the dealer's
    own natural (which pushes). THE END-EVAL CASINO PAYS A NATURAL 2:1.

CHIPS (the reward you are scored on):
      win a hand           -> +1 chip   (+2 if you doubled)
      lose / bust          -> -1 chip   (-2 if you doubled)
      push (tie)           ->  0 chips
      natural blackjack    -> +2 chips  (the 2:1 house bonus)

THE OBSERVATION your agent's act() receives is a 4-tuple:
      obs = (player_sum, dealer_card, usable_ace, can_double)
        player_sum  : int  your current hand total (4..21)
        dealer_card : int  the dealer's up-card. 1 = Ace, 2..9 = face value,
                           10 = any ten/J/Q/K.
        usable_ace  : int  1 if you hold an Ace currently counted as 11, else 0
        can_double  : int  1 if DOUBLE is legal right now (your first action), else 0

Keep this file IDENTICAL on the server and in the starter kit so your local
scores line up with the live leaderboard.
"""

import os

# --- house configuration ------------------------------------------------------
NATURAL_PAYOUT = 2.0   # 2:1 on a natural blackjack (the End-Eval Casino bonus).
DEALER_STANDS_ON = 17  # dealer hits while its total is below this, then stands.

# --- evaluation size ----------------------------------------------------------
# Each submitted agent plays this many hands, repeated on this many fixed seeds
# and averaged. Bigger => a steadier leaderboard but more compute. These defaults
# keep a full eval to ~10-20s on Render's throttled free CPU; override them with
# the BLACKJACK_HANDS / BLACKJACK_SEEDS env vars (no code change needed).
DEFAULT_HANDS = 20_000
DEFAULT_SEEDS = list(range(10))
TRAIN_SEED = 12345     # seeds the agent's __init__ so any training is reproducible.


def get_eval_config():
    hands = int(os.environ.get("BLACKJACK_HANDS", DEFAULT_HANDS))
    if os.environ.get("BLACKJACK_SEEDS"):
        seeds = [int(s) for s in os.environ["BLACKJACK_SEEDS"].split(",")]
    else:
        seeds = DEFAULT_SEEDS
    return {"hands": hands, "seeds": seeds}

# --- actions ------------------------------------------------------------------
STAND, HIT, DOUBLE = 0, 1, 2


def draw_card(rng):
    """Draw one card value from an infinite deck. Aces come back as 11."""
    rank = int(rng.integers(1, 14))   # 1..13
    if rank == 1:
        return 11                     # Ace (high; downgraded to 1 if it busts)
    return min(rank, 10)              # 10, J, Q, K all count as 10


def add_card(total, soft, card):
    """Add `card` to a hand summarised as (total, soft). `soft` is True when the
    hand holds an Ace still counted as 11. Returns the new (total, soft)."""
    if card == 11:                    # an Ace: take 11 if it fits, else 1
        if total + 11 <= 21:
            return total + 11, True
        return total + 1, soft
    total += card
    if total > 21 and soft:           # bust rescue: drop an Ace from 11 to 1
        return total - 10, False
    return total, soft


def dealer_up_value(card):
    """How the dealer's up-card is shown to the agent: Ace -> 1, else face value."""
    return 1 if card == 11 else card


def play_hand(agent, rng):
    """Play one full hand and return (chip_delta, outcome_label).

    outcome_label is one of: 'blackjack', 'win', 'push', 'loss', 'bust', and we
    also flag doubled hands so the results page can summarise them.
    """
    # --- deal ---
    p_total, p_soft = add_card(*add_card(0, False, draw_card(rng)), draw_card(rng))
    dealer_up = draw_card(rng)
    dealer_hole = draw_card(rng)
    d_total, d_soft = add_card(*add_card(0, False, dealer_up), dealer_hole)

    player_natural = (p_total == 21)
    dealer_natural = (d_total == 21)

    # --- naturals settle immediately ---
    if player_natural or dealer_natural:
        if player_natural and dealer_natural:
            return 0.0, "push"
        if player_natural:
            return NATURAL_PAYOUT, "blackjack"
        return -1.0, "loss"

    bet = 1
    doubled = False
    up_shown = dealer_up_value(dealer_up)
    first_action = True

    # --- player's turn ---
    while True:
        obs = (p_total, up_shown, int(p_soft), int(first_action))
        action = agent.act(obs)

        # Validate so a buggy agent gets a clear, friendly error.
        if action not in (STAND, HIT, DOUBLE):
            raise ValueError(
                f"act() returned {action!r}; it must be 0 (STAND), 1 (HIT) or "
                f"2 (DOUBLE)."
            )
        if action == DOUBLE and not first_action:
            raise ValueError(
                "act() returned 2 (DOUBLE) when doubling wasn't allowed. DOUBLE "
                "is only legal on your first action — check obs[3] (can_double)."
            )

        if action == STAND:
            break
        if action == DOUBLE:
            bet = 2
            doubled = True
            p_total, p_soft = add_card(p_total, p_soft, draw_card(rng))
            break                      # exactly one card, then stop
        # HIT
        p_total, p_soft = add_card(p_total, p_soft, draw_card(rng))
        first_action = False
        if p_total > 21:
            return -float(bet), "bust"

    if p_total > 21:                   # busted on the doubled card
        return -float(bet), "bust"

    # --- dealer's turn ---
    while d_total < DEALER_STANDS_ON:
        d_total, d_soft = add_card(d_total, d_soft, draw_card(rng))

    if d_total > 21 or p_total > d_total:
        return float(bet), ("win_double" if doubled else "win")
    if p_total < d_total:
        return -float(bet), ("loss_double" if doubled else "loss")
    return 0.0, "push"


# --- what the website is allowed to advertise about the game ------------------
def public_spec():
    """Human-facing description of the problem (no secrets — there are none)."""
    cfg = get_eval_config()
    return {
        "actions": "0 = STAND, 1 = HIT, 2 = DOUBLE",
        "deck": "infinite (cards drawn with replacement)",
        "dealer_rule": f"hits below {DEALER_STANDS_ON}, then stands (stands on soft 17)",
        "natural_payout": NATURAL_PAYOUT,
        "hands": cfg["hands"],
        "n_seeds": len(cfg["seeds"]),
    }
