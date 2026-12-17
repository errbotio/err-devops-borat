from random import choice

from errbot import BotPlugin, botcmd
from feedparser import parse

FEED_URL_TEMPLATE = "https://api.twitter.com/1/statuses/user_timeline.rss?screen_name={screen_name}"


class DevOpsBorat(BotPlugin):
    """Quotes from various dev humour related twitter accounts."""

    def _random_quote(self, screen_name: str) -> str:
        feed = parse(FEED_URL_TEMPLATE.format(screen_name=screen_name))
        items = feed.get("entries", []) if isinstance(feed, dict) else getattr(feed, "entries", [])
        if not items:
            return f"No quotes found for @{screen_name}."
        entry = choice(items)
        if isinstance(entry, dict):
            return entry.get("description", "")
        return getattr(entry, "description", "")

    @botcmd
    def borat(self, mess, args):
        """Random quotes from the DEVOPS_BORAT twitter account."""
        return self._random_quote("DEVOPS_BORAT")

    @botcmd
    def jesus(self, mess, args):
        """Random quotes from the devops_jesus twitter account."""
        return self._random_quote("devops_jesus")

    @botcmd
    def yoda(self, mess, args):
        """Random quotes from the UXYoda twitter account."""
        return self._random_quote("UXYoda")
