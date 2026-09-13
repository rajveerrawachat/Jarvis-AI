from tools.core.catalog import ToolCatalog
from tools.core.intent import looks_like_command


class ToolManager:
    def __init__(self):
        self.catalog = ToolCatalog()

    def process(self, text: str):
        """
        Try every enabled tool until one claims the request.
        """

        # Parse the shape of the input first: only text that actually
        # looks like a command is offered to tools at all. Questions
        # and statements skip tool routing entirely and fall through
        # to conversation, even if they happen to mention a keyword.
        if not looks_like_command(text):
            return None, None

        for tool in self.catalog.all():

            if not tool.enabled:
                continue

            handled = tool.can_handle(text)

            # Uncomment while debugging routing issues.
            # print(f"[ToolManager] {tool.name}: {handled}")

            if handled:
                response = tool.execute(text)
                return tool, response

        return None, None

    def list_tools(self):
        return self.catalog.all()

    # def debug(self, text: str):
    #     """
    #     Shows which tools match a given command.
    #     Useful for debugging routing problems.
    #     """

    #     print(f"\nInput: {text}\n")

    #     for tool in self.catalog.all():
    #         print(
    #             f"{tool.name:<15} "
    #             f"{'Enabled' if tool.enabled else 'Disabled':<10} "
    #             f"Match = {tool.can_handle(text)}"
    #         )