import tempfile
import unittest
from pathlib import Path

from note_cli.storage import HASH_LENGTH, add_note, note_hash


class AddNoteTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_note_is_stored_under_hash(self) -> None:
        digest = add_note("Milch kaufen", base_dir=self.base)
        stored = self.base / ".notes" / "db" / digest
        self.assertTrue(stored.is_file())
        self.assertEqual(stored.read_text(encoding="utf-8"), "Milch kaufen")

    def test_hash_has_expected_length_and_matches_helper(self) -> None:
        digest = add_note("Brot kaufen", base_dir=self.base)
        self.assertEqual(len(digest), HASH_LENGTH)
        self.assertEqual(digest, note_hash("Brot kaufen"))

    def test_same_text_yields_same_hash(self) -> None:
        self.assertEqual(note_hash("gleich"), note_hash("gleich"))

    def test_empty_note_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            add_note("   ", base_dir=self.base)
        self.assertFalse((self.base / ".notes" / "db").exists())


if __name__ == "__main__":
    unittest.main()
