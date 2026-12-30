"""Offline claim-review contract for an AI-assisted documentary workflow."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def validate_ledger(document, require_review=False):
    """Return validation errors; never infer that a source or claim is truthful."""
    if not isinstance(document, dict):
        return ["Root must be an object."]
    sources, claims = document.get("sources"), document.get("claims")
    if not isinstance(sources, list) or not isinstance(claims, list) or not claims:
        return ["Provide a sources array and a nonempty claims array."]
    errors, source_ids, claim_ids = [], set(), set()
    for index, source in enumerate(sources, 1):
        if not isinstance(source, dict):
            errors.append(f"Source {index}: expected an object.")
            continue
        identifier = source.get("id")
        if not nonempty(identifier) or identifier in source_ids:
            errors.append(f"Source {index}: provide a unique nonempty id.")
        else:
            source_ids.add(identifier)
        if not nonempty(source.get("title")):
            errors.append(f"Source {index}: missing title.")
        url = source.get("url")
        if url is not None:
            try:
                parsed = urlsplit(url) if isinstance(url, str) else None
                valid = parsed and parsed.scheme in {"http", "https"} and parsed.hostname and not parsed.username and not parsed.password
            except ValueError:
                valid = False
            if not valid:
                errors.append(f"Source {index}: optional URL must be HTTP(S), without embedded credentials.")
    for index, claim in enumerate(claims, 1):
        if not isinstance(claim, dict):
            errors.append(f"Claim {index}: expected an object.")
            continue
        identifier = claim.get("id")
        if not nonempty(identifier) or identifier in claim_ids:
            errors.append(f"Claim {index}: provide a unique nonempty id.")
        else:
            claim_ids.add(identifier)
        if not nonempty(claim.get("text")):
            errors.append(f"Claim {index}: missing text.")
        review = claim.get("status")
        if review not in ("draft", "needs_review", "reviewed"):
            errors.append(f"Claim {index}: invalid review status.")
        references = claim.get("references")
        if not isinstance(references, list):
            errors.append(f"Claim {index}: references must be an array.")
            references = []
        for ref in references:
            if not isinstance(ref, dict) or not nonempty(ref.get("source_id")) or ref["source_id"] not in source_ids or not nonempty(ref.get("locator")):
                errors.append(f"Claim {index}: reference needs a known source id and a precise locator (page, section, or timestamp).")
        if review == "reviewed" and (not references or not nonempty(claim.get("reviewer_note"))):
            errors.append(f"Claim {index}: reviewed status requires references and a human reviewer note.")
        if require_review and review != "reviewed":
            errors.append(f"Claim {index}: not yet reviewed.")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path, help="Local JSON claim ledger")
    parser.add_argument("--require-review", action="store_true")
    args = parser.parse_args(argv)
    try:
        document = json.loads(args.ledger.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        print("Could not read a valid local JSON ledger.", file=sys.stderr)
        return 2
    errors = validate_ledger(document, args.require_review)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Ledger structure is valid. Human fact-checking remains required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
