# Methodology

## Discovery

The initial census combined:

- names from a pre-existing discussion draft;
- provider protocol/support pages;
- provider trust centers and audit indexes;
- public source-code organizations;
- auditor reports;
- searches for "proprietary", "custom", "in-house", "Stealth", "obfuscation",
  "post-quantum", and protocol names; and
- reputable technical coverage used to locate missing primary material and
  independent tests.

Discovery is intentionally broader than inclusion. Every plausible candidate is
included, consolidated, excluded, or placed on the watchlist in
`data/research-status.json`.

## Normalization

One record represents one technology/codebase, not one marketing mention or
brand deployment. Provider, source, and audit entities are normalized so the
same audit or shared implementation is not counted multiple times.

The `scope` and `kind` fields solve the largest comparison error in this topic:
full tunnels, variants, wrappers, implementations, and defenses are not
interchangeable.

## Verification

For every included record:

1. confirm the official name and deployment;
2. identify the developer and any additional brands;
3. classify the technical kind and base protocol;
4. record only publicly documented transports and cryptography;
5. inspect source availability and licenses;
6. inspect public audit scope rather than provider-level audit claims;
7. record rollout, platform, and maintenance evidence;
8. attach source IDs to field groups; and
9. set the next review date.

The validator checks identifiers, references, dates, controlled vocabularies,
evidence paths, audit relationships, and deterministic generated outputs.

## Statistics

Default protocol totals include only `scope=core`. Adjacent technologies are
reported separately. Percentages always state the denominator. Unknown and
`no_public_protocol_audit_found` values remain visible; they are not silently
mapped to "no" or "never audited."

No composite transparency or security score is published. Such scores can hide
whether a result comes from open code, a narrow audit, an old deployment, or
unverified provider claims. The raw dimensions support downstream scoring with
an explicit methodology.

## Update date

The canonical dataset records an `as_of` date. A review that only confirms a
link does not change a protocol's `latest_material_update`. A material update
changes design, audit evidence, source status, platform rollout, maintenance
state, or a substantive factual conclusion.
