"""File-writing helpers shared by the dataset builders."""
from __future__ import annotations

import csv
import sqlite3
from pathlib import Path


def quote(name: str) -> str:
    """An SQL identifier in double quotes, so names such as users.csv or group are safe."""
    return '"' + name.replace('"', '""') + '"'


def write_database(path: Path, tables: list) -> None:
    """Create a new SQLite file. `tables` is a list of (table name, [(column, declared type), ...], rows)."""
    if path.exists():
        path.unlink()
    con = sqlite3.connect(str(path))
    try:
        for name, columns, rows in tables:
            declared = ", ".join((quote(col) + " " + kind).strip() for col, kind in columns)
            con.execute("CREATE TABLE %s (%s)" % (quote(name), declared))
            con.executemany("INSERT INTO %s VALUES (%s)" % (quote(name), ",".join("?" * len(columns))), rows)
        con.commit()
    finally:
        con.close()


def write_csv(path: Path, header: list, rows: list) -> None:
    """Write one CSV file with a header row. None becomes an empty field."""
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows([["" if value is None else value for value in row] for row in rows])
