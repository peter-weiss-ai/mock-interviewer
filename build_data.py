#!/usr/bin/env python3
"""Build every practice dataset under data/ from the seeded generators in builders/.

    python3 build_data.py                    # build everything into ./data
    python3 build_data.py --only payments    # rebuild one dataset
    python3 build_data.py --list             # show the datasets and which sessions use them
    python3 build_data.py --check            # compare what is on disk with a fresh build, change nothing

Standard library only. The generators are deterministic: the same seeds give the same rows on every supported
Python version, so the numbers quoted in the sessions stay true. Each dataset is built in a temporary folder
and swapped into place only when it is complete, so an interrupted build never leaves a half-written dataset.

Layout of one dataset:
    data/<name>/data.db        SQLite database: what SQL parts query, and where the screen reads first rows from
    data/<name>/files/*.csv    only for datasets that Python parts read
    data/<name>/.mock-interviewer-dataset   marks a folder this script built; a rebuild replaces only such folders

--out never replaces a folder it did not build, and it refuses your home folder or any folder above it.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

from builders import assistant_app, grocery_app, kitchen_store, payments, ride_hailing, workout_app

HERE = Path(__file__).resolve().parent
DEFAULT_OUT = HERE / "data"
MARKER = ".mock-interviewer-dataset"  # written into every dataset folder built here; only those are ever replaced

# name -> (builder, one-line description)
DATASETS = {
    "assistant-app": (assistant_app.build, "study-help chat app: users and chat sessions"),
    "kitchen-store": (kitchen_store.build, "online kitchen store: customers, orders, products, profile updates"),
    "workout-app": (workout_app.build, "home-workout app: users and events"),
    "workout-app-files": (workout_app.build_files, "the workout-app rows as CSV files for the Python drills"),
    "grocery-app": (grocery_app.build, "grocery delivery app: CSV files for the pandas and statistics sessions"),
    "payments": (payments.build, "card payments: merchants, plan history, transactions"),
    "ride-hailing": (ride_hailing.build, "ride-hailing in four cities: drivers, fleets, trips"),
}


class Refused(Exception):
    """A folder is in the way that this script did not build, so it will not replace it."""


def check_replaceable(final: Path) -> None:
    """Raise Refused unless `final` is missing, an empty folder, or a dataset folder this script built (it has MARKER).

    A rebuild deletes the old folder, so a folder that only happens to share a dataset's name (a payments/ folder of
    your own under the --out folder, say) is never touched.
    """
    if final.is_symlink() or (final.exists() and not final.is_dir()):
        raise Refused("%s exists and is not a folder this script built; move it or choose another --out" % final)
    if final.is_dir() and not (final / MARKER).is_file() and any(final.iterdir()):
        raise Refused("%s exists and was not built by build_data.py (it has no %s file), so it is left alone. "
                      "Move it or choose another --out." % (final, MARKER))


def build_dataset(name: str, out_root: Path) -> str:
    """Build one dataset into out_root/<name> and return the builder's summary line. Raises Refused, writing nothing,
    when out_root/<name> is something this script did not build."""
    builder = DATASETS[name][0]
    final = out_root / name
    check_replaceable(final)
    out_root.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".building-%s-" % name, dir=str(out_root)))
    try:
        summary = builder(staging)
        (staging / MARKER).write_text("Built by build_data.py. A rebuild deletes and replaces this whole folder.\n",
                                      encoding="utf-8")
        check_replaceable(final)  # once more, in case something appeared there during the build
        if final.exists():
            shutil.rmtree(final)
        os.replace(staging, final)
    finally:
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)
    return summary


def table_names(db: Path) -> list:
    con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        return [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")]
    finally:
        con.close()


def table_contents(db: Path, table: str):
    """(columns as [name, declared type], rows in insertion order) for one table."""
    con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        quoted = '"' + table.replace('"', '""') + '"'
        columns = [[r[1], r[2]] for r in con.execute("PRAGMA table_info(%s)" % quoted)]
        rows = [list(r) for r in con.execute("SELECT * FROM %s ORDER BY rowid" % quoted)]
        return columns, rows
    finally:
        con.close()


def dataset_contents(folder: Path) -> dict:
    """Everything in one dataset as plain Python values: {"tables": {name: [columns, rows]}, "files": {name: rows}}."""
    out = {"tables": {}, "files": {}}
    db = folder / "data.db"
    if db.exists():
        for table in table_names(db):
            out["tables"][table] = list(table_contents(db, table))
    files = folder / "files"
    if files.is_dir():
        for path in sorted(files.glob("*.csv")):
            with path.open(newline="", encoding="utf-8") as handle:
                out["files"][path.name] = list(csv.reader(handle))
    return out


def dataset_digest(folder: Path) -> str:
    """A hash of the dataset's rows (not of its bytes: SQLite writes its own version number into the file header)."""
    text = json.dumps(dataset_contents(folder), sort_keys=True, ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("ascii")).hexdigest()


