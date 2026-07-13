# Evidence and verification policy

## Source hierarchy

Use the strongest source that can support the exact field:

1. public specification, source repository, tagged release, or full audit;
2. official technical documentation, support article, or release note;
3. official announcement or vendor technical overview;
4. standards body, academic paper, or auditor publication;
5. reputable independent technical reporting or testing;
6. secondary review, used only for discovery or clearly labeled context.

Search snippets, affiliate pages, anonymous posts, and AI-generated answers are
leads, not evidence.

## Claim states

Each assertion must be understood as one of:

- `documented_fact`: directly observable in a primary source;
- `vendor_claim`: the provider asserts performance, security, or behavior;
- `independently_verified`: a matching independent scope confirms it;
- `maintainer_assessment`: a transparent classification derived from rules; or
- `unknown`: not enough public evidence.

Summaries must preserve that distinction. "The provider says it is 30% faster"
must not become "it is 30% faster."

## Audit rules

An audit entry records:

- auditor;
- fieldwork and report dates when known;
- public report URL;
- reviewed version/commit when disclosed;
- scope type;
- findings by severity when public;
- remediation/retest state; and
- explicit exclusions.

No-logs, infrastructure, app, and protocol audits answer different questions.
One cannot stand in for another. A report that excludes a feature is positive
evidence that the feature was not audited.

An audit is a time-bounded examination, not a guarantee. "No critical finding"
does not mean "no vulnerabilities."

## Negative findings

Use `no_public_protocol_audit_found` only after checking:

- the provider trust/security center;
- protocol/product documentation;
- public repositories and security advisories;
- auditor report indexes; and
- reputable coverage likely to link a report.

Record the review date. Never translate that value to "never audited" or
"definitely closed" outside the stated public-evidence context.

## Source lifecycle

The source register records `accessed_on` and optional `publication_date`.
Automated link checks are diagnostic:

- 2xx: reachable;
- 3xx: inspect the destination;
- 401/403/429: blocked or rate-limited, not broken;
- 404/410: candidate for manual verification;
- timeout/5xx: retry before changing data.

Important disappearing sources should receive an archive URL when legally and
technically appropriate. The repository stores metadata and short factual
summaries, not copies of copyrighted articles or reports.
