# Editorial use guide

The registry is designed to support reporting, comparison, and research. It is
not a security certification or purchasing recommendation.

## Minimum attribution

For any reported fact, include:

1. the registry baseline date;
2. the record name and provider;
3. the relevant source or audit report, not only the registry;
4. whether the statement is a provider claim or independently verified; and
5. any version, platform, beta, or audit-scope limitation that changes the
   reader's interpretation.

The generated dossier is a convenient source bundle. The canonical JSON is the
authoritative record when generated prose and data ever differ.

## Safe statistical language

State both scope and denominator. For example:

> In the 2026-07-13 registry baseline, 3 of 20 core records had a published
> dedicated protocol-level audit.

Do not shorten that to "three providers are audited": several records may
belong to one provider, an audit can cover a version rather than the current
service, and adjacent implementation audits use a different denominator.

Default headline counts use `scope=core`. A report specifically about
implementation diversity, traffic-analysis defenses, accelerators, or
cryptographic add-ons should query the corresponding adjacent kind instead.

## Audit wording

Prefer:

- "A public assessment of version X reported ...";
- "The public management summary says ...";
- "The report excluded ..."; and
- "The provider says the issue was fixed and the auditor retested it."

Avoid:

- "the protocol is secure";
- "the provider has never been audited" when only a protocol report was not
  found;
- "zero vulnerabilities" when a report states zero findings at one severity;
  and
- applying an app, infrastructure, or no-logs audit to a protocol design.

## Open-source wording

Use the `source_status` dimension, not a binary label:

- `full`: the material protocol or implementation is publicly available;
- `partial`: meaningful code is public, but an important component is absent;
- `base_only`: the standard base is public but the provider's differentiator
  is not; and
- `closed`: no material source implementation was located.

Always name the public repository and license. Do not imply that a commercial
service's infrastructure is open because a client or protocol core is open.

## Performance, censorship, and post-quantum claims

Provider benchmarks establish what a provider reported, not general
performance. State the device, network, comparator, and test sponsor for
independent results. A successful censorship test in one country or network is
not universal proof of resistance.

For post-quantum reporting, identify the KEM or signature scheme, whether the
construction is hybrid, the authentication path, rollout status, platforms,
and evidence class. If those details are unknown, preserve the uncertainty.

## Reproducible excerpts

Use the query tool to capture a clearly scoped subset:

```bash
python3 scripts/query.py --core-only --audit-status published_dedicated --format csv
python3 scripts/query.py --kind tunnel_protocol --source-status full --format json
python3 scripts/query.py --purpose restricted_networks --platform android
```

Archive the dated snapshot or record the canonical commit ID with the article's
research notes. Re-run the query before publication when the review queue shows
an overdue or fast-moving beta record.
