import argparse
import sys

from note_cli import __version__

from note_cli.storage import add_note, delete_note
from note_cli.storage import add_note, list_notes


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="note",
        description="Notizen speichern, auflisten und löschen.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", metavar="<befehl>")

    add_parser = subparsers.add_parser("add", help="Notiz speichern")
    add_parser.add_argument("text", nargs="+", help="Text der Notiz")

    delete_parser = subparsers.add_parser("delete", help="Notiz anhand ihres Hashes löschen")
    delete_parser.add_argument("hash", help="Hash der Notiz")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help(sys.stdout)
        return 0

    if args.command == "add":
        try:
            digest = add_note(" ".join(args.text))
        except ValueError as error:
            print(f"Fehler: {error}", file=sys.stderr)
            return 1
        print(f"Notiz gespeichert: {digest}")
        return 0

    if args.command == "delete":
        try:
            delete_note(args.hash)
        except (ValueError, FileNotFoundError) as error:
            print(f"Fehler: {error}", file=sys.stderr)
            return 1
        print(f"Notiz gelöscht: {args.hash}")
        return 0

    return 1
