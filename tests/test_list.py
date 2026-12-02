import tempfile
import unittest
from pathlib import Path

from note_cli.storage import add_note, list_notes, note_hash


class ListNotesTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_empty_when_no_notes_exist(self) -> None:
        self.assertEqual(list_notes(base_dir=self.base), [])

    def test_lists_all_notes_with_hash(self) -> None:
        first = add_note("Milch", base_dir=self.base)
        second = add_note("Brot", base_dir=self.base)
        notes = list_notes(base_dir=self.base)
        self.assertEqual(len(notes), 2)
        self.assertIn((first, "Milch"), notes)
        self.assertIn((second, "Brot"), notes)

    def test_hashes_match_note_hash(self) -> None:
        add_note("Eier", base_dir=self.base)
        ((digest, text),) = list_notes(base_dir=self.base)
        self.assertEqual(digest, note_hash("Eier"))
        self.assertEqual(text, "Eier")


if __name__ == "__main__":
    unittest.main()
