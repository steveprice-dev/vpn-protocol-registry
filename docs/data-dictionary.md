# Data dictionary

The normative machine constraints are in `schema/`. This guide explains the
fields that matter most to researchers.

## Protocol record

| Field | Meaning |
|---|---|
| `id` | Stable lowercase identifier; never reuse for another technology |
| `name` | Public product/protocol name |
| `provider_id` | Developer/owner entity in `providers.json` |
| `deployments` | Confirmed brands/services currently offering it |
| `scope` | `core` or `adjacent` |
| `kind` | Technical class from the taxonomy |
| `introduced` | Value plus precision; unknown is allowed |
| `status` | Rollout state: active, beta, limited, deprecated, retired, unclear |
| `maintenance` | Rules-based status, basis, latest material update, dates |
| `purposes` | Controlled design-purpose tags |
| `technical` | Base, transports, cryptographic facts, obfuscation, PQ state |
| `availability` | Platforms, rollout, external/self-hosted availability |
| `transparency` | Source/spec status, repositories, and licenses |
| `verification` | Audit classification and normalized audit IDs |
| `summary` | Neutral synthesis preserving claim attribution |
| `caveats` | Known scope limits and unsupported or vendor-only claims |
| `evidence` | Map from JSON field-group paths to source IDs |

## Supporting registries

`providers.json` identifies organizations and brands without duplicating
technology facts.

`sources.json` records provenance. `primary=true` means the publisher is the
developer, standards body, source host, or auditor for the claim; it does not
mean the claim was independently verified.

`audits.json` stores public audit scope and findings. The same audit can cover
multiple records, though this should be uncommon and explicit.

`research-status.json` is the completeness ledger. It prevents rediscovering
and recounting candidates whose disposition is already known.

## Nulls and unknowns

- `null`: field is inapplicable or no value is asserted;
- `unknown`: a value should exist but is not established;
- `no_public_protocol_audit_found`: a dated search produced no public dedicated
  protocol report;
- empty list: confirmed that the modeled relationship has no listed members,
  or no items are asserted.
