from tools.calculator import CalculatorTool
from tools.time import TimeTool
from tools.uuid import UUIDTool
from tools.password import PasswordTool
from tools.hash import HashTool
from tools.system import SystemTool
from tools.clipboard import ClipboardTool
from tools.file import FileTool


class ToolCatalog:
    """
    Stores information about every available tool.
    """

    def __init__(self):
        self.tools = {
            CalculatorTool.name: CalculatorTool(),
            TimeTool.name: TimeTool(),
            UUIDTool.name: UUIDTool(),
            PasswordTool.name: PasswordTool(),
            HashTool.name: HashTool(),
            SystemTool.name: SystemTool(),
            # FileTool is checked before ClipboardTool: FileTool's keywords
            # are longer, more specific phrases ("copy file", "move file"),
            # while ClipboardTool matches on bare "copy". Checking the more
            # specific tool first stops e.g. "copy file a.txt b.txt" from
            # being swallowed by Clipboard's "copy" keyword.
            FileTool.name: FileTool(),
            ClipboardTool.name: ClipboardTool(),
        }

    def all(self):
        return list(self.tools.values())

    def get(self, name: str):
        return self.tools.get(name)