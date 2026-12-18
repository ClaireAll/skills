import argparse
import json
import os
import re
import sqlite3
import sys
from collections import Counter
from contextlib import closing
from pathlib import Path


WORK_ITEM_REFERENCE = re.compile(
    r"https://project\.feishu\.cn/[^/\s]+/issue/detail/([0-9]+)(?![\w-])"
    r"|(?<![\w-])f-([0-9]+)(?![\w-])",
    re.IGNORECASE,
)


def match_sessions(candidates, threads):
    candidate_ids = {candidate["id"] for candidate in candidates}
    title_counts = Counter(candidate["title"].strip() for candidate in candidates)
    unique_titles = {
        candidate["title"].strip(): candidate["id"]
        for candidate in candidates
        if candidate["title"].strip() and title_counts[candidate["title"].strip()] == 1
    }
    matches = set()
    for title, first_message in threads:
        referenced = {
            url_id or key_id
            for url_id, key_id in WORK_ITEM_REFERENCE.findall(first_message or "")
        }
        if len(referenced) == 1:
            matches.update(referenced & candidate_ids)
        elif not referenced and (title or "").strip() in unique_titles:
            matches.add(unique_titles[title.strip()])
    return sorted(matches)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("candidates", type=Path, help="UTF-8 JSON array of id/title objects")
    args = parser.parse_args()
    codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    db_uri = (codex_home / "state_5.sqlite").resolve().as_uri() + "?mode=ro"
    candidates = json.loads(args.candidates.read_text(encoding="utf-8-sig"))
    with closing(sqlite3.connect(db_uri, uri=True)) as db:
        threads = db.execute(
            """
            SELECT COALESCE(NULLIF(TRIM(name), ''), title), first_user_message
            FROM threads
            WHERE id <> ? AND COALESCE(agent_role, '') = ''
            """,
            (os.environ.get("CODEX_THREAD_ID", ""),),
        )
        print(json.dumps(match_sessions(candidates, threads)))


if __name__ == "__main__":
    try:
        main()
    except (OSError, sqlite3.Error, ValueError) as exc:
        sys.exit(f"Unable to match local Codex sessions: {exc}")
