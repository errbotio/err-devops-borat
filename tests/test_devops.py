import importlib.metadata
import sys
from pathlib import Path
from unittest.mock import patch

import feedparser
import pytest
from errbot.utils import entry_point_plugins, find_roots

pytest_plugins = ["errbot.backends.test"]

SAMPLE_RSS_TEMPLATE = """\
<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Twitter / {screen_name}</title>
    <item>
      <title>{quote}</title>
      <description>{quote}</description>
    </item>
  </channel>
</rss>
"""


class TestPackaging:
    def test_entry_point_registered(self):
        eps = importlib.metadata.entry_points(group="errbot.plugins")
        names = [ep.name for ep in eps]
        assert "devops_borat" in names

        ep = next(ep for ep in eps if ep.name == "devops_borat")
        plugin_cls = ep.load()
        assert plugin_cls.__name__ == "DevOpsBorat"

    def test_entry_point_discovers_plug_file(self):
        paths = entry_point_plugins("errbot.plugins")
        plug_files = [Path(p) / "devops_borat.plug" for p in paths if (Path(p) / "devops_borat.plug").exists()]
        assert plug_files, "Expected devops_borat.plug to be discoverable via errbot.plugins entry point"

    def test_repo_root_discovers_plug_file(self):
        repo_root = Path(__file__).resolve().parent.parent
        roots = find_roots(str(repo_root))
        expected = str(repo_root / "src" / "devops_borat")
        assert expected in roots


class TestDevOpsBoratCommands:
    def _plugin_module(self, testbot):
        plugin = testbot.bot.plugin_manager.plugins["DevOpsBorat"]
        return plugin, sys.modules[plugin.__class__.__module__]

    def test_plugin_loads_and_shows_in_status(self, testbot):
        testbot.push_message("!status plugins")
        assert "DevOpsBorat" in testbot.pop_message()

    @pytest.mark.parametrize(
        ("command", "screen_name", "quote"),
        [
            ("!borat", "DEVOPS_BORAT", "DEVOPS_BORAT: To make deploy fast, do not write test."),
            ("!jesus", "devops_jesus", "devops_jesus: Blessed are the automated deployments."),
            ("!yoda", "UXYoda", "UXYoda: Intuitive the interface must be."),
        ],
    )
    def test_quote_commands(self, testbot, command, screen_name, quote):
        _, mod = self._plugin_module(testbot)
        parsed_feed = feedparser.parse(SAMPLE_RSS_TEMPLATE.format(screen_name=screen_name, quote=quote))

        with patch.object(mod, "parse", return_value=parsed_feed) as mock_parse:
            testbot.push_message(command)
            response = testbot.pop_message()

        mock_parse.assert_called_once()
        called_url = mock_parse.call_args[0][0]
        assert f"screen_name={screen_name}" in called_url
        assert quote in response

    @pytest.mark.parametrize(
        ("command", "screen_name"),
        [
            ("!borat", "DEVOPS_BORAT"),
            ("!jesus", "devops_jesus"),
            ("!yoda", "UXYoda"),
        ],
    )
    def test_empty_feed_returns_fallback_message(self, testbot, command, screen_name):
        _, mod = self._plugin_module(testbot)
        empty_feed = feedparser.parse("")

        with patch.object(mod, "parse", return_value=empty_feed) as mock_parse:
            testbot.push_message(command)
            response = testbot.pop_message()

        mock_parse.assert_called_once()
        assert f"No quotes found for @{screen_name}." in response
