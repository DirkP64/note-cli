import tempfile
import unittest
from pathlib import Path

from note_cli.storage import add_note, delete_note, note_hash


class DeleteNoteTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_delete_removes_only_the_given_note(self) -> None:
        keep = add_note("bleibt", base_dir=self.base)
        remove = add_note("wird gelöscht", base_dir=self.base)
        delete_note(remove, base_dir=self.base)
        db = self.base / ".notes" / "db"
        self.assertFalse((db / remove).exists())
        self.assertEqual((db / keep).read_text(encoding="utf-8"), "bleibt")
        self.assertEqual(remove, note_hash("wird gelöscht"))

    def test_delete_unknown_hash_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            delete_note("doesnotexist", base_dir=self.base)

    def test_delete_rejects_path_traversal(self) -> None:
        with self.assertRaises(ValueError):
            delete_note("../secret", base_dir=self.base)


if __name__ == "__main__":
    unittest.main()
