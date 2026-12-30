# AI-assisted video script writer: source-ledger foundation

This branch adds a small, offline claim-review utility to the earlier dependency scaffold. It does not generate scripts, download sources, verify historical claims or publish videos. It is designed for a documentary workflow where the writer keeps control of factual assertions and reviews the source location behind each claim.

## Try without any API keys

```bash
python ledger.py examples/synthetic_ledger.json
python ledger.py examples/synthetic_ledger.json --require-review
python -m unittest discover -s tests -q
```

The first command validates the draft structure; the review-gated command intentionally fails because the fictional example needs review. A reviewer must mark claims reviewed only after actually checking their references and retain a note. The tool validates cross-references and refuses missing locators, but cannot verify whether the source supports the claim. It does not call a network service or export content.

A later generation adapter can propose text and references, but should default to draft state and leave approval with the reviewer. Do not commit protected source collections, credentials or private scripts.
