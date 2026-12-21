"""Point d'entrée CLI : python -m traces."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from traces.check import CheckError, check_directory
from traces.ots import OtsError, stamp_directory, upgrade_directory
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
    stamp.add_argument("directory", help="Dossier de projet à estampiller.")

    upgrade = subparsers.add_parser(
        "upgrade",
        help="Mettre à niveau les preuves OpenTimestamps incomplètes.",
    )
    upgrade.add_argument("directory", help="Dossier contenant les fichiers .ots.")

    check = subparsers.add_parser(
        "check",
        help="Contrôler hors ligne l'intégrité des traces et des preuves.",
    )
    check.add_argument("directory", help="Racine du dépôt (.) ou dossier à contrôler.")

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

    if args.command == "stamp":
        try:
            stamp_directory(Path(args.directory))
        except OtsError as exc:
            print(f"Erreur stamp : {exc}", file=sys.stderr)
            return 1
        return 0

    if args.command == "upgrade":
        try:
            report = upgrade_directory(Path(args.directory))
        except OtsError as exc:
            print(f"Erreur upgrade : {exc}", file=sys.stderr)
            return 1
        print(
            "upgraded={upgraded} already_complete={already_complete} "
            "pending={pending} errors={errors}".format(
                upgraded=len(report["upgraded"]),
                already_complete=len(report["already_complete"]),
                pending=len(report["pending"]),
                errors=len(report["errors"]),
            )
        )
        return 1 if report["errors"] else 0

    if args.command == "check":
        try:
            check_directory(Path(args.directory))
        except CheckError as exc:
            print(f"Erreur check : {exc}", file=sys.stderr)
            return 1
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
