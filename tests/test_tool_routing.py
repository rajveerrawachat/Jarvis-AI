"""
Tests for the tool-routing fixes:

  1. tools/core/intent.py   - the command/statement intent gate
  2. tools/core/base.py     - word-boundary keyword matching
  3. tools/core/catalog.py  - File-before-Clipboard precedence
  4. tools/file.py          - the missing-comma keyword bug

Run with:
    python -m unittest tests/test_tool_routing.py -v
"""

import unittest

from tools.core.intent import looks_like_command
from tools.core.base import BaseTool
from tools.file import FileTool
from tools.core.manager import ToolManager


class DummyTool(BaseTool):
    """
    Minimal concrete tool used to test BaseTool.can_handle() in
    isolation, without pulling in real dependencies (pyperclip,
    psutil, click) that the real tools need.
    """

    name = "Dummy"
    keywords = ("day", "os", "copy")

    def execute(self, text: str) -> str:
        return "handled"


# --------------------------------------------------------------------
# 1. Intent gate: is this even shaped like a command?
# --------------------------------------------------------------------
class TestLooksLikeCommand(unittest.TestCase):

    def test_empty_input_is_not_a_command(self):
        self.assertFalse(looks_like_command(""))
        self.assertFalse(looks_like_command("   "))

    def test_questions_are_not_commands(self):
        self.assertFalse(looks_like_command("how to copy string to word"))
        self.assertFalse(looks_like_command("what time is it"))
        self.assertFalse(looks_like_command("is the battery charged"))
        self.assertFalse(looks_like_command("what's my cpu usage?"))
        self.assertFalse(looks_like_command("can you copy this for me"))

    def test_direct_commands_are_commands(self):
        self.assertTrue(looks_like_command("copy file a.txt b.txt"))
        self.assertTrue(looks_like_command("copy this text"))
        self.assertTrue(looks_like_command("time"))
        self.assertTrue(looks_like_command("cpu"))
        self.assertTrue(looks_like_command("clear clipboard"))

    def test_statements_that_are_not_questions_still_pass_the_gate(self):
        # The gate only filters question-shaped input; it does not
        # by itself prevent every false positive (see word-boundary
        # tests below for the rest of the story).
        self.assertTrue(looks_like_command("note it's my birthday today"))


# --------------------------------------------------------------------
# 2. Word-boundary keyword matching on BaseTool.can_handle()
# --------------------------------------------------------------------
class TestCanHandleWordBoundaries(unittest.TestCase):

    def setUp(self):
        self.tool = DummyTool()

    def test_matches_standalone_keyword(self):
        self.assertTrue(self.tool.can_handle("day"))
        self.assertTrue(self.tool.can_handle("what a day"))
        self.assertTrue(self.tool.can_handle("copy this"))

    def test_does_not_match_keyword_hidden_inside_another_word(self):
        self.assertFalse(self.tool.can_handle("birthday"))
        self.assertFalse(self.tool.can_handle("today"))
        self.assertFalse(self.tool.can_handle("almost done"))
        self.assertFalse(self.tool.can_handle("closet"))

    def test_case_insensitive(self):
        self.assertTrue(self.tool.can_handle("COPY this"))


# --------------------------------------------------------------------
# 3. FileTool keyword integrity (the missing-comma bug)
# --------------------------------------------------------------------
class TestFileToolKeywords(unittest.TestCase):

    def test_ren_and_copy_file_are_separate_keywords(self):
        # Before the fix, the missing comma silently concatenated
        # these into one unusable string: "rencopy file".
        self.assertIn("ren", FileTool.keywords)
        self.assertIn("copy file", FileTool.keywords)
        self.assertNotIn("rencopy file", FileTool.keywords)

    def test_rename_command_is_recognized(self):
        tool = FileTool()
        self.assertTrue(tool.can_handle("ren old.txt new.txt"))
        self.assertTrue(tool.can_handle("rename file old.txt new.txt"))

    def test_copy_file_command_is_recognized(self):
        tool = FileTool()
        self.assertTrue(tool.can_handle("copy file a.txt b.txt"))
        self.assertTrue(tool.can_handle("cp a.txt b.txt"))


# --------------------------------------------------------------------
# 4. End-to-end routing precedence (File before Clipboard) via the
#    real ToolManager + ToolCatalog. Requires the project's actual
#    dependencies (pyperclip, psutil, click) to be installed, since
#    importing the catalog imports every real tool.
# --------------------------------------------------------------------
class TestToolManagerRouting(unittest.TestCase):

    def setUp(self):
        self.manager = ToolManager()

    def test_copy_file_routes_to_file_tool_not_clipboard(self):
        tool, response = self.manager.process("copy file a.txt b.txt")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "File")

    def test_cp_alias_routes_to_file_tool(self):
        tool, response = self.manager.process("cp a.txt b.txt")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "File")

    def test_plain_copy_still_routes_to_clipboard(self):
        tool, response = self.manager.process("copy this text to clipboard")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "Clipboard")

    def test_question_mentioning_copy_is_not_routed_to_any_tool(self):
        # The reported bug: "how to copy string to word" used to be
        # swallowed by ClipboardTool's generic help message.
        tool, response = self.manager.process("how to copy string to word")
        self.assertIsNone(tool)
        self.assertIsNone(response)

    def test_question_mentioning_battery_is_not_routed_to_system_tool(self):
        tool, response = self.manager.process("is the battery charged")
        self.assertIsNone(tool)
        self.assertIsNone(response)

    def test_bare_time_command_still_routes_to_time_tool(self):
        tool, response = self.manager.process("time")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "Time")

    def test_hash_command_routes_to_hash_tool_and_computes(self):
        tool, response = self.manager.process("sha256 hello")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "Hash Generator")
        self.assertIn("SHA256", response)

    def test_password_length_argument_is_respected(self):
        tool, response = self.manager.process("generate password 20")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "Password Generator")
        self.assertIn("(20 characters)", response)

    def test_uuid_direct_command_routes_to_uuid_tool(self):
        tool, response = self.manager.process("generate uuid")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "UUID")

    def test_calculator_still_bypasses_jcl_entirely(self):
        tool, response = self.manager.process("12 * (4 + 1)")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.name, "Calculator")
        self.assertEqual(response, "60")

    def test_conversational_sentence_with_no_keyword_falls_through(self):
        tool, response = self.manager.process("tell me a joke")
        self.assertIsNone(tool)
        self.assertIsNone(response)


if __name__ == "__main__":
    unittest.main()