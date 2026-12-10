"""Tests for the server rules."""

from rules import RULES, RULES_INTRO, RULES_TITLE


def test_rules_have_content():
    assert RULES
    assert all(isinstance(rule, str) and rule.strip() for rule in RULES)


def test_rules_title_and_intro():
    assert RULES_TITLE.strip()
    assert RULES_INTRO.strip()
