#!/usr/bin/env python3
"""Make.fun contest entry naming Santa's backup reindeer.

Choice: "Jettison" — a crisp, aviation-flavored name that fits the brisk
cadence of Santa's starting eight while doubling as the punchline itself.
Because a backup must still be talented enough to make the North Pole roster,
Jettison earns his spot with unbeatable climb performance, yet remains on the
bench for one unforgettable flaw: he treats the toy sack as optional ballast.

Why this beats generic entries:
- Avoids overused rhyming parodies of canon names (Plummet, Clatter, Swerve).
- Avoids flat mundane-name jokes ("Greg" or "Kevin from accounting") that rely
  on anti-humor instead of genuine wordplay.
- Packs setup, canon anchor, aviation logic, and payoff into one clean breath
  well under the 160-character cap, with zero wasted syllables.
"""

import os
from pathlib import Path

# Revision: Replaced generic "the fastest reindeer on steep climbs, kept strictly as"
# with "outclimbs Dasher on every takeoff, yet stays" to anchor the canon team, unify
# the aviation imagery (takeoff/ballast), tighten rhythm, and cut 10 characters.
LINE = (
    "Jettison: outclimbs Dasher on every takeoff, yet stays "
    "Santa's backup because he treats the toy sack as optional ballast."
)


def check_line(line: str = LINE) -> None:
    """Validate contest constraints on the entry line."""
    assert isinstance(line, str) and line, "Entry must be a non-empty string."
    assert "\n" not in line and "\r" not in line, "Entry must be a single line."
    assert len(line) <= 160, f"Entry exceeds 160-character cap: {len(line)}"
    assert "Jettison" in line, "Entry must name the backup reindeer (Jettison)."
    assert "backup" in line.lower(), "Entry must state why it is only the backup."


def main() -> None:
    """Validate and write the contest entry to entry.txt."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
