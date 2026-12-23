# DPDP Notice Check

Screen a privacy policy against the themes of **DPDP Rules 2025, Rule 3** (the notice a company must give before collecting personal data). Core duties, including Rule 3, apply from **13 May 2027**.

Rule 3 asks for a notice that can be understood on its own, with an itemised description of the personal data, the specific purposes, and the goods, services or uses each purpose enables. Many companies still publish one long omnibus policy written for the 2011 SPDI Rules. I call the gap **policy debt**.

This tool gives a fast, transparent first screen of that gap. It is a heuristic, not legal advice.

## What it checks (11 checks, weighted, 0-100)

Itemised data, catch-all language, specific purposes, open-ended purposes, data-to-service links, how to withdraw consent, how to exercise rights, route to the Data Protection Board, language access, standalone readability, and references to current law versus legacy rules only. Every check is a plain regex rule in [`dpdp_check/rules.json`](dpdp_check/rules.json), so you can read, dispute and improve each one.

## Use it

**In the browser (no install):** open `docs/index.html` (or the GitHub Pages site), paste a policy, click check. Nothing leaves your browser.

**CLI (Python 3.9+, no dependencies):**
```bash
python -m dpdp_check samples/legacy_policy.txt     # score 0, "High policy debt"
python -m dpdp_check samples/modern_policy.txt     # score 92, "Ready"
python -m dpdp_check policy.txt --json
```
Exit code is 1 when the score is under 50, so it can gate a CI step.

**Tests:** `python -m unittest discover -s tests`

**Rebuild the web page after editing rules:** `python build_web.py`

## Limits (read these)

- Pattern matching cannot judge whether a notice is truly clear or accurate. A high score means the expected elements appear, not that the notice is compliant.
- The checks come from published summaries of Rule 3 (law-firm and government explainers). Verify each against the official text before relying on it.
- The samples are synthetic, written to test the rules. They are not real companies' policies.
- English text only for now.

## Roadmap

- Per-purpose structure detection (does each data item map to one purpose?)
- Hindi and other Eighth Schedule language support
- Optional LLM pass (for example Irys Stateful Swarms as a verifier agent) to confirm each flagged gap against the cited clause
- A larger labelled test set

## Licence

MIT. See [LICENSE](LICENSE).
