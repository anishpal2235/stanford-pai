"""Estimate the chance of dismissal given the batter's starting score."""
import json
from zipfile import BadZipFile
import cricsheet


def analyze(matches):
    eighties = {"balls": 0, "outs": 0, "boundaries": 0, "dots": 0}
    nineties = eighties.copy()
    match_count = 0

    for match in matches:
        match_count += 1
        for score, ball in cricsheet.legal_balls(match):
            if 80 <= score <= 89:
                group = eighties
            elif 90 <= score <= 99:
                group = nineties
            else:
                continue

            group["balls"] += 1
            for wicket in ball.get("wickets", []):
                if wicket["player_out"] == ball["batter"] and wicket["kind"] not in ("retired hurt", "retired not out"):
                    group["outs"] += 1
                    break

            runs = ball["runs"]
            if runs["batter"] in (4, 6) and not runs.get("non_boundary"):
                group["boundaries"] += 1
            if runs["total"] == 0:
                group["dots"] += 1

    return match_count, [eighties, nineties]


if __name__ == "__main__":
    args = cricsheet.options()
    try:
        matches = cricsheet.matches(args.input, args.test)
        match_count, groups = analyze(matches)
        if match_count == 0:
            raise ValueError("No ODI matches in this split. Check your input.")

        for label, group in zip(["80–89", "90–99"], groups):
            if group["balls"] > 0:
                probability = group["outs"] / group["balls"]
                print(f"{label}: {group['outs']} outs / {group['balls']} balls = {probability:.2%}")
            else:
                print(f"{label}: no eligible balls")

        split = "test" if args.test else "development"
        report = {"format": "nervous-nineties-v1", "split": split, "matches": match_count,
                  "source": args.input.name, "bands": groups}
        args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Saved {args.output}.")
    except (OSError, BadZipFile, KeyError, TypeError, ValueError) as error:
        raise SystemExit(f"Could not complete the analysis: {error}")
