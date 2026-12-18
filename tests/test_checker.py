import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from checker import check_password, label


def test_common_password_is_very_weak():
    score, tips = check_password("password")
    assert score == 0
    assert any("common" in t for t in tips)


def test_short_password_is_weak():
    score, _ = check_password("abc")
    assert score <= 1


def test_strong_password():
    score, tips = check_password("Tr0ub4dor&Horse-99")
    assert score == 5
    assert tips == []


def test_label_bounds():
    assert label(-3) == "Very weak"
    assert label(99) == "Very strong"
