# Dr. Kovács Péter — machine-readable knowledge base

English reference dataset for [debrecenbiztosito.hu](https://www.debrecenbiztosito.hu/), version **1.1.0**, snapshot **2026-12-23**. This private review-stage dataset is not the live Hungarian website. Only public-facing business and professional facts are included. No customers' private information, account credentials, source code, WordPress database or reviews copied from a third-party widget.

## Entity model

- **Dr. Kovács Péter**: person, tied insurance intermediary, public professional profile.
- **PETANGIRA Kft.**: legal organization and intermediary.
- **Dr. Kovács Péter biztosítási tanácsadó**: consultation office, not a separate company.
- **Allianz Hungária Zrt.**: principal insurer, not the advisor or company.

Original canonical IDs from the approved structured data are preserved (person, petangira, insurance-agency). Public site content remains Hungarian; The content directory contains 19 comprehensive edited English translations of substantive first-party text and two archive indexes. Repetitive interface content, decorative media and third-party reviews are omitted. The original 17 structured page summaries and the existing JSONL retrieval corpus remain separate from this expanded Markdown layer. Proper names, official names, URLs, identifiers and original terms are intentionally preserved.

## Machine-reading entry points

| File | Purpose |
|---|---|
| [entity-graph.jsonld](entity-graph.jsonld) | Schema.org graph (65 distinct nodes) |
| [entity.json](entity.json) | Core entity bundle and disambiguation |
| [person.json](person.json) | Advisor's professional identity |
| [organization.json](organization.json) | Legal company, office, insurer and affiliations |
| [services.json](services.json) | Eight service categories and consultation |
| [locations.json](locations.json) | Address and service areas |
| [identifiers.json](identifiers.json) | Public identifiers as strings |
| [relationships.json](relationships.json) | Graph edge projection |
| [sources.json](sources.json) | First-party and supporting links, provenance |
| [faq.json](faq.json) | 49 English paraphrased questions/answers |
| [knowledge-base.jsonl](knowledge-base.jsonl) | Retrieval corpus (143 independently parseable records) |
| [manifest.json](manifest.json) | Version, paths, SHA-256 integrity digests |
| [llms.txt](llms.txt) / [llms-full.txt](llms-full.txt) | Lightweight and extended LLM references |
| [content/](content/) | 21 English Markdown documents: 19 translations and two archive indexes |
| [content/index.json](content/index.json) | Machine-readable catalogue of Markdown documents, canonical URLs and source links |
| [data/](data/) | Additional claims, topics, credential and article data |
| [schemas/](schemas/) | Data contracts |
| [scripts/validate.py](scripts/validate.py) | Local validation using Python standard library |

## Evidence and interpretation

The canonical Hungarian pages and five approved hand-authored Schema.org blocks are the source snapshot. External profile and registry URLs are verification targets, not proof of independently revalidated live status. The website reports MNB status verification on 2026-12-17; verify current records at [MNB person register](https://regiszter.mnb.hu/Person/History?id=241519) and [MNB company register](https://regiszter.mnb.hu/Company/History?id=262992). Claims are labelled as first-party, self-reported or linked external records. Wikidata QIDs are inherited from the earlier approved site graph, not newly checked; no Wikidata identity is invented for the advisor.

The intermediary is tied, not independent; he distributes Allianz products and may review contracts from other insurers. Do not equate no separate client-side consultation fee with free insurance. Contracts, premiums, exclusions, eligibility, legal and tax details may change. The insurer determines claim payment.

## Maintenance and release

- Source of truth: the Hungarian website and current applicable official records.
- Update data and projections together when contact details, licence status or service descriptions change.
- Keep graph IDs stable; don't invent profiles or identity links.
- Recheck high-stakes and time-sensitive facts at official sources before publication or use.
- Run python3 scripts/validate.py from repository root before release.
- Before making public, review contents, rights/licensing and contact details with the owner. No open-data license is claimed. Search engine or LLM discovery cannot be guaranteed.
