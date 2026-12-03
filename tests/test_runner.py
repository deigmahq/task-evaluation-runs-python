from statistics import fmean

from evals.runner import run_evaluation


def test_a_seeded_run_repeats(dataset, model):
    first = run_evaluation(dataset, model, sample_size=10, votes=5, seed=7)
    second = run_evaluation(dataset, model, sample_size=10, votes=5, seed=7)
    assert [item.id for item in first.items] == [item.id for item in second.items]
    assert first.score == second.score


def test_a_run_scores_the_sample_it_drew(dataset, model):
    record = run_evaluation(dataset, model, sample_size=10, votes=5, seed=7)
    assert len(record.items) == 10
    assert len({item.id for item in record.items}) == 10
    assert all(len(item.answers) == 5 for item in record.items)
    assert 0.0 <= record.score <= 1.0
    assert record.score == round(fmean(item.credit for item in record.items), 4)
    assert record.seed == 7


def test_a_sample_larger_than_the_dataset_scores_every_item(dataset, model):
    record = run_evaluation(dataset, model, sample_size=500, votes=3, seed=7)
    assert sorted(item.id for item in record.items) == sorted(item.id for item in dataset.items)
    assert all(len(item.answers) == 3 for item in record.items)
