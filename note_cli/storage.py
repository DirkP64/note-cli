"""Speicherung der Notizen unter .notes/db/<hash>."""

import hashlib
from pathlib import Path

NOTES_SUBDIR = Path(".notes") / "db"
HASH_LENGTH = 12


def note_hash(text: str) -> str:
    """Liefert den gekürzten SHA-256-Hash eines Notiztextes."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:HASH_LENGTH]


def notes_dir(base_dir: Path | None = None) -> Path:
    """Liefert den Ordner für die Notizen relativ zu base_dir (Standard: aktuelles Verzeichnis)."""
    root = base_dir if base_dir is not None else Path.cwd()
    return root / NOTES_SUBDIR


def add_note(text: str, base_dir: Path | None = None) -> str:
    """Speichert eine Notiz und gibt ihren Hash zurück."""
    if not text.strip():
        raise ValueError("Die Notiz darf nicht leer sein.")
    directory = notes_dir(base_dir)
    directory.mkdir(parents=True, exist_ok=True)
    digest = note_hash(text)
    (directory / digest).write_text(text, encoding="utf-8")
    return digest


def list_notes(base_dir: Path | None = None) -> list[tuple[str, str]]:
    """Liefert alle gespeicherten Notizen als Liste von (hash, text), sortiert nach Hash."""
    directory = notes_dir(base_dir)
    if not directory.is_dir():
        return []
    return [
        (path.name, path.read_text(encoding="utf-8"))
        for path in sorted(directory.iterdir())
        if path.is_file()
    ]
