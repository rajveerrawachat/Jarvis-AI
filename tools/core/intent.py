"""
Lightweight intent gate.

Runs BEFORE any tool's can_handle() is checked, so that natural-language
questions or statements which merely happen to mention a tool's keyword
(e.g. "how to copy string to word") are not misrouted into that tool.
Tools should only ever see input that at least looks like a direct
command, not conversational text about the same topic.

This is a heuristic, not a full parser. It intentionally errs on the
side of treating anything question-shaped as conversation, even if
that means a few legitimate "what time is it"-style queries fall
through to the AI brain instead of the deterministic tool. That
trade-off is the point: false positives here have historically
hijacked entire turns (see ClipboardTool matching "how to copy string
to word"), which is worse than occasionally answering a simple factual
question via the LLM instead of a tool.
"""

_QUESTION_STARTERS = (
    "how", "what", "why", "when", "where", "who", "which", "whose",
    "is", "are", "was", "were",
    "do", "does", "did",
    "can", "could", "would", "should", "will", "shall", "may", "might",
)


def looks_like_command(text: str) -> bool:
    stripped = text.strip()

    if not stripped:
        return False

    if stripped.endswith("?"):
        return False

    first_word = stripped.split(maxsplit=1)[0].lower().strip(",.!")

    if first_word in _QUESTION_STARTERS:
        return False

    return True