# botformed-staging
Staging copy of botformed.com for review before going live.

- Words: `_src/content.py`. Form key: `SITE['web3forms_key']` in the same file.
- Build the draft: `python3 _src/build.py staging`
- Build the live files: `python3 _src/build.py live <folder>`
- Previous version: `_superseded/2026-10-28`
- `hold=True` pages and `<!--hold-->` blocks appear on staging only
- AI rulings map: entries in `_src/rulings.py`, newest first. Add one entry, change `UPDATED`, build. Each entry makes its own page, `ruling-<slug>.html`
- Four sections (business, science and IP, governance, law): `VIEWS` in `_src/rulings.py` says which AI questions and which four rulings each one shows. Links: `ai-rulings.html#for-science`, also joined, `#for-law/state-TX`
- Legal pages: change `legal_date` in `_src/content.py` with every change to them

## Public copies of rulings

`_src/public_sources.py` lists the free public copy of each ruling (full citation: link). Add a line only after opening the document and matching parties, court, number and date. On staging, a ruling without a line shows a "Staging note". The live build leaves it out.
