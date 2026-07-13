# Population and iteration guide

This is the operational roadmap for turning the initial census into a mature,
regularly maintained public dataset.

## Definition of "fully populated"

For this project, fully populated does not mean claiming knowledge of
undocumented private systems. It means:

- all in-scope candidates found by the documented discovery process have a
  disposition;
- every included record has the required identity, class, purpose,
  transparency, verification, deployment, maintenance, and evidence fields;
- every protocol-specific public audit has a normalized audit record;
- every material claim is traceable to a source ID;
- unknowns and negative searches have a date and review plan;
- all generated outputs reproduce from canonical data; and
- coverage gaps are visible in the review queue and statistics.

## Phase 1: Baseline census — completed for v0.1

1. Extract candidate names and claims from the seed discussion.
2. Search current provider pages and public repositories.
3. Add missing first-wave technologies.
4. Separate core tunnels/variants/stacks from adjacent implementations and
   feature layers.
5. Normalize shared technologies such as a single protocol deployed by several
   brands.
6. Add initial public protocol audits and explicit exclusions.

The initial release is a researched baseline, not the end of discovery.

## Phase 2: Provider-by-provider completeness audit

Work through a reproducible provider list rather than ad hoc searches:

1. Establish a provider universe from multiple reputable market lists and
   privacy-tool directories.
2. For each provider, inspect:
   - current protocol selection documentation;
   - desktop and mobile release notes;
   - trust/security/audit centers;
   - public GitHub/GitLab organizations;
   - support searches for protocol, proprietary, custom, stealth, obfuscation,
     camouflage, scramble, TCP, QUIC, and post-quantum; and
   - archived versions when a named feature disappeared.
3. Add a disposition to `research-status.json` even when no record is included.
4. Record provider review date and reviewer notes.

Priority gaps from the initial pass are already listed in the watchlist,
including smaller/regional providers and sparse proprietary claims.

## Phase 3: Deep technical dossiers

For each core record, seek:

- handshake and authentication design;
- control/data channel distinction;
- encapsulation and transport behavior;
- cipher suites, KDFs, signatures, and rekeying;
- post-quantum parameter sets and hybrid composition;
- address assignment and session metadata design;
- MTU/fragmentation behavior;
- mobility and reconnect behavior;
- obfuscation threat model and fingerprinting limitations;
- client/server implementation languages;
- configuration interoperability;
- self-hosting or third-party adoption; and
- protocol versioning.

Only add fields supported by public evidence. A well-labeled unknown is better
than reconstructing a closed protocol from marketing prose.

## Phase 4: Audit backfill

1. Search provider trust centers and auditor indexes.
2. Retrieve the full public report where possible.
3. Record exact fieldwork dates, version/commit, scope, exclusions, findings,
   remediation, and retest.
4. Link app/service audits as `published_related` only when relevant.
5. Recheck "no public audit found" conclusions every quarter.
6. Track unpublished/announced audits separately from completed public audits.

Important backlog: identify whether current full app audits explicitly covered
specific obfuscation layers rather than merely including the app that exposes
them.

## Phase 5: Independent evidence

Vendor documentation can establish design claims and availability, but not
real-world effectiveness. Add independent evidence for:

- reproducible speed/latency/energy testing;
- restricted-network or censorship performance;
- protocol fingerprinting research;
- source-code review outside commissioned audits;
- interoperability testing; and
- incident, regression, or remediation reporting.

Store the test conditions and avoid generalizing one network/device result.

## Phase 6: Historical lifecycle

Add event records or a normalized change log when the baseline stabilizes:

- announcement;
- first public beta;
- general availability;
- platform expansion;
- material cryptographic change;
- source release or license change;
- audit/retest;
- compatibility incident;
- deprecation; and
- retirement.

Until an event schema is introduced, `latest_material_update` and source dates
capture only the latest relevant state.

## Phase 7: Maintenance automation

Near-term:

- monthly URL and redirect checks;
- due-date review queue;
- repository release/archival checks;
- deterministic builds in continuous integration; and
- quarterly snapshots.

Later, after stable identifiers and maintainer capacity:

- GitHub API checks for last release and license drift;
- RSS monitoring for provider and auditor feeds;
- diff alerts for high-value technical pages;
- automated candidate discovery that opens review issues; and
- signed release artifacts with checksums.

Automation must create review prompts, not silently convert page changes into
facts.

## Quality gates for each release

- `make check` passes on a clean checkout.
- No canonical record lacks first-party evidence.
- Every audit relationship resolves in both directions.
- Generated files are current.
- Source-health anomalies are manually triaged.
- Core records overdue for review are either updated or disclosed.
- Statistics use the correct scope and denominator.
- The changelog states material dataset changes.
- A dated snapshot is created for a citable release.

## Recommended next iteration

The highest-value next pass is the provider-by-provider completeness audit,
followed by audit backfill for the closed core protocols. This is more valuable
than adding speculative cryptographic detail because it tests census coverage
and the strongest differentiator in the dataset: whether public protocol-level
verification actually exists.
