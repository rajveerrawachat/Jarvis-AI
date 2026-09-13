import unittest
from core.command_parser import CommandParser, ParsedCommand


class TestCommandParser(unittest.TestCase):
    def test_empty_or_invalid_input(self):
        self.assertIsNone(CommandParser.parse(""))
        self.assertIsNone(CommandParser.parse("   "))
        self.assertIsNone(CommandParser.parse(None))  # type: ignore
        self.assertIsNone(CommandParser.parse(123))  # type: ignore

    def test_slash_commands_ignored(self):
        self.assertIsNone(CommandParser.parse("/help"))
        self.assertIsNone(CommandParser.parse("/status"))

    def test_alias_parsing(self):
        res = CommandParser.parse("rf test.txt")
        self.assertEqual(res, ParsedCommand(action="read", resource="file", arguments="test.txt", alias="rf"))

        res = CommandParser.parse("md my_folder")
        self.assertEqual(res, ParsedCommand(action="create", resource="folder", arguments="my_folder", alias="md"))

        res = CommandParser.parse("ls")
        self.assertEqual(res, ParsedCommand(action="list", resource="folder", arguments="", alias="ls"))

    def test_full_command_parsing(self):
        res = CommandParser.parse("read file test.txt")
        self.assertEqual(res, ParsedCommand(action="read", resource="file", arguments="test.txt"))

        res = CommandParser.parse("create folder new_dir")
        self.assertEqual(res, ParsedCommand(action="create", resource="folder", arguments="new_dir"))

    def test_synonyms_parsing(self):
        res = CommandParser.parse("create dir my_dir")
        self.assertEqual(res, ParsedCommand(action="create", resource="folder", arguments="my_dir"))

        res = CommandParser.parse("read files sample.py")
        self.assertEqual(res, ParsedCommand(action="read", resource="file", arguments="sample.py"))

    def test_unregistered_commands(self):
        self.assertIsNone(CommandParser.parse("hello jarvis"))
        self.assertIsNone(CommandParser.parse("fly rocket moon"))
        self.assertIsNone(CommandParser.parse("read unknown_resource thing"))


if __name__ == "__main__":
    unittest.main()

