"""Read ODI scorecards from a Cricsheet JSON ZIP or an extracted folder."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile


def options():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Cricsheet ODI JSON ZIP or folder")
    parser.add_argument("--test", action="store_true", help="Use held-out matches")
    parser.add_argument("-o", "--output", type=Path, help="Where to save the report")
    args = parser.parse_args()
    if args.output is None:
        args.output = Path("test.json" if args.test else "development.json")
    if args.output.suffix.lower() != ".json" or args.output.resolve() == args.input.resolve():
        parser.error("Choose a separate .json file for the report.")
    return args


def selected_matches(names, read_file, test):
    seen = set()
    for name in names:
        file = Path(name)
        if file.suffix != ".json" or not file.stem.isdigit():
            continue
        # The same match always goes in the same split, even if new files arrive.
        key = ("nervous-nineties-v1/" + file.stem).encode()
        bucket = int(hashlib.sha256(key).hexdigest()[:16], 16) % 5
        is_test_match = bucket == 0
        if is_test_match != test:
            continue
        if file.stem in seen:
            raise ValueError(f"Duplicate match ID: {file.stem}")
        seen.add(file.stem)
        match = json.loads(read_file(name))
        if match["info"]["match_type"] == "ODI":
            yield match


def matches(source, test):
    if source.is_dir():
        yield from selected_matches(source.rglob("*.json"), Path.read_bytes, test)
    else:
        with ZipFile(source) as archive:
            yield from selected_matches(archive.namelist(), archive.read, test)


def legal_balls(match):
    """Yield the striker's score BEFORE each legal ball and its scorecard entry."""
    for innings in match["innings"]:
        if innings.get("super_over") or innings.get("forfeited"):
            continue
        scores = {}
        for over in innings["overs"]:
            for ball in over["deliveries"]:
                batter = ball["batter"]
                before = scores.get(batter, 0)
                scores[batter] = before + ball["runs"]["batter"]
                extras = ball.get("extras", {})
                if "wides" not in extras and "noballs" not in extras:
                    yield before, ball
