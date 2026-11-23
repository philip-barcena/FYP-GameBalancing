import pytest

from analysis.metrics import (
    calculate_win_rate,
    calculate_win_rate_deviation,
    calculate_balance_score
)


def test_win_rate():
    assert calculate_win_rate(700, 1000) == 0.7


def test_win_rate_deviation():
    assert calculate_win_rate_deviation(0.7) == pytest.approx(0.2)


def test_balance_score():
    score = calculate_balance_score([0.5, 0.5, 0.5])
    assert score == 0


def test_unbalanced_score():
    score = calculate_balance_score([0.7, 0.5, 0.3])
    assert score > 0