def sessions_using(name: str) -> list:
    """Ids of the sessions whose file names this dataset."""
    out = []
    for path in sorted((HERE / "sessions").glob("*.json")):
        try:
            if json.loads(path.read_text(encoding="utf-8")).get("dataset") == name:
                out.append(path.stem)
        except (OSError, ValueError):
            continue
    return out


def check(names: list, out_root: Path) -> int:
    """Compare each dataset on disk with a fresh build in a temporary folder. Returns the number that differ."""
    bad = 0
    with tempfile.TemporaryDirectory(prefix="mock-interviewer-check-") as tmp:
        for name in names:
            on_disk = out_root / name
            if not on_disk.is_dir():
                print("%-18s missing: run python3 build_data.py" % name)
                bad += 1
                continue
            build_dataset(name, Path(tmp))
            same = dataset_digest(on_disk) == dataset_digest(Path(tmp) / name)
            print("%-18s %s" % (name, "matches a fresh build" if same else "DIFFERS from a fresh build"))
            bad += 0 if same else 1
    return bad


def shown(path: Path) -> str:
    """The path relative to the current folder when it is inside it, otherwise in full."""
    try:
        return str(path.relative_to(Path.cwd().resolve())) or "."
    except ValueError:
        return str(path)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Build the practice datasets (SQLite databases and CSV files) under data/.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="folder to build into (default: data/ next to this script)")
    parser.add_argument("--only", nargs="+", metavar="NAME", help="build only these datasets")
    parser.add_argument("--list", action="store_true", help="list the datasets and the sessions that use them, then exit")
    parser.add_argument("--check", action="store_true", help="compare the datasets on disk with a fresh build; exit 1 if any differ")
    args = parser.parse_args(argv)

    if args.list:
        for name, (_, about) in DATASETS.items():
            print("%-18s %s" % (name, about))
            used_by = sessions_using(name)
            print("%-18s used by: %s" % ("", ", ".join(used_by) if used_by else "(no session)"))
        return 0

    names = args.only or list(DATASETS)
    unknown = [n for n in names if n not in DATASETS]
    if unknown:
        parser.error("unknown dataset %s (choose from: %s)" % (", ".join(unknown), ", ".join(DATASETS)))

    out_root = args.out.resolve()
    if args.check:
        return 1 if check(names, out_root) else 0
    home = Path.home().resolve()
    if home == out_root or out_root in home.parents:
        parser.error("--out %s is your home folder or a folder above it; give a folder of its own, such as the "
                     "default data/" % args.out)

    try:
        for name in names:
            print("%-18s %s" % (name, build_dataset(name, out_root)))
    except Refused as err:
        print("Not built: %s" % err, file=sys.stderr)
        return 1
    except OSError as err:
        print("Could not write to %s: %s" % (shown(out_root), err), file=sys.stderr)
        return 1
    print("Built %d dataset%s in %s" % (len(names), "" if len(names) == 1 else "s", shown(out_root)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
