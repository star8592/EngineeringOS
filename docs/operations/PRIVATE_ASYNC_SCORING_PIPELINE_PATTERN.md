# Private asynchronous scoring pipeline pattern

Status: reusable engineering pattern; isolated end-to-end proven, production activation pending.

## Problem and intended use

Use this pattern when a web application must accept a bounded, consented media submission, hand expensive inference to a remote worker, and return a durable report without making the browser request wait for model inference. It is appropriate when the existing billing database must remain isolated from new scoring data and when raw media must not be readable by ordinary application or reporting roles.

The reference implementation is the SOC THINK Wuhan oral-practice scoring pipeline, R96/R97. This document records a reusable architecture, not a claim that the pattern is production-certified for every project.

## Reference architecture

1. **Web ingress** authenticates the existing parent session, validates same-origin mutation, checks a short-lived one-use ticket, confirms a private stage-key file, and writes only through a dedicated ingress database identity.
2. **Scoring database** owns the ticket, consent, encrypted staged media, queue state, lease, erasure tombstone and immutable report. It is a separate database; the existing billing database is not a fallback.
3. **Worker** claims one task through a narrow database function, decrypts only that task, calls a private loopback-forwarded inference service, renews a bounded lease, and submits a signed report to the archive service.
4. **Archive** independently validates the parent identity, attempt, paper, current session version, consent and lease before committing the report through a single fenced database function.
5. **Reader** uses a separate owner-scoped report/status function. It has no raw staging-table access and cannot claim or complete jobs.

The worker does not expose a public HTTP route. The inference and archive endpoints bind to loopback and are reached through private local transport only.

## State, concurrency and fencing

- Keep the database queue as the source of truth. Claim one eligible row using **SELECT ... FOR UPDATE SKIP LOCKED**, then assign a unique lease ID, start time, expiry and bounded attempt count.
- Use SKIP LOCKED only for queue consumers. PostgreSQL explicitly warns that it returns an inconsistent view and is not appropriate for general-purpose reads; its intended use includes reducing contention among multiple queue consumers.
- Do not hold a database transaction open during model inference. The lease is the cross-process fence: every renewal and completion must match the attempt ID, lease ID, manifest digest, active consent and current session version.
- Renew the short lease only while the worker is alive and authorized. Impose a hard maximum lifetime and retry cap; a stale worker must not be able to complete after a replacement worker takes over.
- Serialize completion, revocation and cleanup using one stable lock order. This avoids cleanup/revocation racing with report completion.
- Make archive insertion idempotent and owner/attempt scoped. A unique attempt ID, immutable manifest digest and opaque erasure tombstone prevent duplicate or delayed delivery.
- Two workers racing for one queued task must result in exactly one claim. The losing worker should return idle, not run inference or create a second report.

## Data and permission boundaries

Use separate NOLOGIN privilege groups and separate runtime LOGIN identities:

| Runtime identity | Allowed operations | Explicitly denied |
|---|---|---|
| Ingress | issue/claim ticket, grant/revoke consent, stage encrypted submission | load/decrypt staged media, claim inference job, archive report |
| Worker | claim, load through a scoped function, renew/finish lease, cleanup expired staging | direct staging-table SELECT, report completion/archive |
| Archive | inspect attempt and lease, commit fenced report | claim jobs, direct staging-table SELECT, raw archive writer |
| Reader | owner-scoped report and status functions | claim jobs, stage access, report completion |

The worker must not connect as PostgreSQL superuser or use the billing application's connection pool. The archive and reader should not receive direct table privileges when a SECURITY DEFINER function can enforce the required scope. Keep the runtime identities NOLOGIN until credentials are deliberately provisioned; set SCRAM credentials interactively rather than embedding them in SQL, shell history or repository files.

Consent revocation and report erasure are separate operations. Revocation stops future work and removes staged audio; explicit report erasure deletes the archived report and leaves only an opaque tombstone. Do not silently conflate the two policies.

