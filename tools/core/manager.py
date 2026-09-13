from core.command_parser import CommandParser
from tools.core.catalog import ToolCatalog


class ToolManager:
    """
    Routes user input to a tool via JCL (CommandParser) - one unified
    path for every tool, replacing the old per-tool keyword scan.
    """

    # Maps a parsed command's resource to the owning tool's .name.
    # "file" and "folder" both resolve to FileTool, which handles
    # both resource types.
    RESOURCE_TOOL_MAP = {
        "file": "File",
        "folder": "File",
        "time": "Time",
        "system": "System",
        "uuid": "UUID",
        "password": "Password Generator",
        "hash": "Hash Generator",
        "clipboard": "Clipboard",
    }

    def __init__(self):
        self.catalog = ToolCatalog()

    def process(self, text: str):
        """
        Route input to a tool, or (None, None) to fall through to
        conversation (memory/LLM).

        Calculator is special-cased outside JCL: arithmetic
        expressions like "12 * (4 + 1)" don't fit the
        <action> <resource> [arguments] shape JCL parses, and
        Calculator's own can_handle() is already a strict,
        false-positive-safe check (the whole input must consist only
        of digits/operators), so it's checked first as a fast path.

        Every other tool is reached exclusively through
        CommandParser: an alias, full JCL grammar, or a registered
        direct-command phrase. If none of those match, the input
        falls through to conversation rather than being guessed at
        via loose keyword matching - this is what stops something
        like "how to copy string to word" from being misrouted into
        Clipboard.
        """

        calculator = self.catalog.get("Calculator")

        if calculator and calculator.enabled and calculator.can_handle(text):
            return calculator, calculator.execute(text)

        parsed = CommandParser.parse(text)

        if parsed is None:
            return None, None

        tool_name = self.RESOURCE_TOOL_MAP.get(parsed.resource)
        tool = self.catalog.get(tool_name) if tool_name else None

        if tool is None or not tool.enabled:
            return None, None

        return tool, tool.execute(text)

    def list_tools(self):
        return self.catalog.all()