import pytest

from evals.helpers import mean, score_text
from evals.scoring import credit, majority_vote


def test_the_answer_most_votes_agree_on_wins():
    assert majority_vote(["billing", "shipping", "billing"]) == "billing"
    assert majority_vote(["account", "account", "account", "product", "billing"]) == "account"


def test_a_single_vote_is_the_answer():
    assert majority_vote(["product"]) == "product"


def test_no_votes_is_an_error():
    with pytest.raises(ValueError):
        majority_vote([])


def test_an_item_earns_full_credit_when_every_vote_is_right():
    assert credit("billing", ["billing"] * 5) == 1.0


def test_an_item_earns_nothing_when_every_vote_is_wrong():
    assert credit("billing", ["shipping"] * 5) == 0.0


def test_scores_are_printed_to_three_places():
    assert score_text(0.7667) == "0.767"
    assert mean([1.0, 0.0, 1.0, 1.0]) == 0.75
