# Contributing

Contributions should make the registry more accurate, traceable, or easier to
maintain. Marketing comparisons, purchase advice, affiliate material, and
unsupported rankings are out of scope.

## Before opening a change

1. Read `docs/scope-and-inclusion.md` and `docs/evidence-policy.md`.
2. Search `data/research-status.json` for an existing disposition.
3. Prefer an official technical document, source repository, specification, or
   public audit report over vendor marketing or press coverage.
4. Use reputable independent reporting only when primary evidence is absent or
   when documenting independent testing, controversy, or a correction.
5. Represent an unsupported field as `unknown`. Use
   `no_public_protocol_audit_found` only for a dated protocol-audit search; do
   not infer a broader negative from silence.

## Adding or changing a record

1. Add source metadata to `data/sources.json`.
2. Add or update the provider in `data/providers.json` if needed.
3. Add a public audit to `data/audits.json` only when its scope is known.
4. Add or edit `data/protocols/<id>.json` and attach source IDs in `evidence`.
5. Update `data/research-status.json`.
6. Run:

   ```bash
   make build
   make check
   ```

7. Review the generated dossier and master tables, not just the JSON.
8. Add a concise entry to `CHANGELOG.md` for a material factual change.

Use one factual topic per commit when possible. Never edit generated output by
hand.

## Evidence requirements

- At least one first-party source is required for inclusion.
- A source-code claim must link to the relevant public repository and record
  the license.
- An audit claim must identify the auditor, fieldwork or report date, public
  report, scope type, exclusions, and remediation state when disclosed.
- A platform or rollout claim must have a current support page, release note,
  or source-code/release reference.
- A `no_public_protocol_audit_found` conclusion must describe the search scope
  in the record note and have a review date.

## Review cadence

Core records are reviewed every 90 days. Beta, newly launched, deprecated, or
actively changing technologies are reviewed every 30 to 60 days. Stable
adjacent records may use a 180-day interval. Material events trigger an
immediate review.

## Corrections

For a correction, include:

- record ID and field;
- current value;
- proposed value;
- source URL and publication date;
- why the new source is stronger or newer; and
- whether generated statistics change.
