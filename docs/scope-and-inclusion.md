# Scope and inclusion

## Research question

Which publicly documented technologies have VPN providers developed, modified,
or branded as alternatives or additions to standard VPN protocols, and what
public evidence exists about their design, source availability, audits,
deployment, and maintenance?

## Core scope

A record is `core` when all of the following are true:

1. a consumer or privacy VPN provider presents the technology as a selectable,
   default, or named connection method;
2. it establishes the tunnel or materially changes a standard tunnel's
   transport or wire behavior;
3. it has a stable public name; and
4. a first-party page, repository, release note, or audit confirms its use.

Core records can have these kinds:

- `tunnel_protocol`: a substantially distinct end-to-end tunnel design;
- `branded_protocol_variant`: a material provider modification of a known base;
- `branded_protocol_stack`: a named composition of existing components; or
- `obfuscation_transport`: a selectable named transport around a tunnel.

The core label is about registry relevance, not technical novelty or quality.

## Adjacent scope

An `adjacent` record is retained when it is repeatedly described as a protocol
but is more accurately one of:

- `protocol_implementation`;
- `traffic_analysis_defense`;
- `transport_accelerator`; or
- `cryptographic_extension`.

Adjacent records are excluded from default "protocol count" statistics. This
prevents a WireGuard implementation, packet-padding system, and full tunnel
protocol from being counted as equivalent inventions.

## Not included as standalone records

- an unmodified standard protocol offered by a provider;
- a marketing mode that only chooses among other protocols;
- server routing, multihop, dedicated IP, kill switch, DNS, or split-tunnel
  features;
- a generic proxy or censorship tool with no provider-developed named layer;
- enterprise remote-access products unless they are also positioned as a
  consumer/privacy VPN service;
- an undocumented name seen only in a third-party review; or
- a protocol used by a provider but developed independently elsewhere.

These may appear in `data/research-status.json` so the exclusion is auditable
and can be revisited.

## Consolidation rule

A technology shared by multiple brands but developed as one codebase receives
one record with multiple deployments. It is not counted once per brand.

## Coverage claim

The registry is an extensible public-evidence census, not a claim that every
private or regional VPN technology has been discovered. Completeness is
measured through a documented candidate ledger, provider review queue, and
periodic discovery searches rather than an unsupported "all protocols" claim.
