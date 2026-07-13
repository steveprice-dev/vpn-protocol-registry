# Baseline findings

This note records the main conclusions from the initial census. It is a guide
to interpretation, not a ranking of products or protocols.

## The category boundary matters

Provider documentation frequently uses *protocol* for several technically
different things. The baseline separates four core connection-method classes
from four adjacent classes. Without that split, a WireGuard implementation, a
packet-padding defense, an encryption-key feature, and a complete tunnel would
be counted as equivalent protocol inventions.

The highest-impact classification decisions are:

- GotaTun is a Rust implementation of WireGuard, not a new wire protocol;
- DAITA is a traffic-analysis defense used with WireGuard;
- hide.me Bolt is a TCP transport accelerator;
- PureVPN's quantum-key feature is a cryptographic extension to OpenVPN;
- LWO, Mullvad QUIC obfuscation, and GhostBear are obfuscation transports;
- PrivateVPN StealthVPN and Windscribe Stealth/WStunnel are branded stacks of
  existing components; and
- Mimic is one shared Gen Digital technology with several brand deployments,
  not one distinct protocol per brand.

These records remain useful, but the adjacent classes do not enter the default
protocol denominator.

## Material additions found during the census

The initial broad search identified current technologies that are easily
missed when research starts from only the largest provider protocol names:

- TrustTunnel, the specified and self-hostable release of AdGuard VPN's
  HTTP-based tunnel design;
- NordWhisper, NordVPN's restricted-network web tunnel;
- Gen Digital's Mimic deployments across Norton, Avast, and AVG;
- VyprVPN Chameleon and KeepSolid Wise, both proprietary OpenVPN variants;
- X-VPN Everest and Astrill OpenWeb/StealthVPN;
- Mullvad LWO and QUIC obfuscation;
- PrivateVPN's OpenVPN-over-Shadowsocks stack; and
- Windscribe's OpenVPN-over-stunnel and OpenVPN-over-WebSocket stacks.

The candidate ledger also preserves excluded, consolidated, and watchlist
items so later researchers do not repeat the same classification work.

## Transparency is not binary

`full`, `partial`, `base_only`, and `closed` answer different questions.
Public WireGuard or OpenVPN code does not make a provider's private extension
open. Conversely, public client applications do not establish that a server
implementation or complete protocol specification is available.

TrustTunnel, AmneziaWG, and Lightway have the strongest public implementation
availability in the core baseline. Other records may expose a standards base,
client integration, technical overview, or audit summary without publishing a
complete independently deployable system.

## Audit claims require scope control

The baseline found dedicated public protocol or implementation assessments for
Lightway, Dausos, Mimic, and GotaTun. GotaTun is adjacent, so it does not raise
the core protocol-audit numerator. AmneziaWG and GhostBear have related
application or service evidence, but those reports are not relabeled as
dedicated protocol assessments.

The GotaTun report explicitly excluded DAITA, which is strong evidence against
describing it as a DAITA audit. Dausos and Mimic expose management or executive
summaries rather than all detailed finding tickets, and the normalized records
retain that limitation.

## Post-quantum language needs qualification

The dataset distinguishes production, optional, claimed, absent, unknown, and
inapplicable states. It separately records whether the mechanism is a vendor
claim, documented public fact, or independently examined within an audit.

This prevents quantum-generated key material from being equated with a
standardized post-quantum key exchange and prevents an AEAD's key size from
being presented as the post-quantum mechanism. Exact KEM, signature, hybrid,
authentication, and rollout details should be stated whenever public evidence
supports them.

## Remaining coverage risk

The baseline is broad but cannot establish that every regional, white-label,
enterprise-adjacent, or newly launched provider technology has been found.
The watchlist identifies immediate candidates; the provider-by-provider census
in the population guide is the path to a stronger completeness claim.
