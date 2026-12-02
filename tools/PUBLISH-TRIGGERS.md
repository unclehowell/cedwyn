# Publish triggers

The live site (bucklerfamily.estate, Cloudflare Pages) is served from branch `site` of this repository, written by
`build-cedwyn` (.github/workflows/build.yml). A merge to a split app repository (`deploy: repo` in split-repos.json) does
not start that build on its own (bucklerfamily-estate#4). Until an automatic watcher is installed, a one-line entry here
(a `tools/**` change) starts the build, which assembles each app from its repository's main branch.

| Date (UTC) | App | Source commit | Reason |
|---|---|---|---|
| 2026-11-16 | Mr Wolf v4.0.0 | unclehowell/cedwyn-mr-wolf 239c237 (PR #21) | Legal Threshold Tree and Tree/Gauge toggle |
| 2026-11-29 | Old Bill 3.0.3 | unclehowell/cedwyn-oldbill edba28d (PR #5; includes PR #1) | First-paint fallbacks, accessible heading, status refresh and same-site data paths |
| 2026-11-29 | Research Library search | unclehowell/cedwyn-research 2552262 (PR #64) | Add /research/search/ hand-off to catalogue search |
| 2026-11-29 | E-books mobile buy box | unclehowell/cedwyn-ebooks 79690eb (PR #12) | Bring the buy box onto the first screen at phone width |
| 2026-12-02 | Mr Wolf 4.1.2 | unclehowell/cedwyn-mr-wolf c065424 | Rebuild production from the dedicated repository; stop resolving the legacy Cedwyn branch |
| 2026-12-02 | Mr Wolf v4.1.4 | unclehowell/cedwyn-mr-wolf 87a1a56 | Rebuild production from the corrected bundled-data source; publish Tree and Gauge repairs |
| 2026-12-02 | Mr Wolf v4.1.4 | unclehowell/cedwyn-mr-wolf mr-wolf 5b220a5 | Build from the new dedicated mr-wolf branch; legacy Cedwyn branch excluded |
