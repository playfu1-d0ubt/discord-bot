"""Tests for the Discord bot helpers."""

from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest

import bot as bot_module


class FixedDatetime(datetime):
    """A datetime whose now() never moves, so uptime tests are exact."""

    @classmethod
    def now(cls, tz=None):
        return datetime(2026, 1, 1, 12, 0, 0, tzinfo=UTC)


@pytest.fixture
def frozen_clock(monkeypatch):
    """Freeze the bot's clock at noon and let a test set the start time."""
    monkeypatch.setattr(bot_module, "datetime", FixedDatetime)

    def set_started(seconds_ago):
        monkeypatch.setattr(
            bot_module,
            "start_time",
            FixedDatetime(2026, 1, 1, 12, 0, 0, tzinfo=UTC)
            - timedelta(seconds=seconds_ago),
        )

    return set_started


@pytest.mark.parametrize(
    ("seconds", "expected"),
    [
        (5, "5s"),
        (65, "1m 5s"),
        (3725, "1h 2m 5s"),
        (90065, "1d 1h 1m 5s"),
    ],
)
def test_format_uptime(frozen_clock, seconds, expected):
    frozen_clock(seconds)
    assert bot_module.format_uptime() == expected


def test_latency_ms_rounds_to_milliseconds(monkeypatch):
    monkeypatch.setattr(bot_module, "bot", SimpleNamespace(latency=0.042))
    assert bot_module.latency_ms() == "42 ms"


def test_latency_ms_unknown_before_connecting(monkeypatch):
    monkeypatch.setattr(bot_module, "bot", SimpleNamespace(latency=float("nan")))
    assert bot_module.latency_ms() == "unknown"


def test_help_categories_list_real_commands():
    names = {command.name for command in bot_module.bot.commands}
    listed = {name for names in bot_module.HELP_CATEGORIES.values() for name in names}
    assert listed <= names


def test_help_describe_makes_one_line():
    command = SimpleNamespace(name="roll", signature="[dice]", short_doc="Roll dice")
    assert bot_module.EmbedHelp.describe(command, "!") == "`!roll [dice]` - Roll dice"
