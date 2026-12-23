"""Build the included case studies or compare two normalized CSV files."""

import argparse
from pathlib import Path
from .report import audit, build, check_inputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for op in ("build", "verify", "audit"):
        command = sub.add_parser(op)
        if op == "audit":
            command.add_argument("log", type=Path)
            command.add_argument("archive", type=Path)
        else:
            command.add_argument("--data", type=Path, default=Path("data"))
        if op != "verify":
            command.add_argument(
                "--out",
                type=Path,
                default=Path("reports" if op == "build" else "build/audit"),
            )
    args = parser.parse_args()
    try:
        if args.action == "verify":
            check_inputs(args.data)
            print("Data checksums OK")
        elif args.action == "build":
            for row in build(args.data, args.out):
                if row["metric"] == "latitude":
                    print(
                        row["voyage"],
                        row["start"],
                        "n =",
                        row["n"],
                        "same / +1 day (km):",
                        round(row["same"], 2),
                        round(row["plus"], 2),
                    )
            print((args.out / "index.html").resolve())
        else:
            matches, gaps, _ = audit(args.log, args.archive, args.out)
            print(
                len(matches),
                "common voyage labels,",
                len(gaps),
                "gaps.",
                args.out.resolve(),
            )
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
