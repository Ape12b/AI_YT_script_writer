# AI-assisted video script writer (scaffold)

This repository currently contains a dependency experiment (`langchain`, `streamlit`, OpenAI client and search package) and no runnable writer. It is not the published Kalpa View production workflow and should not be presented as a finished application.

## Proposed first vertical slice

Start with a structured, offline source ledger: for each factual claim in a script, require a source reference, location within the source, and review status. Separate narration text from production notes. A generation adapter may suggest a draft but should not invent citations or silently approve claims. Make human source review explicit before export.

An API key, a search integration, media generation and publishing are deliberately outside the initial offline scope. If this is resumed as a real project, implement and test the source-ledger contract first, then add a minimal UI. Do not commit copyrighted document collections, credentials or unfinished private scripts.
