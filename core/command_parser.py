from dataclasses import dataclass


@dataclass
class ParsedCommand:
    """Represents a structured command parsed from user input."""

    action: str
    resource: str
    arguments: str
    alias: str | None = None


class CommandParser:
    """
    Parses explicit JARVIS commands (JCL - the JARVIS Command Language).

    Three tiers are tried, in order, all of which require the matched
    command to be the START of the input, never merely present inside
    it. This is what stops natural-language sentences that just
    happen to mention a keyword from being misrouted into a tool -
    e.g. "how to copy string to word" never parses, because "how"
    isn't a registered action, alias, or direct command.

      1. Short aliases          - e.g. "rf test.txt", "cp a.txt b.txt"
      2. Full grammar           - "<action> <resource> [arguments]",
                                   e.g. "read file test.txt". Currently
                                   only File/Folder use this shape.
      3. Direct commands        - a fixed 1-2 word phrase that names a
                                   single-purpose tool outright, e.g.
                                   "time", "sha256 hello", "generate
                                   password 16". Used by tools that
                                   don't naturally fit the
                                   action/resource shape (Time, System,
                                   UUID, Password, Hash, Clipboard).

    Tier 2 is checked before tier 3 specifically so that e.g.
    "copy file a.txt b.txt" resolves as File (action=copy,
    resource=file) before "copy" alone gets a chance to match
    Clipboard's direct command entry.

    Natural-language requests or unformatted text return None so
    execution continues to memory/LLM conversation instead of a tool.
    """

    RESOURCE_COMMANDS: dict[str, set[str]] = {
        "file": {
            "read",
            "create",
            "write",
            "append",
            "copy",
            "move",
            "rename",
            "delete",
            "list",
            "search",
            "exists",
            "info",
        },
        "folder": {
            "create",
            "delete",
            "remove",
            "list",
        },
    }

    RESOURCE_SYNONYMS: dict[str, str] = {
        "files": "file",
        "dir": "folder",
        "directory": "folder",
        "directories": "folder",
        "folders": "folder",
    }

    ALIASES: dict[str, tuple[str, str]] = {
        "rf": ("read", "file"),
        "cf": ("create", "file"),
        "wf": ("write", "file"),
        "af": ("append", "file"),
        "cp": ("copy", "file"),
        "mv": ("move", "file"),
        "ren": ("rename", "file"),
        "df": ("delete", "file"),
        "md": ("create", "folder"),
        "rd": ("delete", "folder"),
        "ls": ("list", "folder"),
    }

    # Direct commands: a fixed phrase that names a tool outright,
    # rather than fitting the <action> <resource> shape. Values are
    # the "resource" identity ToolManager maps back to a tool - these
    # aren't real action/resource pairs, just a stable label per tool.
    # Checked as an exact match against the first two words, then the
    # first word, of the input (longest phrase wins).
    DIRECT_COMMANDS: dict[str, str] = {
        # Time
        "time": "time",
        "date": "time",
        "today": "time",
        "day": "time",
        "clock": "time",

        # System
        "system info": "system",
        "system": "system",
        "cpu": "system",
        "memory": "system",
        "ram": "system",
        "disk": "system",
        "battery": "system",
        "hostname": "system",
        "platform": "system",
        "os": "system",

        # UUID
        "generate uuid": "uuid",
        "unique id": "uuid",
        "unique identifier": "uuid",
        "uuid": "uuid",
        "guid": "uuid",

        # Password
        "generate password": "password",
        "strong password": "password",
        "random password": "password",
        "password": "password",

        # Hash
        "hash": "hash",
        "md5": "hash",
        "sha1": "hash",
        "sha224": "hash",
        "sha256": "hash",
        "sha384": "hash",
        "sha512": "hash",

        # Clipboard
        "clear clipboard": "clipboard",
        "clipboard": "clipboard",
        "copy": "clipboard",
        "paste": "clipboard",
    }

    @classmethod
    def parse(cls, text: str | None) -> ParsedCommand | None:
        """
        Parse raw input string into a ParsedCommand.

        Returns None if text is not a valid JCL command, registered
        alias, or direct command.
        """
        if not isinstance(text, str):
            return None

        text = text.strip()

        if not text:
            return None

        # Developer slash commands are handled by CommandHandler
        if text.startswith("/"):
            return None

        parts = text.split(maxsplit=1)
        command = parts[0].lower()
        arguments = parts[1].strip() if len(parts) > 1 else ""

        # Tier 1: short aliases (e.g. 'rf filename.txt', 'md new_dir')
        if command in cls.ALIASES:
            action, resource = cls.ALIASES[command]

            return ParsedCommand(
                action=action,
                resource=resource,
                arguments=arguments,
                alias=command,
            )

        # Tier 2: full JCL requires: <action> <resource> [arguments]
        full_grammar = cls._parse_full_grammar(text)

        if full_grammar is not None:
            return full_grammar

        # Tier 3: direct commands for single-purpose tools
        return cls._parse_direct_command(text)

    @classmethod
    def _parse_full_grammar(cls, text: str) -> ParsedCommand | None:
        parts = text.split(maxsplit=2)

        if len(parts) < 2:
            return None

        action = parts[0].lower()
        raw_resource = parts[1].lower()
        arguments = parts[2].strip() if len(parts) == 3 else ""

        resource = cls.RESOURCE_SYNONYMS.get(raw_resource, raw_resource)
        allowed_actions = cls.RESOURCE_COMMANDS.get(resource)

        if allowed_actions is None:
            return None

        if action not in allowed_actions:
            return None

        return ParsedCommand(
            action=action,
            resource=resource,
            arguments=arguments,
        )

    @classmethod
    def _parse_direct_command(cls, text: str) -> ParsedCommand | None:
        words = text.split()

        if not words:
            return None

        lowered = [w.lower() for w in words]

        if len(lowered) >= 2:
            two_word = f"{lowered[0]} {lowered[1]}"

            if two_word in cls.DIRECT_COMMANDS:
                remainder = text.split(maxsplit=2)
                arguments = remainder[2].strip() if len(remainder) == 3 else ""

                return ParsedCommand(
                    action="run",
                    resource=cls.DIRECT_COMMANDS[two_word],
                    arguments=arguments,
                    alias=two_word,
                )

        one_word = lowered[0]

        if one_word in cls.DIRECT_COMMANDS:
            remainder = text.split(maxsplit=1)
            arguments = remainder[1].strip() if len(remainder) == 2 else ""

            return ParsedCommand(
                action="run",
                resource=cls.DIRECT_COMMANDS[one_word],
                arguments=arguments,
                alias=one_word,
            )

        return None