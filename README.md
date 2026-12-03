# Ticket queues evaluation

The evaluation runs behind the model review. Every night a sample of the ticket-queue dataset is
scored against the completions recorded from the model, and the weekly report puts the score next
to the baselines the team accepted.

## The nightly score changes when nothing else does

Ticket #2173. The nightly run of `ticket-queues-v3` (30 of 40 items, 5 votes per item) was started
three times on the same commit, with the same recorded completions: 0.667 on Monday, 0.733 on
Tuesday and 0.767 on Wednesday. Running it by hand twice in a row gives two more numbers. The weekly
report cannot say whether the model moved.

Expected: the same configuration gives the same score every time it is run, on any machine.

## What to send back

About 30-45 minutes. Open a pull request on your copy of this repository, as you would at work, with
a short description of what you changed and anything you noticed along the way.

## Running it

Python 3.10 or newer: `python3 --version` says which you have (the one in Apple's Command Line Tools,
and Debian 11's, is 3.9: too old). From the repository root:

```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest
.venv/bin/python -m evals
```

On Debian or Ubuntu, if the first command says `ensurepip` is not available, run
`sudo apt install python3-venv` and try again.

A run is `evals.runner.run_evaluation`; its settings are in `config/settings.py`. The weekly
comparison against the baselines is built in `reports/compare.py`.
