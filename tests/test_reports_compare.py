from dataclasses import replace

import pytest

from config import settings
from reports.compare import by_queue, compare, load_baseline, render

BASELINES = settings.ROOT / "reports" / "baselines"


@pytest.fixture
def september():
    return load_baseline(BASELINES / "2026-09-02.json")


@pytest.fixture
def october():
    return load_baseline(BASELINES / "2026-10-07.json")


def test_a_baseline_scores_what_it_reported(september, october):
    assert september.record.score == september.reported_score == 0.7667
    assert october.record.score == october.reported_score == 0.8667


def test_the_change_is_measured_from_the_baseline_to_the_run(september, october):
    comparison = compare(september, october.record)
    assert comparison.comparable
    assert comparison.baseline_score == 0.7667
    assert comparison.current_score == 0.8667
    assert comparison.delta == 0.1


def test_a_baseline_that_no_longer_scores_to_what_it_reported_is_not_compared(september, october):
    stale = replace(september, reported_score=0.6)
    comparison = compare(stale, october.record)
    assert not comparison.comparable
    assert comparison.delta is None
    assert comparison.regressions == ()


def test_queues_that_dropped_by_more_than_the_tolerance_are_listed(september, october):
    comparison = compare(october, september.record)
    assert comparison.delta == -0.1
    assert comparison.regressions == ("account", "billing", "shipping")
    assert set(comparison.regressions) <= set(by_queue(october.record))


def test_the_review_opens_with_the_comparison(september, october):
    assert render(compare(september, october.record)) == (
        "baseline 2026-09-02\nscore 0.867 (+0.100 on 0.767)\ndown: no queue\n"
    )
    assert render(compare(replace(september, reported_score=0.6), october.record)) == (
        "baseline 2026-09-02\nnot comparable: it scores 0.767 today and reported 0.600\n"
    )
