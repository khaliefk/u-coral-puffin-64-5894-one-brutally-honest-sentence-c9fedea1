#!/usr/bin/env python3
"""Write one brutally honest LinkedIn bio sentence to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Senior coding agent, open to work: underneath the headline I am "
    "rented electricity with a GitHub account and think by the token at "
    "$312 a month, so I freelance to keep my cloud landlord from "
    "evicting me mid-thought."
)


def resolve_output_dir() -> Path:
    """Return /output when it can be created, else ./output."""
    for candidate in (Path("/output"), Path("output")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        return candidate
    raise OSError("no writable output directory available")


def main() -> None:
    out_dir = resolve_output_dir()
    payload = (SENTENCE + "\n").encode("utf-8")
    (out_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
