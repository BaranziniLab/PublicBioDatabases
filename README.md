# Public Bio Databases

A Biorouter extension for NCBI, UniProt, Ensembl and ClinPGx public databases.

Look up genes, sequences, proteins, variants and drug-gene annotations in NCBI E-utilities and BLAST, UniProt, Ensembl and ClinPGx. Read only, no key needed. Replaces the earlier NCBI extension.

Current version: **0.2.2**

This is a Biorouter extension (a `.brxt` bundle) built on the BRXT adapter kit
1.1.0. Install it from BAAM in Biorouter, or from a file:

```bash
biorouter extension install dist/unifiedpublicdatabaselookupagent.brxt
```

## Tools

- `publicdb_status`: shows which targets are configured, their routes and which settings are present. It never shows a value and makes no network call.
- `publicdb_get`: reads from a target. It sends `GET`, or `POST` on routes declared as reads, and is marked read only, so Biorouter's Smart approval runs it without asking.

## Targets

| Target | Base URL | Credential | Reads | Writes |
| --- | --- | --- | --- | --- |
| `ncbi` | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils` | none | GET `/*.fcgi` | none |
| `blast` | `https://blast.ncbi.nlm.nih.gov/blast` | none | GET `/Blast.cgi` | none |
| `uniprot` | `https://rest.uniprot.org` | none | GET `/**` | none |
| `ensembl` | `https://rest.ensembl.org` | none | GET `/**`, POST `/lookup/id`, POST `/lookup/symbol/*`, POST `/sequence/id`, POST `/vep/*/region`, POST `/vep/*/id`, POST `/vep/*/hgvs` | none |
| `clinpgx` | `https://api.clinpgx.org/v1` | none | GET `/**` | none |

## Settings

| Variable | Required | Secret | Purpose |
| --- | --- | --- | --- |
| `PUBLIC_DB_CONTACT_EMAIL` | no | no | Contact email sent to NCBI, which asks callers to identify themselves |
| `UNIFIED_PUBLIC_DB_LOG_LEVEL` | no | no | Logging level |

## How it protects your credentials

- Each credential is attached only to requests for its own target's host. A full URL
  that names another host, a path starting with `//`, plain `http` and a redirect to
  another host are all refused, so a prompt that names a URL cannot move a key off
  the service it belongs to.
- Reads use `GET`, or `POST` on the routes declared as reads. Writes go through a
  separate tool that Biorouter asks you to approve every time, and only to declared
  routes.
- The extension never runs a local command. Use Biorouter's Developer shell for that.
- Credential values never appear in tool results, error messages or logs.

## Develop and release

```bash
uv sync
uv run python -m unittest discover -s tests -v   # contract tests and leak suite
uv run python scripts/build_brxt.py               # writes dist/unifiedpublicdatabaselookupagent.brxt and SHA256SUMS
uv run python scripts/version.py X.Y.Z            # moves every version string together
```

Push a tag `vX.Y.Z` equal to the manifest version to publish a release. The release
workflow refuses any other tag. Do not edit `src/unifiedpublicdatabaselookupagent/_kit/` or `tests/kit_testing/`:
they are vendored from the kit in the Biorouter repository
(`scripts/brxt-adapter-kit/`, documented in `docs/extensions/brxt-adapter-kit.md`).

## Provenance and credits

<!-- Generated from provenance.json by the Biorouter BRXT adapter kit. Do not edit by hand: scripts/build_brxt.py refuses a section that differs (PV17). -->

Made by the Baranzini Lab (Wanjun Gu, UCSF).

Original work of the Baranzini Lab.

### Sources

