# Multi A Group - Enterprise Business Operating System (BOS)
## Senior .NET Backend Engineer - Technical Architecture & Implementation Specification
**Document Version:** 2.1.0-PROD  
**Target Platform:** .NET 8 / .NET 9 LTS (C# 12 / 13) & PostgreSQL 16+  
**Target Audience:** Senior .NET Backend Engineer / Lead Software Architect  
**Governance Standard:** Strictly compliant with `Backend_Engineering_Standards_EN.md`

---

## 1. Executive Summary & System Scope

### 1.1 Business Overview
Multi A Group is an integrated contracting, licensing, and trade conglomerate operating across strategic regional hubs (Saudi Arabia: Riyadh, Jeddah, Eastern Province; UAE: Dubai; Egypt: Cairo, Alexandria, Giza, Red Sea). 

The **Multi A Group Business Operating System (BOS)** is a unified enterprise platform designed to serve two vital business functions:
1. **Public Corporate Showcase & Client Acquisition Portal**: High-end corporate digital presence showcasing flagship civil engineering projects, regulatory licensing capabilities, and materials supply chains, designed to convert enterprise clients and government partners.
2. **Executive Business Operating System (BOS) ERP**: Complete internal operational, logistical, and financial management system powering project lifecycles, cost accounting, fleet tracking, inventory control, and an immutable **50/50 partner equity engine**.

### 1.2 Engineering Charter & Architecture Mandate
This specification is designed for a **Senior .NET Backend Engineer**. The solution must strictly adhere to the company's **`Backend_Engineering_Standards_EN.md`**:
- **Strict Clean Architecture**: Domain, Application, Infrastructure, WebApi.
- **Domain Independence**: Zero external NuGet dependencies in `Domain`.
- **Zero-Trust Validation**: Pipeline validation with FluentValidation before reaching domain handlers.
- **EF Core Performance**: Strict `.AsNoTracking()` on queries, projection via `.Select()`, indexed foreign keys, eager loading discipline (zero N+1 queries).
- **Modern Concurrency & Async Hygiene**: No `async void`, pass `CancellationToken` across all asynchronous calls, absolute ban on `.Result` and `.GetAwaiter().GetResult()`.
- **Security & RBAC**: JWT Bearer token authentication, policy-based authorization for 5 distinct roles (`OWNER`, `ADMIN`, `ACCOUNTANT`, `PROJECT_MGR`, `READ_ONLY`), IDOR prevention, and explicit CORS.
- **Enterprise Observability**: Serilog structured logging in JSON format, correlation ID propagation (`X-Correlation-Id`), and RFC 7807 Problem Details error responses.

---

## 2. Web Application Architecture, Visual Design System & Feature Breakdown

Multi A Group BOS is engineered as a seamless single-page dual-portal application (`frontend/index.html` with `layout.css`, `components.css`, `app.js`). Understanding the user experience and UI purpose is essential for designing backend APIs and database models that support fast, responsive user workflows.

```text
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          MULTI A GROUP PLATFORM ARCHITECTURE                     │
├───────────────────────────────────────┬─────────────────────────────────────────┤
│    1. PUBLIC SHOWCASE PORTAL          │    2. EXECUTIVE ADMIN BOS PORTAL        │
│    (Brand, Portfolio, Lead Gen)       │    (Secured ERP, Operations & Finance)  │
├───────────────────────────────────────┼─────────────────────────────────────────┤
│  • Sticky Glassmorphic Navbar         │  • Role-Based JWT Secure Authentication │
│  • Cinematic Hero ("Engineering...")  │  • Collapsible Executive Sidebar        │
│  • Filterable Projects Portfolio      │  • 13 Operational & Financial Modules   │
│  • 4 Core Business Sector Cards       │  • Real-Time P&L & 50/50 Partner Equity │
│  • About Us & Leadership Stats        │  • Interactive Data Tables & Modal CRUD │
│  • Project Inquiry & Quote Form       │  • Instant Excel Data Migration         │
│  • Bilingual AR/EN Switcher           │  • Automated Security Audit Trail       │
└───────────────────────────────────────┴─────────────────────────────────────────┘
```

### 2.1 Visual Identity & Luxury UX Design System
The visual style embodies the power, solidity, and prestige of enterprise construction:
- **Color Palette**:
  - `Obsidian Abyss` (`#070B14`) & `Deep Space Navy` (`#0D1424`): Dominant backgrounds creating high visual contrast and an immersive dark-mode experience.
  - `Royal Amber Gold` (`#E5B869` to `#C8973E`): Primary accent color symbolizing premium engineering quality, used for active buttons, borders, badges, and key metrics.
  - `Emerald Status Green` (`#10B981`): Success indicators, on-budget flags, completed stages, and positive cash flow.
  - `Crimson Warning Red` (`#EF4444`): Budget overrun alerts, delayed milestones, unpaid overdue receivables, and critical system notifications.
- **Typography Hierarchy**:
  - Headings: `Cinzel` & `Playfair Display` for high-end luxury elegance.
  - Body & UI: `Outfit`, `Inter`, and `Cairo` (Arabic) for crisp legibility across all screen sizes.
  - Monospace Data: `JetBrains Mono` for currency values, SKU codes, and invoice numbers.
- **Glassmorphism & Micro-Interactions**: Translucent containers with `backdrop-filter: blur(16px)`, 1px subtle gold borders, and smooth 0.3s cubic-bezier hover elevations.

---

### 2.2 Public Corporate Showcase Portal (`#public-site`)

The public site serves prospective clients, real estate developers, and government authorities:

#### 1. Sticky Navigation Bar (`.public-navbar`)
- **Visuals**: Translucent obsidian bar fixed to top with glowing brand text `MULTI A GROUP`.
- **Functionality**: Smooth anchor scrolling to page sections (`#hero`, `#portfolio`, `#sectors`, `#about`, `#contact`), dynamic language switcher (`🌐 English / العربية`), and a prominent secure lock button (`🔒 بوابة الإدارة (BOS)`), which triggers the executive login modal.

#### 2. Hero Section (`#hero`)
- **Visuals**: Fullscreen cinematic background overlay with gold divider lines and geometric diamond icon.
- **Key Message**: *"Engineering What Lasts."* — Communicates longevity, precision, and structural integrity.
- **Actions**: Direct CTA buttons to *Explore Our Projects* and *About Multi A Group*, complete with an animated mouse-scroll indicator.

#### 3. Portfolio & Projects Showcase (`#portfolio`)
- **Visuals**: Interactive category filter pill bar (`All`, `Infrastructure`, `Commercial Buildings`, `Industrial Projects`, `Roads & Transportation`, `Engineering & Construction`, `Permits & Development`).
- **Functionality**: Clicking any pill filters the grid dynamically without page reload. Each project card displays a high-resolution render, project title, client name, business sector badge, completion year, and branch location.

#### 4. Core Business Sectors (`#sectors`)
- **Visuals**: 4 responsive glassmorphic cards with glowing amber icons and deep gradient cards:
  1. *General Contracting & Civil Engineering*: Heavy foundations, steel framing, gas stations, and high-rises.
  2. *Commercial Licensing & Regulatory Approvals*: Turnkey municipal, environmental, and Civil Defense permits.
  3. *Commercial Trading & Materials Supply*: Quality-certified rebar, cement, aggregates, and electromechanical supplies.
  4. *Project Development & Real Estate Advisory*: Feasibility studies, site acquisitions, and cost-engineering advisory.

#### 5. Leadership & Corporate Trust (`#about`)
- **Visuals**: Two-column layout highlighting founding partners **Eng. Adham Samir** and **Eng. Ahmed Nour** with their 50/50 partnership governance.
- **Key Statistics Cards**:
  - `50+` Major Projects Delivered
  - `4` Strategic Regional Hubs (Cairo, Alexandria, Giza, Red Sea)
  - `100%` Safety & Quality Regulatory Compliance
  - `24/7` On-Site Project Oversight & Execution

#### 6. Interactive Consultation & Inquiry Form (`#contact`)
- **Visuals**: Dark navy card with dual-language form fields (Full Name, Phone, Email, Sector Dropdown, Scope & Location textarea).
- **Functionality**: Client submits consultation request; frontend validates fields and logs inquiry for business development follow-up.

---

### 2.3 Executive Business Operating System (BOS) ERP (`#bos-app`)

Accessed via secure login modal (`#login-modal`) supporting quick executive profile selection or credentials input. The dashboard features a persistent executive sidebar with **13 core business modules**:

#### Module 1: Executive Dashboard (`dashboard`)
- **Business Purpose**: High-altitude financial radar and executive command center.
- **Key Metrics Displayed**:
  - *Total Contract Value*: Sum of all contracted commercial commitments.
  - *Invoiced Revenue vs. Collected Revenue*: Cash realization vs. accrued billings.
  - *Outstanding Receivables*: Uncollected receivables with aging indicators.
  - *Direct vs. Overhead Company Expenses*: Cost segregation for accurate margin analysis.
  - *Operating & Net Profit*: Real-time calculation after overhead deduction.
  - *50/50 Partner Live Balances*: Side-by-side net current equity for Owner A and Owner B.
- **Visual Charts**: Monthly Revenue vs. Expense trends, Branch performance breakdown, and Project status distribution.

#### Module 2: Projects & Contracts Management (`projects`)
- **Business Purpose**: End-to-end lifecycle governance for all civil contracting and licensing endeavors.
- **Features & UI**:
  - Project Data Grid: Search, filter by branch, status (`PLANNING`, `IN_PROGRESS`, `ON_TRACK`, `DELAYED`, `AT_RISK`, `COMPLETED`), and sector.
  - Create / Edit Project Modal: Contract value, revised contract value (for change orders), estimated budget, target timeline.
  - Drilldown Project View:
    - *Work Breakdown Structure (WBS)*: Sequenced project stages (Assessment, Design, Licensing, Procurement, Civil Construction, Finishing, Handover) with weight %, progress %, and dates.
    - *Budget Lines*: Category allocations (Labor, Materials, Equipment, Subcontractors, Overheads).
    - *Project Financial Health Card*: Dynamic budget variance calculation (`WITHIN_BUDGET`, `NEAR_LIMIT`, `OVER_BUDGET`).

#### Module 3: Single-Entry Expenses & Cost Accounting (`expenses`)
- **Business Purpose**: Frictionless expense logging ensuring zero cost leakages and strict tax attribution.
- **Features & UI**:
  - Unified Expense Ledger: Categorization as either **Direct Project Expense** (tied to a specific project ID) or **Company Overhead** (general administrative cost).
  - Out-of-Pocket Owner Reimbursement Tracking: When an owner pays from personal funds (`paid_by_owner_id`), the system logs the expense and simultaneously credits the partner's equity balance as a reimbursement owed.
  - Payment Method & Account: Tracks Cash, Bank Transfer, Cheque, Petty Cash, or Owner Personal Funds.

#### Module 4: Invoices & Receivables Management (`invoices`)
- **Business Purpose**: Revenue realization, client progress billing, and cash flow acceleration.
- **Features & UI**:
  - Invoice Generator: Milestone billing tied to project progress, automatic subtotal and tax calculation.
  - Status Lifecycle: Automatically transitions from `UNPAID` $\to$ `PARTIALLY_PAID` $\to$ `PAID` based on linked payment vouchers.
  - Payment Voucher Modal: Record client remittances against open invoices with bank account references.

#### Module 5: 50/50 Owner Accounts & Capital Engine (`owners`)
- **Business Purpose**: Complete transparency and automated reconciliation of partner equity, eliminating partner disputes.
- **Features & UI**:
  - Partner Statement of Equity: Initial Capital + Capital Contributions + 50% Share of Distributable Net Profit + Reimbursable Personal Expenses + Equipment Dividends - Withdrawals = **Net Current Balance**.
  - Capital Injection / Withdrawal Modal: Transaction code, date, payment voucher reference, and audit reason.

#### Module 6: Heavy Equipment Fleet & Internal Costing (`equipment`)
- **Business Purpose**: Fleet utilization optimization and equipment dividend accounting.
- **Features & UI**:
  - Fleet Master Registry: Excavators, mobile cranes, concrete mixers, generators, and trucks.
  - Ownership Classification: `COMPANY_OWNED`, `OWNER_A_OWNED`, `OWNER_B_OWNED`, or `THIRD_PARTY_RENTAL`.
  - Project Allocation Engine: Assigns equipment to project sites with daily internal rental rates, automatically charging the project budget while crediting the equipment owner.
  - Service & Maintenance Log: Routine servicing, overhaul costs, and vendor logs.

#### Module 7: Inventory & Materials Trading (`inventory`)
- **Business Purpose**: Multi-branch warehouse management for construction materials and commercial trading goods.
- **Features & UI**:
  - Item Master Catalog: SKU, product description, category, unit of measure (Tons, Bags, Meters, Pcs), purchase cost, and selling price.
  - Multi-Branch Stock Matrix: Real-time stock levels across Cairo, Alexandria, Giza, and Red Sea hubs.
  - Stock Movement Engine: Atomic transactions for `STOCK_IN` (Supplier purchase), `STOCK_OUT` (Project consumption or sale), `TRANSFER` (Branch-to-branch), and `ADJUSTMENT`.
  - Reorder Thresholds: Highlights items falling below minimum safety stock.

#### Module 8: Regulatory Licensing & Permits (`licensing`)
- **Business Purpose**: Tracking governmental approvals, municipal permits, and environmental licenses.
- **Features & UI**:
  - Permitting Pipeline: Tracks stages from application submission to Civil Defense inspection and final approval.
  - Financial Fee Accounting: Segregates official government fees from company service charges.
  - Expiration Date Sentinel: Flags licenses requiring renewal within 30 days.

#### Module 9: Multi-Branch P&L & Regional Governance (`branches`)
- **Business Purpose**: Decentralized performance tracking across geographical operational hubs.
- **Features & UI**:
  - Hub comparison table: Revenue, direct costs, branch overhead, and net margin per branch.
  - Regional project distribution and active headcount tracking.

#### Module 10: Financial Statements & Executive Reports (`reports`)
- **Business Purpose**: Exportable, audit-grade accounting reports.
- **Features & UI**:
  - *Income Statement (P&L)*: Gross contracting margin, administrative overhead, and net earnings.
  - *Cash Flow Statement*: Operating cash inflows (client collections) vs. cash outflows (expenses, payroll, supplier settlements).
  - *Consolidated Owner Equity Statement*: Capital balances and undistributed earnings.
  - Print & Export: Formatted for corporate board presentations and tax audit submissions.

#### Module 11: Excel Data Migration (`migration`)
- **Business Purpose**: Rapid onboarding of legacy accounting sheets without manual re-keying.
- **Features & UI**:
  - Download template schemas for Projects, Expenses, and Invoices.
  - Drag-and-drop Excel (`.xlsx`) parser with pre-commit validation and error highlighting.
  - Safe import rollback on validation failure.

#### Module 12: Enterprise Audit Trail & Forensics (`audit`)
- **Business Purpose**: Complete forensic governance, regulatory compliance, and tamper detection.
- **Features & UI**:
  - Comprehensive event log: User ID, timestamp, entity name, record ID, and action type (`INSERT`, `UPDATE`, `DELETE`, `LOGIN`, `RESET`).
  - JSON Change Snapshots: Side-by-side comparison of `old_values` vs. `new_values`.
  - IP Address and user agent logging.

#### Module 13: Automated Intelligence & Alert Generation (`alerts`)
- **Business Purpose**: Proactive risk mitigation preventing cost overruns and legal penalties.
- **Heuristics & Trigger Criteria**:
  1. *Project Over Budget* (`CRITICAL`): Actual direct project cost exceeds estimated budget.
  2. *Milestone Delayed* (`WARNING`): Project past expected end date with incomplete progress.
  3. *Overdue Receivables* (`WARNING`): Unpaid client invoice past due date.
  4. *Expiring License* (`CRITICAL`): Commercial or Civil Defense permit expiring in $\le 30$ days.
  5. *Low Stock Alert* (`WARNING`): Warehouse inventory balance $\le$ minimum safety threshold.

---

## 3. Clean Architecture Solution Blueprint

The .NET solution must be structured under `src/` following the Clean Architecture pattern:

```text
MultiAGroup.BOS/
├── src/
│   ├── MultiAGroup.Domain/                 # Pure domain: Entities, Enums, Value Objects, Domain Events
│   │   ├── Common/                         # BaseEntity, IAuditableEntity, AggregateRoot
│   │   ├── Entities/                       # 25 Core Domain Entities
│   │   ├── Enums/                          # Strong enums (UserRole, ProjectStatus, etc.)
│   │   └── Exceptions/                     # DomainValidationException, NotFoundException
│   │
│   ├── MultiAGroup.Application/            # Application logic: CQRS (Commands/Queries), DTOs, Interfaces
│   │   ├── Behaviors/                      # MediatR Behaviors (Validation, Logging, Performance)
│   │   ├── Common/                         # PagedList, Result<T>, Interfaces (ICurrentUser, IDateTime)
│   │   ├── Contracts/                      # Repository and Service Interfaces
│   │   │   ├── IApplicationDbContext.cs
│   │   │   └── IFinancialCalculationEngine.cs
│   │   ├── Features/                       # Vertical Slices per Domain Module
│   │   │   ├── Projects/                   # Commands, Queries, Handlers, Validators, DTOs
│   │   │   ├── Expenses/
│   │   │   ├── Invoices/
│   │   │   ├── FinancialEngine/
│   │   │   ├── Owners/
│   │   │   ├── Equipment/
│   │   │   ├── Inventory/
│   │   │   ├── Licensing/
│   │   │   └── Reports/
│   │   └── Mappings/                       # AutoMapper / Mapster configuration profiles
│   │
│   ├── MultiAGroup.Infrastructure/         # External integrations & I/O
│   │   ├── Identity/                       # Password hashing (Argon2id/PBKDF2), TokenService (JWT)
│   │   ├── Persistence/                    # EF Core DbContext, Configurations (Fluent API), Migrations
│   │   │   ├── Configurations/             # IEntityTypeConfiguration<T> per entity
│   │   │   ├── ApplicationDbContext.cs
│   │   │   └── Seed/                       # Initial data seeder (Branches, Admin, Owners)
│   │   ├── Services/                       # AuditLogWriter, FileStorageService, DateTimeService
│   │   └── BackgroundJobs/                 # Background alert scanner (Quarterly/Daily checks)
│   │
│   └── MultiAGroup.WebApi/                 # ASP.NET Core Web API presentation layer
│       ├── Controllers/                    # 15 Thin API Controllers inheriting ApiControllerBase
│       ├── Middleware/                     # ExceptionHandlingMiddleware (RFC 7807), CorrelationIdMiddleware
│       ├── Filters/                        # Swagger operation filters, Transaction filters
│       ├── Program.cs                      # Composition Root, DI registration, Pipeline setup
│       └── appsettings.json                # Structured configs, Serilog, DB ConnectionStrings
│
└── tests/
    ├── MultiAGroup.Domain.UnitTests/       # Domain business logic tests (Financial equations)
    ├── MultiAGroup.Application.UnitTests/  # Command/Query handler tests with Moq
    └── MultiAGroup.IntegrationTests/       # WebApplicationFactory + Testcontainers (PostgreSQL)
```

---

## 4. Comprehensive Entity Relationship Diagram (ERD)

The system encompasses **25 database entities** structured across 7 functional clusters.

```mermaid
erDiagram
    USERS ||--o| OWNERS : "has profile"
    USERS ||--o{ AUDIT_LOGS : "performs"
    USERS ||--o{ EXPENSES : "creates"
    
    OWNERS ||--o{ OWNER_TRANSACTIONS : "participates in"
    OWNERS ||--o{ EQUIPMENT : "owns (partner-owned)"
    OWNERS ||--o{ EXPENSES : "pays personally (reimbursable)"

    BRANCHES ||--o{ PROJECTS : "executes"
    BRANCHES ||--o{ EXPENSES : "incurs"
    BRANCHES ||--o{ INVOICES : "issues"
    BRANCHES ||--o{ BRANCH_INVENTORY_BALANCES : "stores"
    BRANCHES ||--o{ PURCHASE_ORDERS : "receives"

    CLIENTS ||--o{ PROJECTS : "commissions"
    CLIENTS ||--o{ INVOICES : "billed to"
    CLIENTS ||--o{ LICENSES : "belongs to"

    SUPPLIERS ||--o{ EXPENSES : "paid to"
    SUPPLIERS ||--o{ PURCHASE_ORDERS : "supplies"

    PROJECTS ||--o{ PROJECT_STAGES : "contains WBS"
    PROJECTS ||--o{ BUDGET_LINES : "allocates"
    PROJECTS ||--o{ EXPENSES : "direct cost"
    PROJECTS ||--o{ INVOICES : "revenue source"
    PROJECTS ||--o{ EQUIPMENT_ALLOCATIONS : "deploys"
    PROJECTS ||--o{ PURCHASE_ORDERS : "procures for"
    PROJECTS ||--o{ LICENSES : "requires"
    PROJECTS ||--o{ OWNER_TRANSACTIONS : "tagged to"

    EXPENSE_CATEGORIES ||--o{ EXPENSES : "categorizes"

    INVOICES ||--o{ PAYMENTS : "collected via"

    EQUIPMENT ||--o{ EQUIPMENT_ALLOCATIONS : "rented to project"
    EQUIPMENT ||--o{ EQUIPMENT_MAINTENANCE : "service logs"

    INVENTORY_ITEMS ||--o{ BRANCH_INVENTORY_BALANCES : "stock per branch"
    INVENTORY_ITEMS ||--o{ INVENTORY_TRANSACTIONS : "stock movements"

    USERS {
        uuid id PK
        string email UK
        string password_hash
        string full_name
        string role
        boolean is_active
        timestamp created_at
    }
    OWNERS {
        uuid id PK
        uuid user_id FK,UK
        string owner_code UK
        string display_name
        decimal equity_percentage
        decimal initial_capital_balance
    }
    OWNER_TRANSACTIONS {
        uuid id PK
        string transaction_code UK
        uuid owner_id FK
        string transaction_type
        decimal amount
        date transaction_date
        uuid related_project_id FK
        string payment_method
    }
    PROJECTS {
        uuid id PK
        string project_code UK
        string project_name
        string business_area
        string project_type
        uuid branch_id FK
        uuid client_id FK
        decimal contract_value
        decimal revised_contract_value
        decimal estimated_budget
        string status
        decimal overall_progress_pct
    }
    EXPENSES {
        uuid id PK
        string expense_code UK
        uuid project_id FK "nullable (Overhead)"
        uuid branch_id FK
        uuid category_id FK
        uuid supplier_id FK
        uuid paid_by_owner_id FK
        decimal amount
        string payment_method
        string payment_status
    }
    INVOICES {
        uuid id PK
        string invoice_number UK
        uuid project_id FK
        uuid branch_id FK
        uuid client_id FK
        decimal subtotal
        decimal tax_amount
        decimal total_amount
        string status
    }
    PAYMENTS {
        uuid id PK
        string payment_code UK
        uuid invoice_id FK
        decimal amount_paid
        date payment_date
        string financial_account
    }
    EQUIPMENT {
        uuid id PK
        string equipment_code UK
        string name
        string ownership_type
        uuid owner_id FK
        decimal rental_daily_rate
        string current_status
    }
    LICENSES {
        uuid id PK
        string license_number UK
        uuid project_id FK
        uuid client_id FK
        string license_type
        decimal government_fees
        decimal service_charge
        string status
        date expiration_date
    }
    AUDIT_LOGS {
        uuid id PK
        uuid user_id FK
        string action
        string table_name
        string record_id
        jsonb old_values
        jsonb new_values
        string client_ip
        timestamp created_at
    }
    ALERTS {
        uuid id PK
        string severity
        string category
        string title
        text message
        boolean is_resolved
        timestamp created_at
    }
```

---

## 5. Database Schema & EF Core Fluent API Specification

All monetary values must be mapped to `numeric(18,2)` / `decimal(18,2)` to prevent floating-point discrepancies. All timestamps must be stored in UTC (`timestamp with time zone`).

### 5.1 Master Table Index & Types

| Table Name | Primary Key | Key Foreign Keys | Key Constraints & Indexes |
| :--- | :--- | :--- | :--- |
| `users` | `uuid id` | None | `email` UNIQUE, `role` NOT NULL |
| `owners` | `uuid id` | `user_id` -> `users(id)` | `owner_code` UNIQUE ('OWNER_A', 'OWNER_B') |
| `owner_transactions` | `uuid id` | `owner_id`, `related_project_id` | `transaction_code` UNIQUE, Index on `(owner_id, transaction_date)` |
| `branches` | `uuid id` | None | `branch_code` UNIQUE ('RIYADH', 'JEDDAH', 'EASTERN', 'DUBAI', 'CAIRO') |
| `business_categories`| `uuid id` | None | `(business_area, category_name)` UNIQUE |
| `clients` | `uuid id` | None | `client_code` UNIQUE, Index on `name` |
| `suppliers` | `uuid id` | None | `supplier_code` UNIQUE, Index on `category` |
| `projects` | `uuid id` | `branch_id`, `client_id` | `project_code` UNIQUE, Composite Index on `(branch_id, status)` |
| `project_stages` | `uuid id` | `project_id` | Index on `(project_id, sequence_order)` |
| `budget_lines` | `uuid id` | `project_id` | Index on `(project_id, category_name)` |
| `expense_categories` | `uuid id` | None | `category_name` UNIQUE, `is_direct_cost` (True=Project, False=Overhead) |
| `expenses` | `uuid id` | `project_id` (null), `branch_id`, `category_id`, `supplier_id`, `paid_by_owner_id` | `expense_code` UNIQUE, Index on `(branch_id, expense_date)`, Index on `project_id` |
| `invoices` | `uuid id` | `project_id`, `branch_id`, `client_id` | `invoice_number` UNIQUE, Index on `(project_id, status)` |
| `payments` | `uuid id` | `invoice_id` | `payment_code` UNIQUE, Index on `(invoice_id, payment_date)` |
| `equipment` | `uuid id` | `owner_id` (null), `current_project_id` | `equipment_code` UNIQUE, Index on `current_status` |
| `equipment_allocations` | `uuid id` | `equipment_id`, `project_id` | Index on `(equipment_id, start_date)` |
| `equipment_maintenance` | `uuid id` | `equipment_id` | Index on `(equipment_id, maintenance_date)` |
| `purchase_orders` | `uuid id` | `supplier_id`, `project_id`, `branch_id`| `purchase_code` UNIQUE |
| `inventory_items` | `uuid id` | None | `sku` UNIQUE, Index on `category` |
| `branch_inventory_balances` | `uuid id` | `branch_id`, `inventory_item_id` | Composite UNIQUE `(branch_id, inventory_item_id)` |
| `inventory_transactions` | `uuid id` | `inventory_item_id`, `branch_id`, `destination_branch_id` | `transaction_code` UNIQUE |
| `licenses` | `uuid id` | `project_id` (null), `client_id` | `license_number` UNIQUE, Index on `expiration_date` |
| `documents` | `uuid id` | None (Polymorphic FK) | Index on `(entity_type, entity_id)` |
| `audit_logs` | `uuid id` | `user_id` (null) | Index on `(table_name, record_id)`, Index on `created_at` |
| `alerts` | `uuid id` | None | Index on `(is_resolved, severity, created_at)` |

### 5.2 EF Core Fluent API Mapping Patterns (Example: Project & Financials)

```csharp
public class ProjectConfiguration : IEntityTypeConfiguration<Project>
{
    public void Configure(EntityTypeBuilder<Project> builder)
    {
        builder.ToTable("projects");
        builder.HasKey(p => p.Id);
        builder.Property(p => p.Id).ValueGeneratedNever();

        builder.Property(p => p.ProjectCode)
            .IsRequired()
            .HasMaxLength(50);
        builder.HasIndex(p => p.ProjectCode).IsUnique();

        builder.Property(p => p.ProjectName)
            .IsRequired()
            .HasMaxLength(255);

        builder.Property(p => p.BusinessArea)
            .IsRequired()
            .HasMaxLength(50); // CONSTRUCTION, LICENSING, TRADING

        builder.Property(p => p.ContractValue)
            .HasPrecision(18, 2)
            .HasDefaultValue(0.00m);

        builder.Property(p => p.RevisedContractValue)
            .HasPrecision(18, 2)
            .HasDefaultValue(0.00m);

        builder.Property(p => p.EstimatedBudget)
            .HasPrecision(18, 2)
            .HasDefaultValue(0.00m);

        builder.Property(p => p.OverallProgressPct)
            .HasPrecision(5, 2)
            .HasDefaultValue(0.00m);

        builder.Property(p => p.Status)
            .IsRequired()
            .HasConversion<string>()
            .HasMaxLength(50);

        builder.HasOne(p => p.Branch)
            .WithMany(b => b.Projects)
            .HasForeignKey(p => p.BranchId)
            .OnDelete(DeleteBehavior.Restrict);

        builder.HasOne(p => p.Client)
            .WithMany(c => c.Projects)
            .HasForeignKey(p => p.ClientId)
            .OnDelete(DeleteBehavior.Restrict);

        builder.HasMany(p => p.Stages)
            .WithOne(s => s.Project)
            .HasForeignKey(s => s.ProjectId)
            .OnDelete(DeleteBehavior.Cascade);

        builder.HasMany(p => p.BudgetLines)
            .WithOne(b => b.Project)
            .HasForeignKey(b => b.ProjectId)
            .OnDelete(DeleteBehavior.Cascade);

        builder.HasIndex(p => new { p.BranchId, p.Status });
    }
}
```

---

## 6. Core Business Logic & Financial Engine Specifications

The .NET implementation must faithfully replicate the formulas validated in the production audit. All calculations must use `decimal` and database-level aggregation to prevent in-memory N+1 overhead.

### 6.1 Project-Level Financial Equations
For any given project $P$:

1. **Effective Contract Value**:
   $$\text{EffectiveContract} = \begin{cases} \text{RevisedContractValue}, & \text{if } \text{RevisedContractValue} > 0 \\ \text{ContractValue}, & \text{otherwise} \end{cases}$$

2. **Invoiced Revenue**:
   $$\text{InvoicedAmount} = \sum \text{Invoice.TotalAmount} \quad [\text{Status} \neq \text{'CANCELLED'}]$$

3. **Collected Revenue & Receivables**:
   $$\text{CollectedAmount} = \sum \text{Payment.AmountPaid} \quad [\text{via project invoices}]$$
   $$\text{OutstandingReceivable} = \max(0, \text{InvoicedAmount} - \text{CollectedAmount})$$
   $$\text{UncollectedContract} = \max(0, \text{EffectiveContract} - \text{CollectedAmount})$$

4. **Direct Project Cost**:
   $$\text{DirectExpenses} = \sum \text{Expense.Amount} \quad [P.Id = \text{Expense.ProjectId} \land \text{Status} \neq \text{'VOID'}]$$
   $$\text{EquipmentCost} = \sum \text{EquipmentAllocation.TotalChargedCost}$$
   $$\text{TotalDirectCost} = \text{DirectExpenses} + \text{EquipmentCost}$$

5. **Gross Profit & Margin**:
   $$\text{GrossProfit} = \text{InvoicedAmount} - \text{TotalDirectCost}$$
   $$\text{ProfitMarginPct} = \begin{cases} \left( \frac{\text{GrossProfit}}{\text{InvoicedAmount}} \right) \times 100, & \text{if } \text{InvoicedAmount} > 0 \\ 0.00, & \text{otherwise} \end{cases}$$

6. **Budget Variance & Health Status**:
   $$\text{BudgetVariance} = \text{EstimatedBudget} - \text{TotalDirectCost}$$
   $$\text{BudgetStatus} = \begin{cases} \text{OVER\_BUDGET}, & \text{if } \text{TotalDirectCost} > \text{EstimatedBudget} \\ \text{NEAR\_LIMIT}, & \text{if } \text{TotalDirectCost} \ge 0.85 \times \text{EstimatedBudget} \\ \text{WITHIN\_BUDGET}, & \text{otherwise} \end{cases}$$

---

### 6.2 Company-Wide PnL & Partner 50/50 Equity Split Engine

The partnership agreement between Owner A and Owner B stipulates a strict **50% / 50% legal equity distribution**:

1. **Company Net Profit**:
   $$\text{TotalRevenue} = \sum \text{Invoice.TotalAmount} \quad [\text{Status} \neq \text{'CANCELLED'}]$$
   $$\text{TotalDirectExpenses} = \sum \text{Expense.Amount} \quad [\text{ProjectId IS NOT NULL} \land \text{Status} \neq \text{'VOID'}]$$
   $$\text{TotalOverheadExpenses} = \sum \text{Expense.Amount} \quad [\text{ProjectId IS NULL} \land \text{Status} \neq \text{'VOID'}]$$
   $$\text{TotalCompanyExpenses} = \text{TotalDirectExpenses} + \text{TotalOverheadExpenses}$$
   $$\text{OperatingGrossProfit} = \text{TotalRevenue} - \text{TotalDirectExpenses}$$
   $$\text{NetCompanyProfit} = \text{TotalRevenue} - \text{TotalCompanyExpenses}$$
   $$\text{DistributableProfit} = \max(0, \text{NetCompanyProfit})$$

2. **Partner Equity & Net Current Balance Equation**:
   For each owner $O \in \{\text{Owner A}, \text{Owner B}\}$ with equity share $E_O = 0.50$:
   
   $$\text{ProfitShareEntitlement}_O = \text{DistributableProfit} \times E_O$$
   
   $$\begin{aligned}
   \text{NetCurrentBalance}_O = &\; \text{InitialCapitalBalance}_O \\
   &+ \sum \text{OwnerTransaction.Amount} \quad [\text{CAPITAL\_CONTRIBUTION}] \\
   &+ \text{ProfitShareEntitlement}_O \\
   &+ \sum \text{Expense.Amount} \quad [\text{PaidByOwnerId} = O.Id \land \text{Status} \neq \text{'VOID'}] \quad \text{(Reimbursements Owed)} \\
   &+ \sum \text{OwnerTransaction.Amount} \quad [\text{EXPENSE\_REIMBURSEMENT} \lor \text{EQUIPMENT\_DIVIDEND}] \\
   &- \sum \text{OwnerTransaction.Amount} \quad [\text{PROFIT\_WITHDRAWAL}] \\
   &+ \sum \text{OwnerTransaction.Amount} \quad [\text{ADJUSTMENT}]
   \end{aligned}$$

> [!IMPORTANT]
> **Owner-Paid Expenses**: When an owner pays a project or overhead expense out of their personal bank account (`paid_by_owner_id` is set), this expense is logged as a company expense while simultaneously crediting that owner's personal equity balance as a reimbursement liability until repaid.

---

## 7. Complete REST API Contract Catalog

The Web API consists of **15 Controllers**. All endpoints return standardized responses, enforce authentication via JWT Bearer, and use policy-based authorization.

### 7.1 Authentication & Profile (`/api/auth`)
- `POST /api/auth/login`:
  - **Auth**: AllowAnonymous.
  - **Body**: `{ "email": "admin@multiagroup.com", "password": "SecurePassword123!" }`
  - **Response 200**: `{ "access_token": "jwt...", "token_type": "bearer", "user": { "id": "...", "email": "...", "role": "OWNER", "full_name": "..." } }`
  - **Response 401**: RFC 7807 ProblemDetails (Invalid credentials).
- `GET /api/auth/me`:
  - **Auth**: `[Authorize]` (Uses `ClaimsPrincipal.FindFirst(ClaimTypes.NameIdentifier)` to prevent IDOR).
  - **Response 200**: User profile with linked `Owner` details if role is `OWNER`.

### 7.2 Executive Dashboard (`/api/dashboard`)
- `GET /api/dashboard/stats`:
  - **Auth**: `[Authorize(Roles = "OWNER,ADMIN,ACCOUNTANT,PROJECT_MGR,READ_ONLY")]`
  - **Query Params**: `branch_id` (optional), `business_area` (optional), `start_date`, `end_date`.
  - **Response 200**: High-level KPIs, total revenue, collected revenue, receivables, company expenses, net profit, project counts by status, Owner A & B net current balances.
- `GET /api/dashboard/charts`:
  - **Response 200**: Monthly trends (Revenue vs Expense), Branch comparison array, Project distribution by business area.

### 7.3 Projects & WBS (`/api/projects`)
- `GET /api/projects/`:
  - **Query Params**: `branch_id`, `status`, `business_area`, `search`, `page_number`, `page_size`.
  - **Response 200**: `PagedList<ProjectSummaryDto>`
- `POST /api/projects/`:
  - **Auth**: `[Authorize(Roles = "OWNER,ADMIN,PROJECT_MGR")]`
  - **Body**: `CreateProjectCommand` (`project_code`, `project_name`, `business_area`, `project_type`, `branch_id`, `client_id`, `contract_value`, `estimated_budget`, `start_date`, `expected_end_date`).
- `GET /api/projects/{id}`:
  - **Response 200**: Full project details with client, branch, stages, budget lines.
- `PUT /api/projects/{id}`:
  - **Auth**: `[Authorize(Roles = "OWNER,ADMIN,PROJECT_MGR")]`
  - **Body**: `UpdateProjectCommand` (`project_name`, `revised_contract_value`, `status`, `overall_progress_pct`, `notes`).
- `DELETE /api/projects/{id}`:
  - **Auth**: `[Authorize(Roles = "OWNER,ADMIN")]`
- `GET /api/projects/{id}/financials`:
  - **Response 200**: Real-time project financial sheet.
- `POST /api/projects/{id}/stages`:
  - **Body**: `AddStageCommand` (`stage_name`, `sequence_order`, `weight_pct`, `start_date`, `expected_end_date`).
- `PUT /api/projects/stages/{stage_id}`:
  - **Body**: `UpdateStageProgressCommand` (`progress_pct`, `status`, `actual_end_date`).
- `POST /api/projects/{id}/budget-lines`:
  - **Body**: `AddBudgetLineCommand` (`category_name`, `allocated_amount`, `notes`).

### 7.4 Branches (`/api/branches`)
- `GET /api/branches/`: List all operational branches.
- `POST /api/branches/`: `[Authorize(Roles = "OWNER,ADMIN")]`
- `GET /api/branches/{id}`: Branch metrics, active project count, branch expenditure.
- `PUT /api/branches/{id}`: Update branch details.

### 7.5 Owners & Equity (`/api/owners`)
- `GET /api/owners/`: List Owner A and Owner B profiles with equity %.
- `GET /api/owners/{id}`: Owner details.
- `GET /api/owners/{id}/equity`: Full partner equity statement.
- `GET /api/owners/{id}/transactions`: Historical partner capital movements.
- `POST /api/owners/transactions`:
  - **Auth**: `[Authorize(Roles = "OWNER,ADMIN")]`
  - **Body**: `RecordOwnerTransactionCommand` (`owner_id`, `transaction_type`, `amount`, `transaction_date`, `related_project_id`, `payment_method`, `description`).

### 7.6 Expenses & Cost Accounting (`/api/expenses`)
- `GET /api/expenses/`: Filters: `branch_id`, `project_id`, `category_id`, `payment_status`, `is_direct`, `from_date`, `to_date`.
- `POST /api/expenses/`:
  - **Auth**: `[Authorize(Roles = "OWNER,ADMIN,ACCOUNTANT")]`
  - **Body**: `RecordExpenseCommand`.
- `GET /api/expenses/{id}`: Expense voucher details.
- `PUT /api/expenses/{id}`: Update expense record.
- `DELETE /api/expenses/{id}`: `[Authorize(Roles = "OWNER,ADMIN")]`
- `GET /api/expenses/categories/`: List categories with `is_direct_cost` flag.
- `POST /api/expenses/categories/`: `[Authorize(Roles = "OWNER,ADMIN")]`

### 7.7 Revenue, Invoices & Payments (`/api/invoices`)
- `GET /api/invoices/`: List invoices.
- `POST /api/invoices/`: `CreateInvoiceCommand`.
- `GET /api/invoices/{id}`: Invoice details and linked payment receipt vouchers.
- `POST /api/invoices/{id}/payments`:
  - **Auth**: `[Authorize(Roles = "OWNER,ADMIN,ACCOUNTANT")]`
  - **Body**: `RecordPaymentCommand`. Automatically triggers status transitions.

### 7.8 Heavy Equipment Fleet (`/api/equipment`)
- `GET /api/equipment/`: List fleet with ownership type and status.
- `POST /api/equipment/`: Add equipment to registry.
- `POST /api/equipment/allocations`: Deploy equipment to project with internal daily rate.
- `POST /api/equipment/{id}/maintenance`: Record maintenance costs.

### 7.9 Inventory & Trading (`/api/inventory`)
- `GET /api/inventory/items`: Catalog of items with SKU and unit of measure.
- `POST /api/inventory/items`: Create inventory item.
- `GET /api/inventory/balances/{branch_id}`: Current stock level per branch.
- `POST /api/inventory/transactions`:
  - **Body**: `ProcessInventoryTransactionCommand` (`STOCK_IN`, `STOCK_OUT`, `TRANSFER`, `ADJUSTMENT`). Executed inside an atomic transaction.

### 7.10 Regulatory Licensing (`/api/licensing`)
- `GET /api/licensing/`: Filter licenses by status, authority, expiration range.
- `POST /api/licensing/`: Register new permit application.
- `PUT /api/licensing/{id}`: Update approval status, issued dates, and expiration.

### 7.11 Financial Reports (`/api/reports`)
- `GET /api/reports/pnl`: Profit and Loss Statement.
- `GET /api/reports/cashflow`: Cash flow statements (inflows vs. outflows).
- `GET /api/reports/owner-equity`: Consolidated partner balance sheet.
- `GET /api/reports/branch-comparison`: Comparative profitability across branches.

### 7.12 Alerts & Intelligence (`/api/alerts`)
- `GET /api/alerts/`: Active critical and warning alerts.
- `PUT /api/alerts/{id}/resolve`: Mark alert as resolved.
- `POST /api/alerts/generate`: Run background scanning heuristics immediately.

### 7.13 Audit Logs (`/api/audit-logs`)
- `GET /api/audit-logs/`: `[Authorize(Roles = "OWNER,ADMIN")]`

### 7.14 System Administration (`/api/system`)
- `GET /api/system/health`: DB connectivity, migration status, memory usage.
- `POST /api/system/reset-database`: Super Admin/Owner only with safety confirmation.
- `GET /api/system/export-db`: Generates complete JSON database backup.

---

## 8. Cross-Cutting Concerns & Security Mandates

Strictly following `Backend_Engineering_Standards_EN.md`:

### 8.1 Zero-Trust Validation Pipeline (MediatR + FluentValidation)

```csharp
public class RecordExpenseCommandValidator : AbstractValidator<RecordExpenseCommand>
{
    public RecordExpenseCommandValidator()
    {
        RuleFor(x => x.Amount)
            .GreaterThan(0.00m)
            .WithMessage("Expense amount must be strictly greater than zero.");

        RuleFor(x => x.BranchId)
            .NotEmpty()
            .WithMessage("Branch ID is required for cost attribution.");

        RuleFor(x => x.CategoryId)
            .NotEmpty()
            .WithMessage("Expense category is mandatory.");

        RuleFor(x => x.Description)
            .NotEmpty()
            .MaximumLength(500);

        RuleFor(x => x.PaymentMethod)
            .Must(m => new[] { "CASH", "BANK_TRANSFER", "CHEQUE", "PETTY_CASH", "OWNER_A_PAID", "OWNER_B_PAID" }.Contains(m))
            .WithMessage("Invalid payment method.");
    }
}
```

### 8.2 RFC 7807 Global Exception Handling Middleware
All errors must return `application/problem+json`:

```json
{
  "type": "https://errors.multiagroup.com/validation-error",
  "title": "One or more validation errors occurred.",
  "status": 400,
  "detail": "Please refer to the errors property for additional details.",
  "instance": "/api/expenses",
  "extensions": {
    "traceId": "00-4bf92f3577b34da6a3ce929d0e0e4736-00",
    "errors": {
      "Amount": ["Expense amount must be strictly greater than zero."]
    }
  }
}
```

### 8.3 Structured Observability (Serilog)

```csharp
Log.Logger = new LoggerConfiguration()
    .ReadFrom.Configuration(builder.Configuration)
    .Enrich.FromLogContext()
    .Enrich.WithProperty("Application", "MultiAGroup.BOS")
    .Enrich.WithProperty("Environment", builder.Environment.EnvironmentName)
    .WriteTo.Console(new CompactJsonFormatter())
    .CreateLogger();
```

---

## 9. Definition of Done (DoD) & Implementation Roadmap

### 9.1 Phase-by-Phase Delivery Plan

| Phase | Duration | Scope & Key Deliverables |
| :--- | :--- | :--- |
| **Phase 1: Foundation & Identity** | Sprint 1 (Days 1–5) | - Setup 4 Clean Architecture projects with .NET 8 / 9.<br>- EF Core DbContext, PostgreSQL driver, and Fluent API configurations for all 25 entities.<br>- JWT Authentication, Argon2id/PBKDF2 hasher, Seed Data (Branches, Roles, Admin).<br>- RFC 7807 middleware & Serilog setup. |
| **Phase 2: Core Domain & Cost Accounting** | Sprint 2 (Days 6–10) | - Projects, WBS Stages, Budget Lines endpoints.<br>- Expenses module (Direct vs. Overhead categorization).<br>- Invoices & Payments ledger with automatic status transitions.<br>- Comprehensive Unit Tests for `FinancialCalculationEngine`. |
| **Phase 3: Operations & Partner Equity** | Sprint 3 (Days 11–15) | - Heavy Equipment registry & internal project allocation engine.<br>- Multi-branch inventory tracking & atomic stock transfers.<br>- Partner Equity Engine (50/50 balance recomputation & reimbursement tracking).<br>- Automated background alert scanner. |
| **Phase 4: Executive Intelligence & Hardening** | Sprint 4 (Days 16–20) | - Executive Dashboard endpoints & PnL/Cash Flow reports.<br>- Audit logging interceptor (capturing `old_values` & `new_values`).<br>- Integration test suite using `Testcontainers` (PostgreSQL).<br>- OpenAPI / Swagger documentation and Docker containerization. |

### 9.2 Mandatory Acceptance Criteria (DoD Checkoff List)
Before any pull request is merged to the main branch:
- [ ] **Architecture**: Solution strictly follows the 4-layer Clean Architecture with zero infrastructure leakage in `Domain`.
- [ ] **Async Hygiene**: No `async void`, zero `.Result` / `.Wait()`, all DB queries pass `CancellationToken`.
- [ ] **Database & EF Core**: Every read-only query uses `.AsNoTracking()` and `.Select()`. Zero N+1 query patterns.
- [ ] **Security**: All mutating endpoints require appropriate `[Authorize(Roles = "...")]`. Zero IDOR vulnerabilities.
- [ ] **Financial Precision**: All monetary calculations use `decimal(18,2)` with zero rounding losses.
- [ ] **Testing**: Domain and Application logic covered by Unit Tests ($> 85\%$ coverage). Critical paths covered by integration tests with real PostgreSQL.
- [ ] **Documentation**: OpenAPI schema generated with clear DTO descriptions and example payloads.
