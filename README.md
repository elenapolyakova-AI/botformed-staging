# botformed-staging
Staging copy of botformed.com for review before going live.

- Words: `_src/content.py`. Form key: `SITE['web3forms_key']` in the same file.
- Build the draft: `python3 _src/build.py staging`
- Build the live files: `python3 _src/build.py live <folder>`
- Previous version: `_superseded/2026-10-28`
- `hold=True` pages and `<!--hold-->` blocks appear on staging only
- AI rulings map: entries in `_src/rulings.py`, newest first. Add one entry, change `UPDATED`, build. Each entry makes its own page, `ruling-<slug>.html`
