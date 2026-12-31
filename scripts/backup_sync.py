#!/usr/bin/env python3
"""
Export a structured Google Sheet tracker to a dated local .xlsx backup and
snapshot key configuration/rubric files so workflow state is never lost.

Configuration (via environment variables — never hardcode IDs in source control):
    TRACKER_SPREADSHEET_ID   Google Sheets spreadsheet ID to export
    AGENT_BASE_DIR           Workspace directory containing config files (defaults to cwd)
    SNAPSHOT_FILES           Optional comma-separated filenames to snapshot

Usage:
    python scripts/backup_sync.py
"""

import datetime
import os
import shutil
import subprocess
import sys


def main():
    spreadsheet_id = os.environ.get("TRACKER_SPREADSHEET_ID", "").strip()
    if not spreadsheet_id:
        print("ERROR: Set TRACKER_SPREADSHEET_ID in your environment.", file=sys.stderr)
        sys.exit(1)

    base_dir = os.environ.get("AGENT_BASE_DIR", os.getcwd())
    backup_dir = os.path.join(base_dir, "backups")
    today = datetime.date.today().isoformat()
    os.makedirs(backup_dir, exist_ok=True)

    dated_xlsx = os.path.join(backup_dir, f"tracker_backup_{today}.xlsx")
    latest_xlsx = os.path.join(backup_dir, "tracker_backup_latest.xlsx")

    cmd = [
        "gsheets",
        "readonly",
        "export",
        spreadsheet_id,
        dated_xlsx,
        "--format",
        "xlsx",
    ]
    print("Exporting tracker backup:", " ".join(cmd))
    res = subprocess.run(cmd, capture_output=True, text=True, shell=(os.name == "nt"))
    if res.returncode != 0 or not os.path.isfile(dated_xlsx) or os.path.getsize(dated_xlsx) == 0:
        print("ERROR: gsheets export failed.", file=sys.stderr)
        print("STDOUT:", res.stdout, file=sys.stderr)
        print("STDERR:", res.stderr, file=sys.stderr)
        sys.exit(1)

    print(f"Saved Excel backup: {dated_xlsx} ({os.path.getsize(dated_xlsx):,} bytes)")
    try:
        shutil.copy2(dated_xlsx, latest_xlsx)
        print(f"Updated latest copy: {latest_xlsx}")
    except PermissionError:
        print(f"WARN: {latest_xlsx} is currently open/locked; dated backup is up to date.")

    snap_env = os.environ.get("SNAPSHOT_FILES", "governance_rubric.md")
    snap_dir = os.path.join(backup_dir, "snapshots", today)
    os.makedirs(snap_dir, exist_ok=True)
    for fname in [x.strip() for x in snap_env.split(",") if x.strip()]:
        src = os.path.join(base_dir, fname)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(snap_dir, os.path.basename(fname)))
            print(f"Backed up: {fname} -> {snap_dir}")

    print("Backup completed successfully.")


if __name__ == "__main__":
    main()