## Feature gates and release discipline

- Production enablement requires an explicit feature flag, the exact dedicated database name, loopback-only database host, and the expected runtime identity for both ingress and reader pools.
- A malformed or absent scoring configuration must fail closed. Never silently fall back to the billing database.
- Validate stage-key file ownership, link count, permissions and format. Keep stage-encryption, archive-HMAC and inference-RPC keys distinct. Do not rotate stage keys while jobs encrypted with the old key remain pending.
- Run archive and worker as separate systemd units with loopback-only network allow-lists, read-only filesystem sandboxing, no-new-privileges, bounded CPU/memory, restart policy and explicit health checks.
- Install the private services while the public ingress flag remains off. Run synthetic production E2E and controlled concurrency acceptance before enabling student submission.
- A release artifact being uploaded or a service unit being syntactically valid is not proof that it is active. Track built, uploaded, activated and production-verified separately.

## Evidence from the reference implementation

Source: [Kangaroo-Practice-Simulator R96/R97 commit](https://github.com/star8592/Kangaroo-Practice-Simulator/commit/11239d23463b9e51bedf97a5f1afa72bfbad216e).

- Isolated PostgreSQL 18 tests cover AEAD tamper rejection, ticket scope, manifest binding, origin and identity checks, immutable retry, consent revocation, lease renewal, role matrix and cleanup.
- A real synthetic model run produced an 18-item report: 8 choice tasks, 1 synthetic speech clip and 9 empty clips. The latest run took 64.225 seconds and peaked at 9.3 GB host memory with swap use at zero.
- Two concurrent worker claimers competed for one queued job: one completed, one returned idle, and no duplicate report was created. This proves duplicate-claim fencing, not simultaneous model-inference throughput.
- The production scoring database was provisioned with empty job/stage/report tables. At the recorded checkpoint, runtime LOGIN roles were not provisioned, archive and worker services were inactive, the private archive port had no listener, and the public feature flag remained disabled. The R97 artifacts were checksum-verified on the host but not activated.

Reference implementation details and blockers are recorded in [WUHAN R96 production ingress split](https://github.com/star8592/Kangaroo-Practice-Simulator/blob/feat/wuhan-2027-commerce-launch-preparation-20261127/docs/WUHAN_R96_PRODUCTION_INGRESS_SPLIT_20261129.md).

## External technical references

- [PostgreSQL 18 SELECT and SKIP LOCKED](https://www.postgresql.org/docs/18/sql-select.html): row-locking semantics and the queue-consumer caveat.
- [PostgreSQL CREATE ROLE](https://www.postgresql.org/docs/18/sql-createrole.html): NOLOGIN groups, LOGIN identities and INHERIT behavior.
- [systemd.exec](https://freedesktop.org/software/systemd/man/latest/systemd.exec.html): ProtectSystem, ProtectHome, address-family restrictions and filesystem sandboxing.
- [systemd.resource-control](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html): IPAddressAllow/IPAddressDeny filtering and resource controls.
- [node-postgres Pool API](https://node-postgres.com/apis/pool): bounded pool sizing, waitingCount, client release and idle-client error events.

## Adoption checklist

- [ ] Separate scoring database and explicit production feature gate.
- [ ] Four runtime identities with verified least-privilege matrix.
- [ ] Ticket, consent, encrypted staging, lease and erasure contracts tested.
- [ ] Duplicate-claim and stale-lease fencing tested with competing workers.
- [ ] Actual representative media workload tested; synthetic and production evidence clearly distinguished.
- [ ] Archive and worker run only on loopback/private transport with resource limits.
- [ ] Report reads are owner-scoped and isolated from raw media.
- [ ] Rollback leaves the existing billing and practice services intact.
- [ ] Production activation has a real receipt, health evidence and business-flow verification.
- [ ] Lessons, limitations and adoption status are linked back into EngineeringOS.

