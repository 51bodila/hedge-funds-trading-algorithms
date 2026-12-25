import csv
import json
from pathlib import Path

import pytest

from algos.options import STRATEGIES, payoff, summary
from algos.rules import RULES
from tests.test_formulas import CUT, DATA

ROOT = Path(__file__).parent.parent
CARDS = [s for f in ("options", "price_rules", "other_markets")
         for s in json.loads((ROOT / f"strategies/src/{f}.json").read_text())]


def test_151_strategies_and_252_rows():
    assert len({s["id"] for s in CARDS}) == len(CARDS) == 151
    with open(ROOT / "algorithms.csv", newline="") as f:
        assert len(list(csv.DictReader(f))) == 252


def test_every_option_strategy_has_code():
    assert {s["id"] for s in CARDS if s["market"] == "Options"} == set(STRATEGIES)
    for i in STRATEGIES:
        assert summary(i, 100)["name"]


def test_bull_call_spread_by_hand():
    k = {"K1": 100, "K2": 110}
    assert [round(float(payoff("2.6", s, k, net_cost=4)), 6) for s in (90, 104, 110, 150)] == [-4, 0, 6, 6]


@pytest.mark.parametrize("i", RULES)
def test_rule_never_sees_the_future(i):
    full, cut = RULES[i](DATA), RULES[i](CUT)
    a, b = full.iloc[:-30].fillna(0).to_numpy(float), cut.fillna(0).to_numpy(float)
    assert abs(a - b).max() < 1e-6


def test_command_line(capsys):
    from algos.cli import find, main

    assert find("42")[0]["id"] == "formula-42"
    assert find("2.50")[0]["name"] == "Long iron condor"
    assert find("covered call")[0]["id"] == "strategy-2.2"
    main(["show", "8.1", "--json"])
    assert json.loads(capsys.readouterr().out)["our_test"]["crypto"]["after_fees"] > 0
    main(["option", "2.50", "--price", "100", "--json"])
    assert json.loads(capsys.readouterr().out)["max_loss"] < 5
    main(["list"])
    assert "101" in capsys.readouterr().out
