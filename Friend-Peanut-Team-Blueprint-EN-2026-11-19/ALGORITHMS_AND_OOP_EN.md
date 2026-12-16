# Algorithms, OOP and Execution Rules

These are design algorithms, not deployed services. Each workflow needs explicit input/output, invariants, transaction scope and failure behavior. Use exact decimal arithmetic and UUID identities. Reauthorize before returning an idempotent response so a revoked session cannot retrieve protected data.

## ALG-01 Authentication, MFA and external access

```text
Validate request size and CSRF; normalize username; apply bounded rate limits.
Load user and verify the password with the approved versioned password hasher.
On failure: update bounded failure/lockout state and record a redacted security event.
Reject inactive/locked accounts without issuing an authenticated session.
Resolve LAN/VPN from trusted connection context, not client headers.
For VPN: require an enabled remote account, approved bound device and MFA.
Select first-password-change, MFA setup/verification or authenticated next step.
Issue a short-lived one-use challenge bound to a separate protected cookie.
Lock the MFA credential during verification; reject replayed accepted time steps.
Consume the challenge and create one opaque server-side session with security stamp.
Never log or cache passwords, OTPs, secrets or cookies.
```

Recovery codes are hashed and consumed once in a transaction. Administrative reset requires users.manage, recent MFA and a reason, revokes sessions and forces a first password change. A B-tree lookup costs O(log n); query count is bounded, while password-hash cost is deliberate, rate-limited and concurrency-bounded.

## ALG-02 Atomic stock posting and idempotency

```text
Authorize current actor, action, resource scope, trusted channel and required MFA.
Validate DTO, policy and exact decimal representability.
Begin READ COMMITTED transaction.
Reserve (actorId, method + concrete resource path, idempotencyKey).
Completed same hash: finish the lookup transaction and replay authorized success.
Existing key with different hash: roll back and return IDEMPOTENCY_CONFLICT.
Lock the canonical document FOR UPDATE; require APPROVED and expected version.
Resolve approved item/unit/factor snapshot/lot; build signed stock effects.
Aggregate effects by (itemId, warehouseId, lotId).
Upsert missing zero balance rows, then lock all affected keys in sorted order.
Require availability, or explicit override request + permission + nonempty reason.
Insert unique posting batch and immutable ledger; update cache and versions.
Mark the header POSTED; append redacted audit and saved successful response.
Commit all writes; on any failure roll back and classify the safe response.
```

Aggregate k lines in O(k), sort u distinct keys in O(u log u), and batch I/O. A nonexistent balance row cannot be protected by FOR UPDATE alone; create it with unique-key collision handling inside the transaction. Retain idempotency results for the approved interval; document state independently prevents another posting after key expiry. Do not cache authentication secrets. Unknown HTTP outcomes reuse the same key and payload.

## ALG-03 Transfers, stock counts and reversals

Transfers write -q to the source and +q to the destination for the same item, lot and unit in one transaction; warehouses must differ. The client never creates the second side separately.

Counts retain a snapshot and cutoff time. Finalization locks relevant keys and accounts for subsequent movements under the agreed cutoff policy. A stale reference requires review. Finalization creates an ADJUSTMENT DRAFT for normal approval/posting and never overwrites the balance directly.

Reversal locks the original, verifies POSTED state, absence of a prior reversal, current availability and downstream dependencies, then creates and posts inverse effects and the reversal link atomically. Preserve the original header and lines. A consumed downstream output prevents a blind reversal that would break lineage or create an unauthorized negative balance. Derive effectiveStatus from the link.

## ALG-04 Manufacturing and the two Nesba paths

Count each external input once. Every output belongs to a stage and lot; internal consumption refers to sourceOutputId. DIRECT moves intermediate material through stage links without artificial stock receipt/issue pairs. STORED records an actual intermediate receipt and a later source-linked issue. Posting references and batch uniqueness prevent duplication.

```text
External inputs = final outputs + final by-products + approved losses + closing WIP.
Unexplained difference = external inputs minus the right-hand-side total.
Resolve differences under approved rules; never invent a tolerance to hide them.
Do not sum every internal stage input/output as independent external production.
Lock recovered source output before allocating reprocessing quantity.
Require previous allocations + requested quantity <= recovered source quantity.
Reject cycles in order/output lineage.
```

Flow reconciliation costs O(V+E) over relevant stages/links. Order approval fixes stage material data and makes stages READY. Stage posting writes its stock effects once; order closure does not repeat them. Reversals of dependent stages/orders need an approved safe dependency workflow. Nesba is not automatically final loss.

## ALG-05 Journals and settlements

Require at least two journal lines; each has exactly one positive debit/credit side on a postable account. Compare decimal totals exactly, without epsilon. Posting requires authorization, MFA, scope and the approved financial period. The deferred database balance trigger complements domain validation. Reversal creates a new balanced entry and a unique original/reversal link.

Settlement locks the funding financial document and open items in stable id order. Check party, currency, type, posted state and remaining amounts. Prevent allocations exceeding either the funding amount or debt. Derive outstanding amounts from original values and posted allocations/reversal allocations; never directly edit a paid total. Reversal allocations reference and offset originals without deletion. Automatic accounting remains gated.

## ALG-06 Units, search and hierarchy checks

Validate conversion dimensions, item applicability and effective dates; prevent overlapping conversions using an appropriately locked update scope. Preserve the factor snapshot on the document. Reject unrepresentable quantity precision instead of silently rounding. Mass items use the approved KG base; unresolved packaging units remain pending.

Use one Arabic normalization service for search/write while retaining original display text. Aliases resolve to the same item id, not another stock identity. Distinct peeled/roasted grades and shell/skin items remain distinct. Choose and measure actual indexes; a normal B-tree does not automatically accelerate arbitrary substring search. An optional pg_trgm migration requires explicit extension approval.

Reject self-parenting and hierarchy/lineage cycles using DFS in O(V+E) or a bounded parameterized recursive query with suitable concurrency control. A pre-check alone does not prevent two concurrent updates from creating a cycle.

## ALG-07 Reconciliation and legacy migration

Aggregate the ledger in the database by item/warehouse/lot/base unit and compare with the cache using a full-key comparison that includes missing keys. Report differences first. Administrative cache rebuilding derives the cache from the ledger under the documented lock/maintenance policy; it does not fabricate balancing ledger movements. Aggregation is O(n) over the examined ledger.

Legacy import hashes the source and mapping version, validates format/size, stages rows, normalizes/maps data, reports row errors, rehearses reconciliation, obtains approval and commits through domain workflows with unique source references. Preserve originals and rollback evidence. No silent partial import or disk erasure. The source-hash/mapping-version uniqueness check prevents accidental repeated imports.

## ALG-08 Flutter failure behavior

Use View -> BLoC -> UseCase -> Repository interface -> RemoteDataSource -> API. Keep the request key and payload until an uncertain outcome is resolved. A version conflict offers refresh/review instead of overwrite. A 401 invalidates authenticated state; a 403 shows denial; POLICY_PENDING shows the required decision; a 503 shows service unavailability. Do not show success because a simulated delay ended. Emit immutable states, cancel unnecessary requests and dispose controllers/subscriptions.

## OOP responsibilities

Quantity, Money and DocumentNumber are value objects. StockDocument, ProductionOrder and JournalEntry are aggregates. MaterialFlowReconciler is a pure domain service. PostingService coordinates transactions rather than becoming a God class containing every domain rule. Infrastructure implements the application ports. Test domain invariants separately from SQL/locking, HTTP/session behavior and widgets.
