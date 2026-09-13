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
    Parses explicit JARVIS commands.

    Natural-language requests or unformatted text return None
    so execution continues to tools, memory, or LLM providers.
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

    @classmethod
    def parse(cls, text: str | None) -> ParsedCommand | None:
        """
        Parse raw input string into a ParsedCommand.

        Returns None if text is not a valid JCL command or registered alias.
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

        # Short aliases (e.g. 'rf filename.txt', 'md new_dir')
        if command in cls.ALIASES:
            action, resource = cls.ALIASES[command]

            return ParsedCommand(
                action=action,
                resource=resource,
                arguments=arguments,
                alias=command,
            )

        # Full JCL requires: <action> <resource> [arguments]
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