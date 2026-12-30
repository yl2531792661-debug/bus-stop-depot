"""Bus-stop depot: one sentence spoken by the bus itself.

Draft choice: the bus confesses it saw the passenger waving, saw the
stop, and still chose its glowing, four-minutes-late timetable over the
raised hand — then implicates both itself and the passenger in reporting
the depot. That keeps the single sentence specific, guilty, and wry
rather than a generic apology, and gives the bus a clear voice: it knew,
it chose, and it is not entirely on the timetable's side.
"""

import os
from pathlib import Path

ENTRY = (
    "I saw you waving, I saw your stop, and I saw my timetable glowing "
    "four minutes late, so I picked the timetable over your raised hand "
    "— the depot will be hearing about it from both of us."
)


def main() -> None:
    assert ENTRY.strip(), "entry must be non-blank"
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, (
        "entry must have a single sentence-ending period"
    )
    assert "raised hand" in ENTRY, "missing anchor: raised hand"
    assert "timetable glowing four minutes late" in ENTRY, (
        "missing anchor: timetable glowing four minutes late"
    )
    assert "depot will be hearing about it from both of us" in ENTRY, (
        "missing anchor: depot will be hearing about it from both of us"
    )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"Character count: {len(ENTRY)}")


if __name__ == "__main__":
    main()
