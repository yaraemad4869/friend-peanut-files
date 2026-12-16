# Backend Engineering Charter & Quality Standards (.NET)

> **"Our goal is not merely to build software that works, but to engineer systems that are maintainable, secure, scalable, testable, and immediately understandable to any engineer who follows us."**

---

## Executive Summary & Vision

Starting today, we are fundamentally redefining how we engineer Backend systems. 

Being a junior or newer engineer does not mean operating with a junior mindset. Every team member is expected to adopt a **Senior Engineering Mindset** by adhering to disciplined processes. Artificial Intelligence (AI) is our force multiplier to assist and augment our technical capabilities—**not a tool to outsource our thinking, critical judgment, or accountability**.

---

## Quick Navigation

1. [No Direct Coding Without Complete Understanding](#1-no-direct-coding-without-complete-understanding)
2. [Every Feature Begins with Rigorous Analysis](#2-every-feature-begins-with-rigorous-analysis)
3. [Clean Architecture: Domain Independence](#3-clean-architecture-domain-independence)
4. [Clean Code: Write for Humans First](#4-clean-code-write-for-humans-first)
5. [SOLID Principles Without Overengineering](#5-solid-principles-without-overengineering)
6. [Dependency Injection & Service Lifecycles](#6-dependency-injection--service-lifecycles)
7. [Asynchronous Programming (Async / Await Done Right)](#7-asynchronous-programming-async--await-done-right)
8. [Database Engineering as a Critical Architectural Decision](#8-database-engineering-as-a-critical-architectural-decision)
9. [Entity Framework Core (EF Core) Best Practices](#9-entity-framework-core-ef-core-best-practices)
10. [RESTful API Design & Contract Consistency](#10-restful-api-design--contract-consistency)
11. [Input Validation: Zero-Trust Policy](#11-input-validation-zero-trust-policy)
12. [Application Security from Day Zero](#12-application-security-from-day-zero)
13. [Authorization: Authentication ≠ Authorization](#13-authorization-authentication--authorization)
14. [Defensive Error Handling Strategy](#14-defensive-error-handling-strategy)
15. [Structured Logging & System Observability](#15-structured-logging--system-observability)
16. [Comprehensive Automated Testing Strategy](#16-comprehensive-automated-testing-strategy)
17. [Mandatory Test Cases Matrix](#17-mandatory-test-cases-matrix)
18. [Disciplined Code Review (Self & Peer Review)](#18-disciplined-code-review-self--peer-review)
19. [Git Hygiene & Pull Request Standards](#19-git-hygiene--pull-request-standards)
20. [Architectural & Engineering Documentation](#20-architectural--engineering-documentation)
21. [Strict Definition of Done (DoD)](#21-strict-definition-of-done-dod)
22. [AI Usage Philosophy: Architect, Not Autopilot](#22-ai-usage-philosophy-architect-not-autopilot)
23. [AI Prompting for System Analysis & Design](#23-ai-prompting-for-system-analysis--design)
24. [AI Prompting for Unbiased Code Review](#24-ai-prompting-for-unbiased-code-review)
25. [AI Prompting for Threat Modeling & Security Audits](#25-ai-prompting-for-threat-modeling--security-audits)
26. [Never Copy/Paste AI-Generated Code Blindly](#26-never-copypaste-ai-generated-code-blindly)
27. [The 9 Golden Pre-Merge Questions](#27-the-9-golden-pre-merge-questions)
28. [Team Standard: Software Engineer vs. Code Writer](#28-team-standard-software-engineer-vs-code-writer)
29. [The Ultimate Engineering Objective](#29-the-ultimate-engineering-objective)
30. [The Golden Rule: Radical Transparency & Zero Concealment](#30-the-golden-rule-radical-transparency--zero-concealment)

---

## 1. No Direct Coding Without Complete Understanding
Before you write a single line of code, you must thoroughly investigate and understand:
* **Business Requirement:** What real-world business problem are we solving?
* **Acceptance Criteria:** What explicit conditions must be satisfied for this feature to be approved?
* **Expected Behavior:** What is the nominal, expected system workflow?
* **Edge Cases:** What boundary conditions or abnormal inputs might occur?
* **Failure Scenarios:** How does the system degrade when individual components or dependencies fail?
* **Security Requirements:** What access controls, encryption, and authorization rules are required?
* **Performance Considerations:** What are the expected latency thresholds and throughput volumes?
* **Data Requirements:** What schema constraints, field limits, and relationships are impacted?
* **Dependencies:** What internal layers and third-party systems are involved?

> **Golden Rule:** If anything is ambiguous or missing, **ask and clarify before writing code**. Never hallucinate or assume business requirements on your own.

---

## 2. Every Feature Begins with Rigorous Analysis
Prior to implementation, each feature must be analyzed through three essential lenses:

### Functional Requirements
Define unambiguously: exactly what must the feature do step-by-step?

### Non-Functional Requirements
* **Performance:** Maximum acceptable response times, memory footprint, CPU utilization.
* **Security:** Threat mitigations, least privilege access, audit trails, and data protection.
* **Scalability:** System behavior under multi-tenant or 10x traffic expansion.
* **Availability & Reliability:** Fault tolerance, circuit breaking, uptime assurances.
* **Maintainability:** Code structure that allows seamless modifications months later.

### Edge Cases Analysis
You must actively ask and document:
- What happens if the input is incomplete or malformed?
- What happens if the target resource does not exist?
- What happens if the caller lacks authorization?
- What happens if the exact same request is executed concurrently (Idempotency)?
- What happens when a timeout occurs?
- What happens if the primary database fails or locks?
- What happens if a downstream third-party service drops offline?
- What happens if an adversary passes an unexpected, oversized payload?

---

## 3. Clean Architecture: Domain Independence
Every new feature must honor and protect our architectural boundaries.

> **Core Axiom:**  
> **Business Logic must NEVER depend on Infrastructure.**

### Strict Layer Responsibilities:
1. **Domain Layer:** Pure enterprise entities, value objects, domain logic, and repository contracts (interfaces). Has **zero dependencies** on external libraries, frameworks, or databases.
2. **Application Layer:** Use cases, commands, queries, event handlers, DTOs, and cross-cutting validation pipelines. Depends only on the Domain.
3. **Infrastructure Layer:** Concrete implementations of repositories, EF Core DbContext, messaging brokers, storage adapters, and external APIs.
4. **API / Presentation Layer:** Controllers, minimal endpoints, HTTP request/response mappings, filters, and middleware pipelines.

### Architectural Violations (Strictly Prohibited):
- Leaking business logic into Controllers or Endpoints.
- Embedding business rules inside Repositories.
- Sneaking domain rules into EF Core Model Configurations.
- Dumping arbitrary logic into Middlewares or global static Helper classes.
- Adding third-party packages casually: before adding any NuGet package, ask: *"Why do we need this? Can it be solved cleanly with native .NET capabilities?"* Never install a package merely to avoid writing 15 lines of clean code.

---

## 4. Clean Code: Write for Humans First
Code must be obvious, concise, self-documenting, testable, and DRY (Don't Repeat Yourself).

### Strictly Forbidden:
- **God Methods:** Functions that span dozens of lines or violate single responsibility.
- **God Classes:** Types handling 20 different responsibilities.
- **Ambiguous Names:** Variables named `data`, `obj`, `temp`, `result2`, `val`.
- **Magic Numbers & Magic Strings:** Unexplained numbers or hardcoded strings without typed constants or Enums.
- **Dead Code:** Abandoned classes, obsolete methods, or commented-out code blocks.
- **Excusing Bad Code with Comments:** Refactor confusing code to be self-explanatory rather than writing paragraphs explaining why it is brittle.
- **Deeply Nested Conditionals:** Avoid arrowhead anti-patterns; use early return Guard Clauses.
- **Swallowed Exceptions:** Catching generic exceptions with empty catch blocks.

> **Universal Rule:**  
> *"Write code for humans first, computers second."*

---

## 5. SOLID Principles Without Overengineering
Continuously evaluate code against the five SOLID tenets:
* **Single Responsibility:** A class or module should have one, and only one, reason to change.
* **Open/Closed:** Open for extension, closed for direct destructive modification.
* **Liskov Substitution:** Derived types must be completely substitutable for their base abstractions without altering program correctness.
* **Interface Segregation:** Lean, client-specific interfaces are infinitely superior to bloated, general-purpose contracts.
* **Dependency Inversion:** Depend upon abstractions, not upon concrete implementations.

> **Anti-Overengineering Warning:**  
> SOLID does not mean creating an interface for every single class or building 5 layers of indirection where one simple class suffices. If an abstraction provides no tangible value (e.g., testability, substitutability, or distinct implementations), **do not create it**.

---

## 6. Dependency Injection & Service Lifecycles
Every dependency must be justified, transparent, and injected via constructor injection.

### Prohibitions:
- Using `new` to instantiate services inside business logic without architectural justification.
- Employing the Service Locator anti-pattern (`serviceProvider.GetService<T>()`).
- Relying on static services that disguise dependencies and inhibit testing.
- Maintaining mutable global state.

### Service Lifetimes Mastery:
* **Transient:** Created each time they are requested. Ideal for lightweight, stateless utility operations.
* **Scoped:** Created once per client request (connection). Standard for DbContexts and business use-case handlers.
* **Singleton:** Created once across the entire application lifecycle. Beware of memory leaks and race conditions. **Never inject a Scoped service into a Singleton service!**

---

## 7. Asynchronous Programming (Async / Await Done Right)
In .NET, improper asynchronous patterns rapidly lead to thread pool starvation and catastrophic deadlocks.

### Fatal Anti-Patterns:
- Calling `.Result` or `.Wait()` on asynchronous tasks.
- Invoking blocking synchronous calls (e.g., `Thread.Sleep`) inside an asynchronous call chain instead of `Task.Delay`.
- Marking methods `async` when they contain no asynchronous `await` operations.
- Omitting `CancellationToken` in I/O-bound database queries and HTTP calls.

### Mandatory Best Practices:
* **Propagate Cancellation:** Thread `CancellationToken` through all I/O calls to terminate server workload immediately when a client disconnects.
* **Timeouts:** Establish explicit timeouts on remote network and storage requests.
* **Resilient Retries:** Implement exponential backoff for transient network glitches (e.g., via Polly / Microsoft.Extensions.Resilience).
* **Deterministic Disposal:** Use `await using` or `using` blocks to guarantee resource reclamation.

---

## 8. Database Engineering as a Critical Architectural Decision
Database modifications are permanent engineering decisions that directly dictate system survivability:

### Mandatory Checklist:
* **Schema & Relationships:** Sound relational integrity, proper foreign key cascades, and cardinality.
* **Data Types & Constraints:** Optimal data types (e.g., `decimal(18,4)` for money, not `float`), string length caps, and NOT NULL defaults.
* **Foreign Keys & Unique Constraints:** Enforce data integrity at the database layer, not just in application code.
* **Indexing Strategy:** Index fields targeted by filters, joins, and sorting. Avoid redundant indexes that degrade write operations.
* **Transactions & Concurrency:** Wrap multi-entity updates in atomic transactions; implement optimistic concurrency (`RowVersion`) for high-contention records.
* **Query Efficiency & N+1 Prevention:** Inspect compiled SQL output; ensure queries execute single roundtrips.
* **Pagination:** Compulsory on every collection query.
* **Migrations:** Scrutinize generated EF Core migration scripts before applying them. Verify idempotent execution and rollback safety.

> **The One Million Records Question:**  
> Never approve a query because it ran quickly against 50 mock records. Always ask:  
> **"What will happen when this table contains 1,000,000 records?"**

---

## 9. Entity Framework Core (EF Core) Best Practices
* **AsNoTracking:** Mandatory for all read-only queries (`.AsNoTracking()`) to bypass change tracking overhead.
* **Controlled Inclusions:** Never blindly chain `.Include()`. Beware of cartesian explosion; use `.AsSplitQuery()` or separate projections where appropriate.
* **Direct Projections:** Select only the columns needed via `.Select(x => new DTO { ... })`.  
  *(If the client needs 3 columns, do not transfer 30 columns from the database engine!)*
* **Avoid N+1 Queries:** Disable implicit lazy loading on hot paths; prevent querying child properties inside iteration loops.
* **Batched Persistence:** Never call `await SaveChangesAsync()` inside loops; batch operations and commit once per unit of work.

---

## 10. RESTful API Design & Contract Consistency
APIs are public contracts that require strict consistency and predictability:
* **HTTP Verbs:** Adhere to semantic conventions (`GET` for reads, `POST` for creation, `PUT/PATCH` for mutations, `DELETE` for removal).
* **Resource-Centric Routes:** Pluralized, intuitive hierarchy (e.g., `/api/v1/orders/{id}/items`).
* **Standard Status Codes:**
  - `200 OK` / `201 Created` / `204 No Content`
  - `400 Bad Request` / `401 Unauthorized` / `403 Forbidden` / `404 Not Found` / `409 Conflict`
  - `422 Unprocessable Entity` / `500 Internal Server Error`
* **Standardized Error Envelope:** Implement RFC 7807 (Problem Details). No endpoint is permitted to return arbitrary custom error schemas.
* **Collection Standards:** Enforce maximum page limits (`pageSize <= 100`), deterministic sorting, and explicit filtering.
* **API Versioning:** Version endpoints (`/api/v1/...`) to avoid breaking downstream consumers during evolutionary updates.

---

## 11. Input Validation: Zero-Trust Policy

> **Universal Postulate:**  
> **Every client input is UNTRUSTED until rigorously proven otherwise.**

### Exhaustive Validation Rules:
* **Presence & Length:** Validate mandatory presence, minimum/maximum lengths, and boundary values.
* **Format & Encodings:** Sanitize and validate via regex (emails, phone numbers, identifiers).
* **Domain & Business Invariants:** Check account balances, state machine transitions, and entity status limits.
* **Cross-Field Validation:** Validate interdependent attributes (e.g., `EndDate >= StartDate`).

> **Security Alert:** Never rely on frontend validation. Frontend validation exists exclusively for UX; backend validation is the definitive line of defense.

---

## 12. Application Security from Day Zero
Security is an architectural foundation, not a pre-launch checklist item.

> **The True Security Question:**  
> Do not ask *"Does the API work?"*  
> Ask: **"Can an adversary exploit this API in ways the developer never intended?"**

### Core Security Threat Matrix:
* [ ] **Authentication:** Rigorous identity validation, secure token verification, and session invalidation.
* [ ] **Authorization:** Enforce granular operation-level and resource-level checks.
* [ ] **IDOR / BOLA Prevention:** Ensure users cannot access or alter resources belonging to other tenants.
* [ ] **Broken Access Control:** Prevent privilege escalation through manipulated payloads or headers.
* [ ] **Injection Prevention:** Zero raw string concatenation; use parameterized queries for SQL, ORMs, and OS commands.
* [ ] **XSS & Output Sanitization:** Escape and sanitize all user-supplied content reflected to consumers.
* [ ] **Mass Assignment Defense:** Never bind raw request payloads directly to database entities; use strict DTOs.
* [ ] **Secrets Management:** Zero plaintext credentials or API keys in code or Git repositories. Use environment variables and secret vaults.
* [ ] **Cryptographic Storage:** Hash passwords exclusively with modern, slow algorithms (Argon2id, PBKDF2 with unique salts).
* [ ] **Rate Limiting:** Protect public and authenticated routes against brute-force and credential-stuffing attacks.
* [ ] **File Upload Security:** Validate MIME types and file signatures (magic bytes), randomize storage filenames, and store in isolated object storage.
* [ ] **SSRF Mitigation:** Whitelist acceptable outbound network targets; never blindly invoke client-provided URLs.
* [ ] **Hardened Headers & CORS:** Explicit CORS origins, HSTS, X-Content-Type-Options, and Content-Security-Policy headers.
* [ ] **Dependency Audits:** Continually scan dependencies for known CVEs.

---

## 13. Authorization: Authentication ≠ Authorization

> **Fundamental Principle:**  
> The fact that a user is successfully logged in does NOT entitle them to access or modify every resource.

For every single mutating and querying operation, ask:
> *"Does this authenticated user have explicit permission to execute this operation on this specific resource ID?"*

### Resource-Level ID Verification:
- `User IDs`
- `Order IDs`
- `Invoice IDs`
- `Document IDs`
- `Company / Tenant IDs`

**Never trust an ID submitted in the URL or payload.** Cross-reference the requested resource's ownership with the authenticated user's verified token claims.

---

## 14. Defensive Error Handling Strategy

### Prohibited Code:
```csharp
// SWALLOWING EXCEPTIONS IS AN ENGINEERING OFFENSE
try
{
    // ...
}
catch (Exception ex)
{
    // Silent failure
}
```

- Never leak internal stack traces, SQL syntax, or internal infrastructure details to the client.
- Never write useless log messages such as `"Something went wrong."`

### Proper Strategy:
* **Centralized Exception Middleware:** Intercept unhandled exceptions globally and translate them into RFC 7807 Problem Details.
* **Semantic Error Categorization:**
  - Validation Failures (`400 Bad Request` / `422 Unprocessable Entity`)
  - Domain Rule Breaches (`400 Bad Request` / `409 Conflict`)
  - Resource Absence (`404 Not Found`)
  - Identity & Access Violations (`401 Unauthorized` / `403 Forbidden`)
  - Infrastructure Failures (`500 Internal Server Error` with an opaque, logged Correlation ID)

---

## 15. Structured Logging & System Observability
Every production system must provide immediate answers to: **"What occurred, when, in which component, and why?"**

### Observability Pillars:
* **Structured JSON Logging:** Use modern logging frameworks (e.g., Serilog) that capture structured, queryable properties rather than plain strings.
* **Disciplined Log Levels:** Accurately delineate between `Trace`, `Debug`, `Information`, `Warning`, `Error`, and `Critical`.
* **Distributed Tracing:** Propagate `CorrelationId` and `TraceId` across all internal workflows and downstream calls.
* **Health Checks & Telemetry:** Expose operational readiness and liveness probes (`/healthz`).
* **Zero Sensitive Data Logging:** Never log passwords, tokens, API keys, or Personally Identifiable Information (PII).

---

## 16. Comprehensive Automated Testing Strategy
No feature is complete simply because "it worked once on my machine."

```mermaid
graph TD
    A[Testing Pyramid] --> B[Unit Tests: Domain & Business Rules]
    A --> C[Integration Tests: Real DB & External Services]
    A --> D[API / End-to-End Tests: HTTP Contracts]
    A --> E[Security Tests: Access Control & Exploits]
    A --> F[Regression Tests: Permanent Bug Fix Verification]
```

### Required Test Dimensions:
1. **Unit Tests:** Fast, isolated tests targeting pure domain rules and application use cases.
2. **Integration Tests:** Verify infrastructure adapters against real databases (via Testcontainers or isolated test instances).
3. **API Tests:** Validate HTTP status codes, payload serializations, and middleware pipelines.
4. **Security Tests:** Verify that unauthorized users and privilege escalation attempts are strictly rejected.
5. **Regression Tests:** Every fixed bug must be accompanied by an automated test that reproduces the bug first, then proves it can never return.

---

## 17. Mandatory Test Cases Matrix
For every feature, you must implement tests covering the following test matrix:

| Case Category | Concept & Objective | Concrete Example |
| :--- | :--- | :--- |
| **Happy Path** | Optimal workflow with valid data | Successfully placing an order with existing inventory |
| **Negative Cases** | Malformed, invalid, or illegal inputs | Submitting negative prices or missing mandatory fields |
| **Boundary Cases** | Min/max values and exact limit thresholds | String with exactly 255 chars; quantity = 0 or `int.MaxValue` |
| **Empty / Missing** | Omitted payloads, empty arrays, null values | Submitting empty payload or omitting required customer ID |
| **Authorization** | Authenticated user lacks specific permission | Standard user attempting to delete another tenant's invoice |
| **Concurrency** | Simultaneous overlapping requests | Two clients buying the last remaining hotel room in the same millisecond |
| **Failure Scenarios** | Network drops, timeouts, database errors | Payment gateway returns a 504 Gateway Timeout during checkout |

---

## 18. Disciplined Code Review (Self & Peer Review)
Merging code is a significant responsibility requiring rigorous peer discipline:

### Step 1: Mandatory Self-Review
Before creating a Pull Request, review every single diff line yourself as if you were an adversarial external reviewer.

### Step 2: Peer Review
Reviewers must inspect far beyond formatting and syntax:
* **Architecture:** Are layer boundaries respected?
* **Business Logic:** Does it accurately fulfill the core requirement without untested assumptions?
* **Security:** Are there IDOR vulnerabilities or missing permission checks?
* **Performance:** Are queries optimized? Is memory usage bounded?
* **Error Handling:** Are exceptions handled predictably with structured telemetry?
* **Test Coverage:** Are edge cases and failure scenarios genuinely tested?

> **Strictly Prohibited:**  
> *"Looks good to me, approved!"* without examining the code. The reviewer shares equal accountability for any defect that reaches production.

---

## 19. Git Hygiene & Pull Request Standards
Commit history must communicate a clear, readable narrative of system evolution.

### Forbidden Commit Messages:
```text
fix
test
update
changes
aaa
final
final2
final-final
```

### Standardized Commit Format (Conventional Commits):
- `feat(orders): add idempotent order creation endpoint`
- `fix(auth): prevent timing attack during password hash comparison`
- `refactor(billing): extract invoice calculation into pure domain service`

### Mandatory Pull Request Template:
Every PR description must answer:
1. **What changed?** Concise summary of changes.
2. **Why?** Business justification or technical problem solved.
3. **How?** Architectural approach taken.
4. **Risks?** Potential failure points or trade-offs.
5. **Testing done?** Summary of automated and manual tests executed.
6. **Database changes?** Migrations included or schema adjustments.
7. **Security considerations?** Access controls and mitigations implemented.
8. **Deployment considerations?** Configuration keys, environment variables, or rollback plan.

---

## 20. Architectural & Engineering Documentation
Documentation ensures knowledge remains an enduring team asset, rather than tribal memory in one person's head.

> **The Goal:** Prevent the scenario where, 6 months later, the team asks: *"Why was this built this way?"* and nobody knows.

### Must Always Be Documented:
* **Architecture Decision Records (ADRs):** Rationale behind architectural choices and discarded alternatives.
* **Complex Business Rules:** Calculations, accounting workflows, and state transitions.
* **API Contracts:** Accurate, updated OpenAPI/Swagger definitions.
* **Database Decisions:** Index rationale, partitioning choices, and table structures.
* **External Integrations:** Webhook behavior, authentication secrets, and retry contracts.
* **Known Limitations:** Technical debt knowingly accepted and scheduled for future iterations.

---

## 21. Strict Definition of Done (DoD)
A feature is **NEVER** done simply because code has been written.  
**A feature is Done ONLY when all the following criteria are met:**

```markdown
- [ ] Requirements and acceptance criteria fully satisfied (Requirements Cleared)
- [ ] Clean Architecture boundaries strictly preserved (Architecture Reviewed)
- [ ] Security analysis complete and threat vectors mitigated (Security Reviewed)
- [ ] Code is simple, readable, and free of unnecessary abstractions (Clean Code)
- [ ] Exhaustive input and business validation in place (Validation Implemented)
- [ ] Automated tests written and passing at 100% (Tests Written & Passing)
- [ ] Edge cases, boundary values, and failure paths covered (Edge Cases Covered)
- [ ] Centralized, secure error handling verified (Error Handling Implemented)
- [ ] Structured logging and distributed tracing instrumentation active (Logging Reviewed)
- [ ] Technical documentation, ADRs, and OpenAPI specs updated (Documentation Updated)
- [ ] Self-review and peer code review approved (Code Reviewed)
- [ ] CI/CD pipeline builds, tests, and lints successfully (CI Passed)
- [ ] Database migrations reviewed for performance and rollback (DB Changes Reviewed)
- [ ] End-to-end functionality verified on Staging (Staging Verified)
- [ ] Production impact, rollback strategy, and capacity analyzed (Production Impact Considered)
```

---

## 22. AI Usage Philosophy: Architect, Not Autopilot
Leveraging AI tools is strongly encouraged—provided it is governed by this principle:

> **Crucial Warning:**  
> **Never use AI merely as an automatic "Code Generator".**  
> Treat AI as if you have a **Senior Software Architect + Application Security Engineer + QA Lead** sitting beside you.

- AI does not know your full business context and cannot assume engineering accountability.
- **You alone are the engineer accountable** for every character merged into master.

---

## 23. AI Prompting for System Analysis & Design
### ❌ Naive, Prohibited Prompting:
```text
Build me a login API in .NET.
```

### ✅ Professional Engineering Prompt:
```text
Act as a Senior .NET Backend Engineer and Security Reviewer.

Do not write code yet.

Analyze this requirement.

Identify:
- ambiguities
- missing requirements
- business rules
- edge cases
- failure scenarios
- security threats
- authorization requirements
- database considerations
- performance risks
- observability requirements
- required tests

Then propose an implementation approach.

Do not implement anything until the requirements and risks are clearly identified.
```

**Disciplined Progression with AI:**
1. Analysis & Risk Discovery
2. Architectural Design & Abstractions
3. Step-by-Step Implementation
4. Comprehensive Automated Test Suites
5. Threat Modeling & Security Audit
6. Code & Performance Review

---

## 24. AI Prompting for Unbiased Code Review
After implementing your feature, subject your code to this rigorous audit prompt:

```text
Act as a Senior .NET Code Reviewer.

Review the following code.

Do NOT rewrite everything immediately.

Find:
1. Bugs
2. Security vulnerabilities
3. Authorization issues
4. Race conditions
5. Async issues
6. Performance problems
7. Database problems
8. SOLID violations
9. Clean Code issues
10. Error handling issues
11. Missing tests
12. Edge cases
13. Observability problems
14. Maintainability problems

For every issue:
- Explain why it is a problem.
- Explain the impact.
- Give the recommended fix.
- Assign severity: Critical / High / Medium / Low.

Do not assume behavior that is not present in the code.
```

---

## 25. AI Prompting for Threat Modeling & Security Audits
Before releasing any endpoint handling authenticated or sensitive operations:

```text
Act as an Application Security Engineer.

Threat-model this API.

Assume the attacker controls all client input.

Look for:
- Broken Access Control
- IDOR/BOLA
- Injection
- Authentication weaknesses
- Authorization bypass
- Rate-limit issues
- Sensitive data exposure
- Mass assignment
- SSRF
- File upload vulnerabilities
- Business logic abuse
- Race conditions
- Replay attacks
- Information disclosure

For each finding:
- Attack scenario
- Impact
- Affected component
- Recommended mitigation
- Security test that should be added
```

---

## 26. Never Copy/Paste AI-Generated Code Blindly
If an AI generates 500 lines of code, you must never blindly copy/paste it into the codebase.  
**You must be able to justify and defend:**
* Why was this specific pattern chosen?
* What are the trade-offs of this approach?
* What are the potential failure risks under scale?
* How will we test and verify this logic?
* What exact input could break this code?
* What architectural alternatives were considered and rejected?

> **The Litmus Test:**  
> **If you cannot explain every line of code with 100% confidence, it is NOT ready for Merge.**

---

## 27. The 9 Golden Pre-Merge Questions
Before requesting a PR review or executing a merge, answer these questions honestly:

* **Business:** Did I implement the actual requirement with fidelity?
* **Architecture:** Did I place every file and responsibility in the correct architectural layer?
* **Code:** Is this code simple, clean, and easily maintainable?
* **Security:** Is there any possible vector for unauthorized access, data leakage, or exploit?
* **Data:** Will the database schema, indexes, and queries scale under load?
* **Performance:** How will this endpoint behave under 10x or 100x data volume?
* **Testing:** What happens if an external dependency fails, and is there an automated test proving graceful handling?
* **Operations:** Can an on-call engineer diagnose production issues using the logs and metrics provided?
* **Documentation:** Can a newly hired engineer understand this change without asking me?

---

## 28. Team Standard: Software Engineer vs. Code Writer
We do not accept the phrase:
> *"It works on my local machine!"*

We expect an engineer who presents their work by saying:
> *"Here are the business requirements, the chosen architectural design, the identified failure risks, the defensive security controls, the automated test suite covering edge cases, the code review findings, and the deployment plan."*

**This is the fundamental difference between an ad-hoc Code Writer and a true Software Engineer.**

---

## 29. The Ultimate Engineering Objective
Our success as an engineering team is not measured by the sheer volume of code lines written. Our mission is:
* 📉 **Fewer Bugs** in production
* 🛡️ **Fewer Security Vulnerabilities**
* 🧹 **Reduced Technical Debt**
* 🏛️ **Resilient, Clean Architecture**
* 🧪 **Comprehensive, Trustworthy Automated Tests**
* 📚 **Crystal-Clear Engineering Documentation**
* 🔧 **Superior Long-Term Maintainability**
* 🚀 **Rock-Solid Production Reliability**

> **Every new feature we deliver must make our system better, stronger, and more resilient—not merely larger and more fragile.**

---

## 30. The Golden Rule: Radical Transparency & Zero Concealment
If any team member encounters or discovers an issue:  
**It is strictly forbidden to hide, dismiss, or ignore it.**

If you discover a:
- Bug
- Security vulnerability
- Architectural flaw
- Substandard design
- Missing requirement
- Production risk

**Raise it immediately with the team.**  
Catching a problem early in the development cycle is an engineering triumph. Hiding a problem until it blows up in production is the only true failure.

---

### Team Commitment
From this day forward, every member of our team approaches Backend development as a true Software Engineer—owning the lifecycle from initial requirements through production operations and beyond. We harness AI as our premier engineering accelerator, but **we retain absolute ownership, authority, and accountability for our Architecture, Code, Security, and Tests**.
