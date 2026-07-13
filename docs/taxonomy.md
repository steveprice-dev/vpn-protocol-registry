# Taxonomy

## Technology kinds

| Kind | Meaning | Counted in core protocol totals? |
|---|---|---|
| `tunnel_protocol` | Defines a substantially distinct tunnel and security/transport design | Yes |
| `branded_protocol_variant` | Modifies a standard protocol in a material provider-specific way | Yes |
| `branded_protocol_stack` | Named composition of existing tunnel and wrapping components | Yes, but separately visible |
| `obfuscation_transport` | Alters or wraps traffic to resist recognition/blocking | Only when `scope=core` |
| `protocol_implementation` | New implementation of an existing protocol without a new wire protocol | No |
| `traffic_analysis_defense` | Padding, shaping, or cover traffic layered on a tunnel | No |
| `transport_accelerator` | Performance transport used beside or around a tunnel | No |
| `cryptographic_extension` | Adds key establishment or cryptographic protection to a base | No |

## Source availability

| Value | Test |
|---|---|
| `full` | Public specification or sufficient client/server/reference code for independent deployment or implementation |
| `partial` | Material client code or base code is public, but a provider-specific server/layer/specification is missing |
| `base_only` | Only the unmodified upstream base is public |
| `closed` | Provider-specific implementation is not publicly available |
| `unknown` | Public evidence is insufficient to classify |

Open apps do not automatically imply an open server implementation. A public
WireGuard or OpenVPN base does not make the provider-specific wrapper open.

## Audit status

| Value | Meaning |
|---|---|
| `published_dedicated` | Public report specifically reviews the named protocol/design/implementation |
| `published_related` | Public audit covers an app, service, or component that may contain the technology, but the protocol is not a distinct scope |
| `private_or_summary_only` | Audit is asserted or only a high-level statement is public; scope/results cannot be adequately inspected |
| `no_public_protocol_audit_found` | Documented search found no public protocol-specific report by the verification date |
| `not_applicable` | Record is not a protocol and audit framing would mislead |
| `unknown` | Evidence is insufficient |

## Maintenance status

- `active`: current support/release evidence or relevant public development
  activity within 12 months;
- `beta`: explicitly prerelease, limited, or experimental;
- `quietly_maintained`: still offered, but no material update evidence within 12
  months;
- `unclear`: no reliable current deployment/maintenance evidence;
- `deprecated`: provider discourages or is removing it;
- `retired`: no longer deployed or supported.

Maintenance status is never inferred from a live marketing page alone when a
current support page, release note, or repository is available.

## Purposes

Controlled purpose tags:

- `general_performance`
- `mobile_efficiency`
- `restricted_networks`
- `censorship_circumvention`
- `post_quantum`
- `traffic_analysis_resistance`
- `privacy_address_management`
- `implementation_safety`
- `long_distance_performance`
- `transport_reliability`

Purpose tags describe the documented design target. They do not certify that
the technology achieves it.
