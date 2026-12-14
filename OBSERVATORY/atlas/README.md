# Observatory Atlas — v1

A static, dependency-free research interface for the Omniversal Knowledge Observatory.

## Data source

The Atlas discovers the newest dated JSON accession in the public automation/observatory-daily-ingest branch using the GitHub Contents API, then loads that accession's raw JSON. It does not copy daily data into this repository or silently substitute an older snapshot when the live source cannot be reached.

## Current capabilities

- Six-domain filtering and per-domain lead counts.
- Full-text search over title, author, feed, source URL, source class, and lead ID.
- Source-class and publication-year filters.
- Publication-date sorting and paginated results.
- Source lineage, first-seen date, lead ID, and metadata SHA-256 display.
- Feed and institutional page-monitor diagnostics.
- Explicit SOURCE_LOCATED, UNREVIEWED, and NOT_ASSESSED status labels.

## Evidence and scope boundaries

The Atlas displays source leads, not verified discoveries. It does not infer truth, corroboration, geographic origin, or causal relationships. The current feed-lead schema does not contain verified geographic coordinates or claim-level competing explanations. Those belong in separately curated DISCOVERY-RECORD.schema.json accessions after human review.

The UI does not download copyrighted article bodies or media. Original sources open at their canonical HTTPS URLs. No source lead is promoted automatically.

## Preview and hosting

Open index.html in a browser with network access. The GitHub Contents API and raw GitHub URLs must be reachable from the browser. This commit does not deploy a public website or configure GitHub Pages; hosting is a separate verified step.

## Next engineering milestones

1. Add curated discovery-record indexing and claim-level evidence review.
2. Add a map only when records contain sourced geographic coordinates and precision.
3. Add a historical timeline based on normalized, source-backed dates.
4. Add a permissions-aware original-source preservation workflow.
5. Integrate the Atlas into an approved ScrollVerse route after a deployment target and origin policy are selected.


## Research layers added in v2

- **Geographic Atlas:** plots only curated records whose domain review is complete, whose coordinates have an HTTPS coordinate-source reference, declared precision, valid latitude/longitude, and no sensitive-location flag. This is an equirectangular reference plot, not a navigational basemap. No location is inferred from a publisher address, title, or ingestion record.
- **Historical timeline:** displays source-backed event/publication dates separately from later revision-history entries. Collection timestamps are not substituted for event dates.
- **Evidence comparison:** compares individual claims, independence assessments, and competing explanations from reviewed discovery records. Repeated derivative coverage is not independent corroboration.
- **Pyramid crosswalk:** reads five located references while preserving artifact-state distinctions and source repository identity.
- **AURELLION bridge:** includes a read-only integration contract. It is design-ready, not connected; no endpoint or credential has been assumed.

## Curated discovery data

The curated index is [discoveries/index.json](../discoveries/index.json). It currently contains zero reviewed records. That empty state is intentional: source leads are not promoted automatically. Populate it only with records validated against [DISCOVERY-RECORD.schema.json](../DISCOVERY-RECORD.schema.json).

Coordinate fields now support a coordinate-specific source reference, georeferencing method, and recorded-at timestamp. A coordinate without its own provenance is not map-eligible.

The source registry includes additional manual-review-only UAP, Indigenous-serving, museum, religious manuscript/text, and psychical-research entry points. They are not scraped automatically. Sacred or community-held knowledge requires permission and protocol; restricted locations remain undisplayed.

