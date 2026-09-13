import re
from abc import ABC, abstractmethod


class BaseTool(ABC):
    """
    Base class for every JARVIS tool.
    """

    name = "Unnamed Tool"
    description = ""
    version = "1.0"
    author = "Rajveerr"
    enabled = True

    keywords = ()

    def can_handle(self, text: str) -> bool:
        """
        Default keyword matching.

        Matches on whole words/phrases only (word-boundary regex),
        not raw substrings. This stops keywords from firing inside
        unrelated words, e.g. Time's "day" matching inside "birthday"
        or "today", or System's "os" matching inside "almost".
        """
        text = text.lower()

        return any(
            re.search(rf"\b{re.escape(keyword)}\b", text)
            for keyword in self.keywords
        )

    @abstractmethod
    def execute(self, text: str):
        pass