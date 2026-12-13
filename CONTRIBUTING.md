# Contributing to AI Governance Ledger

Pull requests, corrections, Wayback Machine archive links, and new verified rows are welcome. Every submission must pass:

1. **Tier-1 primary source required:** Every new row in `data/*.csv` must include a direct `https://` `primary_source_url` (prefer `.gov`, FEC, IRS 990, official grant ledgers, or official org disclosures).
2. **Exact numbers and dates:** Use raw integer USD amounts in numeric columns (`base_grant_usd`, `matching_pledge_usd`, `amount_usd`) and ISO dates (`YYYY-MM-DD`) where exact dates are known.
3. **Archive links:** Populate `archive_url` with a `https://web.archive.org/...` snapshot whenever possible.
4. **Automated validation:** Run `python3 scripts/verify.py` before opening a PR to confirm zero schema or formatting errors.