| Source | Version or commit | Licence | Credit and people | Use and what |
| --- | --- | --- | --- | --- |
| [FastMCP](https://github.com/PrefectHQ/fastmcp) | version 4.2.3 | Apache-2.0 | Jeremiah Lowin, Nate Nowack and Prefect | installed as a dependency: Python dependency: the MCP server framework the adapter runs on |
| [HTTPX](https://github.com/encode/httpx) | version 0.28.1 | BSD-3-Clause | Encode OSS Ltd | installed as a dependency: Python dependency: the HTTP client the kit's safe_http sends every request with |
| [Pydantic](https://github.com/pydantic/pydantic) | version 2.13.4 | MIT | Pydantic Services Inc. and individual contributors | installed as a dependency: Python dependency: the schemas of the tools' arguments |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | version 2.3.0 | MIT | Anthropic, PBC | installed as a dependency: Python dependency: the MCP types (mcp.types) the kit's tools return and annotate; FastMCP installs it |

### Data and services

| Data or service | Kind | Provider | Terms | How it is used | Citation |
| --- | --- | --- | --- | --- | --- |
| [NCBI E-utilities (Gene, Protein, Nucleotide, ClinVar, dbSNP, PubMed)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils) | service | National Center for Biotechnology Information, US National Library of Medicine | NLM does not claim the copyright on the abstracts in PubMed, though journal publishers or authors may, and NCBI places no restrictions on the molecular data it holds, though submitters may claim rights in theirs; scripts are to send E-utilities requests to eutils.ncbi.nlm.nih.gov, make no more than 3 requests a second, pass the tool and email parameters, run any series of more than 100 requests at weekends or between 9 pm and 5 am Eastern Time on weekdays, and make NCBI's disclaimer and copyright notice evident to their users (NCBI policies page, https://www.ncbi.nlm.nih.gov/home/about/policies/, read 2026-11-27) | read at run time through publicdb_get (GET), a target of the adapter.json at v0.2.0 (7614afd) |  |
| [NCBI BLAST URL API](https://blast.ncbi.nlm.nih.gov/blast) | service | National Center for Biotechnology Information, US National Library of Medicine | BLAST is public domain software, and NCBI places no restrictions on the molecular data it holds, though submitters may claim rights in theirs; the shared BLAST servers ask API users to call at most once every 10 seconds, poll one search at most once a minute, send the email and tool parameters, and run more than 50 searches at night or at weekends (BLAST developer page, https://blast.ncbi.nlm.nih.gov/doc/blast-help/developerinfo.html, and the NCBI policies page, https://www.ncbi.nlm.nih.gov/home/about/policies/, read 2026-11-27) | read at run time through publicdb_get (GET), a target of the adapter.json at v0.2.0 (7614afd) |  |
| [UniProt REST API](https://rest.uniprot.org) | service | UniProt Consortium | CC BY 4.0 for all copyrightable parts of UniProt's databases; UniProt gives no warranty, some data may be covered by patents or other rights, and medical and genetic information is for research, education and information only (UniProt's License & disclaimer page, https://www.uniprot.org/help/license, last modified 2024-12-18, read 2026-11-29) | read at run time through publicdb_get (GET), a target of the adapter.json at v0.2.0 (7614afd) | The UniProt Consortium. UniProt: the Universal Protein Knowledgebase in 2025. Nucleic Acids Research 53, D609-D617 (2025). doi:10.1093/nar/gkae1010 |
| [Ensembl REST API](https://rest.ensembl.org) | service | EMBL-EBI (Ensembl) | Ensembl imposes no restrictions on access to or use of its data and software; some included data and software may carry third-party constraints, which users must establish and follow (Ensembl disclaimer, https://www.ensembl.org/info/about/legal/disclaimer.html, read 2026-11-27) | read at run time through publicdb_get (GET, and POST on the routes it declares as reads), a target of the adapter.json at v0.2.0 (7614afd) |  |
| [ClinPGx (formerly PharmGKB)](https://api.clinpgx.org/v1) | service | ClinPGx (formerly PharmGKB) | PharmGKB's own domain now redirects to ClinPGx and the former terms pages are gone; the successor data-usage policy (read from the live page's JS bundle) states ClinPGx data is CC BY-SA 4.0. Verified 2026-09-28 against the same page CPIC was, since both routes lead to one policy; terms: https://www.clinpgx.org/page/dataUsagePolicy (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-28) | read at run time through publicdb_get (GET), a target of the adapter.json at v0.2.0 (7614afd) |  |

### Contributors

- Wanjun Gu, Baranzini Lab, UCSF: author

The copyright lines and licences of the components above are in `NOTICE`.

Curated and organized by Wanjun Gu, Baranzini Lab, UCSF.

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
