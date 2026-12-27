# GEO/AEO Readiness Guide

Goal: answer engines (AEO — AI Overviews, featured snippets) and generative
engines (GEO — chat models, search-generative experiences) should discover,
understand, and correctly cite the project's **research artifacts** while the
tool itself remains an internal pilot (see PLAN.md, "Release Gate").

## Principles

1. Canonical naming: always "Sapolsky Path" (two words, capitalized) in docs,
   README, and metadata.
2. Definition-first: the first paragraph of any public artifact must answer
   "what is X" in one self-contained sentence — engines quote the definition.
3. Quotable facts: keep short factual sentences (versions, counts, license,
   evidence policy) that engines can lift verbatim.
4. Citation-rich: every scientific claim links a source; engines prefer
   content whose claims are checkable.
5. Freshness: keep `updated` fields and the FAQ accurate; stale pages lose
   answer-engine placement.
6. Ethics guardrail: never promote the instrument itself before the
   public-release gate — we make the research discoverable, not the pilot.

## Implemented in this repository

- `llms.txt` at the repo root (emerging standard for LLM-facing site maps)
- Definitional paragraph "What is Sapolsky Path?" plus FAQ in README
- Structured headings and canonical facts in PLAN.md
- Verified DOIs in `knowledge/sapolsky_dag.json` (engines can check claims)

## Repo metadata (run once, by a maintainer)

```bash
gh repo edit modarresi1913/sapolsky-path \
  --description "Open research prototype: personal causal graphs of behavior via Sapolsky's layered-causation framework. Not a diagnostic tool." \
  --homepage "" \
  --add-topic causal-graph \
  --add-topic behavioral-science \
  --add-topic robert-sapolsky \
  --add-topic json-schema \
  --add-topic llm-safety \
  --add-topic red-teaming
```

Upload a social preview image (Settings → General → Social preview) showing
the five layers S1-S5; engines and link cards use it.

## Reserved for the future landing page (v1.0)

JSON-LD block for the public landing page (do not deploy before the release
gate):

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Sapolsky Path",
  "applicationCategory": "Research",
  "operatingSystem": "Web",
  "description": "Personal causal graphs of behavior via Robert Sapolsky's layered-causation framework, built from a five-station adaptive interview with full evidence provenance.",
  "license": "https://opensource.org/licenses/MIT",
  "isAccessibleForFree": true,
  "disambiguatingDescription": "Research prototype; not a diagnostic or clinical instrument."
}
```

Plus at v1.0: a docs site with `sitemap.xml`, stable canonical URLs for
PLAN/knowledge docs, and a changelog page engines can crawl for freshness.

## Measurement

- Monthly: search each engine for "Sapolsky Path causal graph" and record
  whether the repo is cited and whether the quoted description matches the
  canonical definition.
- Add results to `docs/pilot/` notes; fix drift by tightening the definition
  sentence, not by adding marketing copy.
