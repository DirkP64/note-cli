# note-cli

Ein kleines Kommandozeilentool zum Speichern, Auflisten und Löschen von Notizen.

## Befehle

| Befehl | Beschreibung |
|---|---|
| `note add <text>` | Speichert die Notiz unter `.notes/db/<hash>` |
| `note list` | Listet alle gespeicherten Notizen mit ihrem Hash auf |
| `note delete <hash>` | Löscht die Notiz mit dem angegebenen Hash |

Der Hash ist die gekürzte SHA-256-Summe des Notiztextes (12 Zeichen).

## Installation

Voraussetzung: Python 3.10 oder neuer.

```bash
pip install -e .
```

## Nutzung

```bash
note add "Einkaufsliste: Milch, Brot"
note list
note delete 3f2a9c1b7d4e
```

Die Notizen werden im Unterordner `.notes/db/` des aktuellen Verzeichnisses gespeichert.

## Lizenz

MIT, siehe [LICENSE](LICENSE).
