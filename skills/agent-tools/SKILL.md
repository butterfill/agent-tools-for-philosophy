---
name: agent-tools
description: Search Steve’s local research library, retrieve full texts and BibTeX, and check draft claims against original sources on explicit request.
---

# Research with agent-tools

Run the individual commands in the shell. Prefix each shell session with
`export PATH="$HOME/.local/bin:$PATH"` so the tools and their dependencies resolve.
For additional examples see the [live tool guide](references/agent-tool-instructions.md) or run the relevant command with `--help`.

## Locate and verify sources

- Start with a supplied key or quoted LaTeX citation. Otherwise try `find-bib --author vesper --year 2013 --title "ready to jump"`. Different fields combine with AND, repeated values with OR. Try shorter title fragments or a DOI if necessary.
- For topic discovery use `rg-sources -l -i "joint action"` across full texts. Use `find-bib --abstract "joint action"`, `rg-abstracts` and `cite2abs --cat KEY` only to shortlist candidates. A missing abstract says nothing about full-text availability.
- Check metadata with `cite2bib KEY` or `find-bib --cat`. Catalogue hits do not guarantee local files. If `cite2md KEY` misses, try `fd-sources PATTERN` by author or title and `path2key "PATH"`. Older filenames can use different keys. Compare title, authors, year and DOI before linking records. When multiple keys share a DOI, check each with `cite2bib` and `cite2md`. Keep existing keys unchanged even when their embedded year differs from the publication year. Prefer the verified BibTeX key for citations. Flag unresolved discrepancies and use author–date if no key is verified. Never construct keys from filenames.

## Check evidence

Read one source at a time with `cite2md --cat KEY` or `cat-sources "PATH"`. For long works, locate relevant passages and read surrounding sections. For draft checks, use `draft2keys draft.md` and compare each attributed claim with the original text, including qualifications and counterevidence.

Use full text for quotations, attribution and fact-checking. If unavailable, identify the gap and leave the claim unverified. Distinguish your interpretation from the author's claim. Give checked page or section locators where possible and indicate whether you read the whole work, checked selected passages, or found only an abstract or record. Follow the project's citation and checklist conventions.
