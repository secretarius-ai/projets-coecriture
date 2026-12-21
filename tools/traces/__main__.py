"""Point d'entrée CLI : python -m traces."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from traces.prepare import PrepareError, prepare_traces


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="traces",
        description="Préparer, horodater et contrôler les traces de coécriture.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    prepare = subparsers.add_parser(
        "prepare",
        help="Construire le dossier de traces expurgées à partir d'un manifeste local.",
    )
    prepare.add_argument("--manifest", required=True, help="Chemin du manifeste JSON.")
    prepare.add_argument("--out", required=True, help="Dossier de sortie des traces.")

    stamp = subparsers.add_parser(
        "stamp",
        help="Horodater les fichiers de traces Markdown avec OpenTimestamps.",
    )
    stamp.add_argument("directory", help="Dossier de traces à estampiller.")

    upgrade = subparsers.add_parser(
        "upgrade",
        help="Mettre à niveau les preuves OpenTimestamps incomplètes.",
    )
    upgrade.add_argument("directory", help="Dossier contenant les fichiers .ots.")

    check = subparsers.add_parser(
        "check",
        help="Contrôler hors ligne l'intégrité des traces et des preuves.",
    )
    check.add_argument("directory", help="Dossier textes/ à contrôler.")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "prepare":
        try:
            prepare_traces(Path(args.manifest), Path(args.out))
        except PrepareError as exc:
            print(f"Erreur prepare : {exc}", file=sys.stderr)
            return 1
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
