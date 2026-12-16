# MOKA — GENERAL PROJECT SPECIFICATION

| | |
|---|---|
| **Document type** | General Project Specification |
| **Project** | Moka |
| **Copyright holder / original author** | Quitto |
| **License** | GNU GPL-3.0-or-later |
| **Primary language** | Python |
| **Package manager** | uv |
| **Architecture** | Layered Architecture + Domain-oriented organization + Modular Monolith |
| **Consolidated from** | MOKA — Master Specification v0.2 and MOKA — Project Context Brief |
| **Document location rationale** | Originally authored in the repository's established documentation directory, `doc/` (the brief's suggested `docs/` path was therefore not used — see §23.2, INC-07). **Relocated to `.agents/specs/` on 2026-12-10 by DEV decision**, which establishes `.agents/specs/` as the central, authoritative location for Moka specifications (see the relocation note below). |

**Relocation note (2026-12-10)** — This document was moved from `doc/GENERAL_SPECIFICATION.md` to `.agents/specs/GENERAL_SPECIFICATION.md` by explicit DEV decision on 2026-12-10, establishing `.agents/specs/` as the central, authoritative location for Moka specifications. The document body was preserved on relocation; apart from this metadata line, this note, and the relocation bullet in §25, no section was rewritten. Repository-state statements in §23 reflect the review at authoring time and are intentionally left unchanged.

---

## 0. Reading conventions

### 0.1 Requirement status labels

Every major requirement in this document carries exactly one of the following status labels. They mirror the distinctions mandated by the Context Brief §1.1 and are never interchangeable.

| Label | Meaning | Promotion rule |
|---|---|---|
| **[Confirmed]** | Explicitly established project requirement. Implementation is expected. | May only be changed by an explicit DEV decision. |
| **[Architectural intention]** | Preferred approach. Direction is expected, but technical details may still require validation. | May be refined by evidence without being downgraded; must not be silently hardened into a mandatory mechanism. |
| **[Proposed]** | A reasonable implementation candidate that requires evaluation and approval. | **Never** becomes a requirement without explicit DEV approval. |
| **[Open]** | Explicitly unresolved. Must remain unresolved until the DEV approves a resolution. | No agent may close it on its own. |
| **[UNKNOWN]** | Information that could not be verified or has not been specified at all. | Resolved only by inspection, experimentation, or DEV input. |
| **[Superseded]** | A requirement, definition or criterion that once existed and was removed from active scope by an explicit DEV decision. | Kept only for traceability. It must never guide implementation and must not be reintroduced without a new explicit DEV decision. |

Supporting evidence classification (used mainly in §23):

- **FACT** — confirmed by direct inspection of the repository.
- **INFERENCE** — conclusion derived from inspected evidence.
- **PROPOSAL** — unapproved candidate.
- **UNKNOWN** — not verified.

### 0.2 Terminology (canonical, used consistently throughout)

| Term | Definition |
|---|---|
| **Project** | A managed repository/directory tree containing a .moka/ directory with its authoritative JSON documents. |
| **Task** | The central domain object; an independently creatable unit of work identified by a UUID. |
| **Claim** | An exclusive, expiring reservation of a task by one executor. |
| **Lease** | The temporal validity of a claim; expiry permits recovery. |
| **Assignee** | The actor responsible for a task (may differ from the current executor). |
| **claimed_by** | The current executor holding the claim. |
| **Named vector** | **[Superseded]** A field-specific vector that would be stored in a vector-store record (title, description, requirements). Removed with the vector direction on 2026-12-11. |
| **Point** | **[Superseded]** A vector-store record holding named vectors. Removed with the vector direction on 2026-12-11. |
| **Persistence-first** | The invariant that authoritative JSON persistence precedes and survives any update of a derived index. |
| **Derived index** | Any metadata, textual or ordering index reconstructed from authoritative JSON. Derived indexes are never authoritative. |
| **Operation** | Low-level primitive over a resource/project (Read, Write, Update, Delete) carrying an explicit project target. Composed by Actions; it does not coordinate services by itself. |
| **Action** | High-level use case that coordinates several Operations (e.g. CreateTask, UpdateTask, DeleteTask, DuplicateTask, MoveTask). Executable, not atomic by construction — concurrency guarantees remain explicit requirements. |
| **Harness** | An external development environment / MCP client (OpenCode, Codex, Claude, …). |
| **Workspace** | The global registry of projects; never duplicates authoritative project data. |

---

## 1. Project overview

### 1.1 What Moka is

**[Confirmed]** Moka is a local-first **Project and Task Management** system for human developers and AI coding agents. It provides one consistent management interface through which users and external agents can create and organize projects, register tasks, manage dependencies and subtasks, configure workflows, assign and reserve tasks, track status, search for relevant tasks, and retrieve task information through MCP.

**[Confirmed]** Moka manages tasks only. External harnesses execute the actual development work. Moka is intentionally **not** an AI agent, an LLM orchestration framework, or a distributed task execution engine.

**[Confirmed]** Moka is provider- and harness-independent. Compatible consumers include OpenCode, Codex, Claude and any other MCP-compatible client. Moka must not couple project data to a specific AI provider or harness.

### 1.2 Product shape

**[Confirmed]** Moka exposes two ports over the same application core:

- a **CLI** as the primary human interface;
- an **MCP server** for external AI harnesses.

**[Confirmed]** Moka must remain useful with **zero generative AI**: ordinary task registration and management consume no LLM tokens.

**[Architectural intention]** The system is a single logical application (modular monolith) implemented in Python, using JSON as the authoritative storage format. Retrieval is deterministic textual search plus metadata filters over derived indexes; no embedding model, vector store or generative model takes part in ordinary operation.

### 1.3 Current repository state (summary)

**[FACT]** At the time of authoring, the repository is an early skeleton: it contains package metadata, a full GPL-3.0 license text, a one-line README, a .python-version file, an empty-or-unreadable doc/arquiteture.drawio, and four Python files under src/moka/apps/domain/ (one dataclass Project, two enums Tags and Categorys, and a main() stub). Full evidence is recorded in §23.

**[FACT]** No tests/, uv.lock, .agents/, or additional documentation exists in the repository. *(Historical authoring snapshot. Current repository state diverges — see the 2026-12-11 note in §23.1: `uv.lock` and `.agents/` now exist, and the package layout changed.)*

---

## 2. Motivation and objectives

### 2.1 Original problem

**[Confirmed]** Moka originated from the fragmentation of task management and contextual retrieval across multiple AI coding harnesses. The observed failure modes were:

- unnecessary context consumption by agents;
- repeated interpretation of the same task documents;
- repeated construction of project context;
- dependence on harness-specific workflows;
- difficulty sharing task state across agents;
- excessive manual effort to register and organize tasks.

**[Confirmed]** The originating idea was a small, independent CLI that manages project tasks and exposes them through a standardized interface, so that an agent can retrieve only the relevant task instead of loading every document in a project. A retrieval improvement based on local embeddings and a vector store was explored afterwards and **removed from active scope by DEV decision on 2026-12-11** (§3.5, §13); task discovery is now served by deterministic textual search and metadata filters.

### 2.2 Objectives

**[Confirmed]** Moka should provide:

1. Project registration and discovery.
2. Task creation and management.
3. Task categorization (category + tags).
4. Task dependencies and optional hierarchies.
5. Task assignment.
6. Execution reservation (claims and leases).
7. Status management with project-configurable workflows.
8. Search and retrieval (deterministic textual retrieval and metadata filters).
9. Basic lifecycle history.
10. MCP integration.
11. Local persistent project data.
12. A CLI usable without any AI.

### 2.3 Fundamental design philosophy

| Principle | Status | Statement |
|---|---|---|
| Local-first | **[Confirmed]** | Project information stays in the local project environment; ordinary task management requires no remote infrastructure. |
| Harness independence | **[Confirmed]** | No dependency on OpenCode, Codex, Claude or any specific harness. |
| Zero-LLM operation | **[Confirmed]** | Creating, modifying and organizing tasks never requires generative AI. |
| On-demand execution | **[Confirmed]** | No always-running daemon; the runtime initializes when a CLI operation or an MCP connection needs it. |
| Persistence independence | **[Confirmed]** | Task documents remain valid and accessible when any derived index is unavailable or must be rebuilt; search infrastructure is never the source of truth. |
| Incremental complexity | **[Confirmed]** | Implement only what the project currently needs; no speculative sophistication. |
| Replaceable infrastructure | **[Confirmed]** | Infrastructure components (storage, derived-index implementations) are replaceable behind contracts. |
| Recoverable derived indexes | **[Confirmed]** | Derived indexes can be rebuilt from authoritative documents. |
| No retrieval model dependency | **[Confirmed]** | Ordinary operation requires no embedding model, no vector database and no generative model; this was reaffirmed by DEV decision on 2026-12-11 (§3.5). |


---

## 3. Scope and non-goals

### 3.1 In scope

**[Confirmed]** The following capabilities are in scope for the product:

- Project-per-repository management with a .moka/ directory.
- Global workspace/project registry (as a discovery convenience, not a data store).
- Task CRUD with quick capture, structured creation, and incremental enrichment.
- Optional subtasks, dependencies and (see §23.3, AMB-01) organizational groups.
- Category and multiple tags, **project-configurable** without source-code changes.
- Human and AI-agent assignment with distinct responsibility vs. execution ownership.
- Exclusive reservation by default, optional explicit collaboration, lease expiry and recovery.
- Project-configurable status workflows with validated transitions.
- JSON authoritative persistence with atomic writes, schema validation, schema versioning and content hashes.
- JSONL basic lifecycle event history.
- Deterministic textual search and metadata filters over derived indexes.
- Derived-index maintenance with explicit validation before index updates.
- CLI and MCP interfaces over the same services.
- Manual index status and reconstruction.

### 3.2 Non-goals (explicit)

**[Confirmed]** Moka is **not**, and must not become:

- an AI agent or autonomous executor;
- an LLM orchestration framework or LLM framework;
- a replacement for OpenCode or Codex;
- a distributed task execution engine or microservice architecture;
- a Git replacement or Git integration layer;
- a general-purpose knowledge management platform or document manager;
- a mandatory cloud service or cloud collaboration platform;
- a code execution or repository synchronization tool;
- a conversational AI product;
- a system requiring mandatory external AI APIs.

### 3.3 Explicitly forbidden implementation choices

**[Confirmed]** The initial architecture must **not** introduce:

- relational SQL persistence (SQLite, PostgreSQL) — not required;
- FTS5 solely to obtain full-text search;
- Git dependence or Git command execution;
- a mandatory daemon or persistent background workers;
- generative AI for basic task registration;
- automatic background index reconstruction;
- mandatory remote AI/embedding services;
- an embedding model, a vector database or a vector index as part of the active architecture (DEV decision, 2026-12-11 — see §3.5).

**[Confirmed]** The vector direction recorded in earlier drafts of this document is **closed and out of scope**. It is retained only as historical record (§13) and must not be implemented, planned or described as future work without a new explicit DEV decision.

**[Confirmed]** .moka/ may be versioned by an **external** Git workflow chosen by the owner; this is external to Moka and must not be implemented by Moka (see OD-20).

### 3.4 License and authorship

**[Confirmed]** Moka is licensed under the **GNU General Public License version 3 or any later version** (SPDX: GPL-3.0-or-later). The repository contains the complete official GPL-3.0 text. The original author and copyright holder is Quitto; source files carry the notice:

    # Copyright (C) 2026 Quitto
    # SPDX-License-Identifier: GPL-3.0-or-later
    #
    # This file is part of Moka.

**[Confirmed]** Original copyright notices are preserved; additional contributors receive appropriate recognition. The licensing model is not changed without authorization.

### 3.5 Removed scope — DEV decision of 2026-12-11

**[Superseded]** The following were removed **entirely** from active scope by explicit DEV decision on 2026-12-11. They are recorded here so the removal is traceable, not as pending or future work:

- Sentence Transformers and any embedding model/provider;
- `EmbeddingService`, embedding providers and embedding configuration (model, revision, dimension, distance, normalization, embedding schema);
- Qdrant, `VectorStore`, named vectors, vector ingestion and vector `Point` records;
- embeddings of title, description or requirements, and the fixed field weights that combined them;
- model-input adapters/projectors and any injection of vectors into generative models;
- semantic/vector retrieval, hybrid lexical+vector search and the corresponding index synchronization, rebuild and operational requirements.

**[Confirmed]** What was **preserved** by the same decision:

- authoritative JSON, one document per task, JSONL event history, SHA-256 content hashes, atomic writes, schema validation and schema versioning;
- derived data that is always reconstructible from authoritative JSON;
- deterministic textual search and metadata filters with no AI involved; the textual algorithm itself remains open (BM25 is **not** approved, §4.6 FR-S4);
- zero-LLM operation, no generative API or harness requirement, no daemon; Core in Python; CLI and MCP over the same Services/Runtime;
- Modular Monolith + Layered Architecture + domain-oriented organization.

**[Superseded]** §13 (`embedding configuration`) and §13.4 (`model-input adaptation`) are closed by this decision. The research report `doc/research/moka-model-input-adapter-research.md` remains as **historical, closed research only** and is not a dependency, backlog item or design input of the active specification.

---

## 4. Functional requirements

Each requirement below is a capability statement. Status labels follow §0.1.

### 4.1 Project management

| ID | Requirement | Status |
|---|---|---|
| FR-P1 | Every managed project **may** have its own .moka/ directory containing project.json, tasks/, index/, and history/. | **[Confirmed]** |
| FR-P2 | The project-local .moka/ directory is authoritative; it is never replaced or duplicated by the workspace. | **[Confirmed]** |
| FR-P3 | A global workspace maintains references to registered projects and can discover, list, resolve locations and provide a global entry point for task management. | **[Confirmed]** |
| FR-P4 | .moka/ is discovered by searching the current directory and its ancestors, on demand. | **[Confirmed]** |
| FR-P5 | Moka must not require Git, execute Git commands, manage branches, create commits, or depend on Git metadata. | **[Confirmed]** |
| FR-P6 | The global registry location and schema are not yet defined. | **[Open]** (OD-10) |

### 4.2 Task management

| ID | Requirement | Status |
|---|---|---|
| FR-T1 | Tasks are independent by default; subtasks and dependencies are optional. | **[Confirmed]** |
| FR-T2 | Subtasks represent decomposition of work; dependencies represent execution constraints. | **[Confirmed]** |
| FR-T3 | Three creation methods are supported: Quick Capture (minimal), Structured Creation (explicit fields), Incremental Creation (register first, enrich later). | **[Confirmed]** |
| FR-T4 | Every creation method works without generative AI and consumes no LLM tokens. | **[Confirmed]** |
| FR-T5 | Each task is stored as an independent JSON document identified by a UUID. | **[Confirmed]** |
| FR-T6 | Category is a single primary classification per task; tags allow multiple additional classifications. | **[Confirmed]** |
| FR-T7 | Categories and tags are controlled by project-level configuration and validated enum-like **without source-code modification** when a project adds an allowed value. | **[Confirmed]** |
| FR-T8 | Requirements are optional textual entries and are searchable content. | **[Confirmed]** |
| FR-T9 | Acceptance Criteria is intentionally **excluded** from the initial task schema. | **[Confirmed]** |
| FR-T10 | The exact UUID version is undecided. | **[Open]** (OD-01) |
| FR-T11 | The complete project JSON schema is undecided. | **[Open]** (OD-02) |
| FR-T12 | Optional organizational groups (non-dependency groupings) are mentioned in the brief but absent from the Master Specification task schema. | **[Open]** (AMB-01 / OD-22) |

### 4.3 Assignment and execution ownership

| ID | Requirement | Status |
|---|---|---|
| FR-A1 | Moka supports assignment to humans and AI agents. | **[Confirmed]** |
| FR-A2 | The concepts assignee, claimed_by, agent_id, and harness are kept strictly separate. | **[Confirmed]** |
| FR-A3 | A task may have an assignee without being currently claimed. | **[Confirmed]** |
| FR-A4 | MCP client metadata is used for best-effort harness identification; the user must not manually select the harness on every operation. | **[Confirmed]** |
| FR-A5 | Client metadata is self-reported and must never be treated as authenticated identity. | **[Confirmed]** |
| FR-A6 | A safe fallback exists for unidentified clients. | **[Confirmed]** |

### 4.4 Reservation and concurrency

| ID | Requirement | Status |
|---|---|---|
| FR-R1 | Exclusive reservation is the default: only one primary executor may claim a task at a time. | **[Confirmed]** |
| FR-R2 | Explicit collaboration is supported when requested, recording each participating actor individually. | **[Confirmed]** |
| FR-R3 | Claims support expiry, release, recovery of expired claims, and conflict detection. | **[Confirmed]** |
| FR-R4 | The system prevents lost updates when multiple processes modify the same task. | **[Confirmed]** |
| FR-R5 | Exact lease durations are configurable and undecided. | **[Open]** (OD-13) |
| FR-R6 | The file-locking mechanism is undecided; atomic JSON replacement and suitable locking must be evaluated. | **[Open]** (OD-12) |
| FR-R7 | The safe data-access model when CLI and MCP run simultaneously is undecided. | **[Open]** (OD-11) |

### 4.5 Lifecycle and history

| ID | Requirement | Status |
|---|---|---|
| FR-L1 | Default states are CAPTURED, PLANNING, READY, IN_PROGRESS, BLOCKED, REVIEW, DONE, CANCELLED. | **[Confirmed]** |
| FR-L2 | Projects may customize states and transitions; the system validates configured transitions. | **[Confirmed]** |
| FR-L3 | The exact workflow schema (states, transition table format) remains to be designed. | **[Open]** (OD-21) |
| FR-L4 | Basic lifecycle history is stored as JSONL and covers only creation, status changes, assignment changes, claim/release, completion and cancellation. | **[Confirmed]** |
| FR-L5 | Agent conversations and full execution transcripts are not persisted. | **[Confirmed]** |

### 4.6 Search and indexing

| ID | Requirement | Status |
|---|---|---|
| FR-S1 | Task retrieval is deterministic textual search over task content plus metadata filters, independently usable and requiring no embedding model or generative AI. | **[Confirmed]** |
| FR-S2 | Semantic/vector search (local embeddings, vector store, named vectors, field weights) is **removed from scope** by DEV decision 2026-12-11 (§3.5). | **[Superseded]** |
| FR-S3 | Fixed vector field weights (Title 50%, Description 30%, Requirements 20%) are **removed from scope** with FR-S2. The textual searchable fields remain title, description and requirements. | **[Superseded]** |
| FR-S4 | The textual retrieval algorithm and index architecture are undecided; BM25 is a candidate, not approved. | **[Open]** (OD-04/05) |
| FR-S5 | Hybrid lexical+vector combination is **removed from scope** with FR-S2; there is no second retrieval mechanism to fuse. | **[Superseded]** |
| FR-S6 | Query composition is deterministic and inspectable: textual terms and metadata filters combine by explicit rules and never require an LLM to route or rewrite. | **[Confirmed]** |
| FR-S7 | Manual index operations (status, rebuild, rebuild --project) exist; no automatic background reconstruction. | **[Confirmed]** |
| FR-S8 | The derived-index schema (metadata and textual index representation) is undecided. | **[Open]** (OD-03) |

### 4.7 Interfaces

| ID | Requirement | Status |
|---|---|---|
| FR-I1 | The CLI is the primary human interface and supports project, task and index command groups. | **[Confirmed]** |
| FR-I2 | All CLI operations work without generative AI and without a daemon. | **[Confirmed]** |
| FR-I3 | The MCP server exposes application services without duplicating business rules and invokes the same Services/Runtime as the CLI. | **[Confirmed]** |
| FR-I4 | The exact MCP tool schemas are undecided. | **[Open]** (OD-14) |
| FR-I5 | The final CLI syntax and command details are subject to implementation refinement. | **[Open]** (OD-19) |
| FR-I6 | The CLI framework is a candidate decision (Typer suggested). | **[Open]** (OD-15) |

---

## 5. Domain model

### 5.1 Task entity (initial schema)

**[Confirmed]** The initial task schema is:

| Field | Type | Required | Notes |
|---|---|---|---|
| id | UUID | Yes | Version **[Open]** (OD-01). |
| title | String | Yes | Searchable. |
| description | String | No | Searchable. |
| status | Configurable enum | Yes | See §6. |
| priority | Enum | No | Allowed values not yet specified (**[UNKNOWN]**, §21.2). |
| category | Project-configured enum | No | Single value. |
| tags | Project-configured enum[] | No | Multiple values. |
| dependencies | UUID[] | No | Execution constraints. |
| subtasks | UUID[] | No | Work decomposition. |
| assignee | Actor Reference | No | Responsible actor; schema **[Open]** (OD-02 family). |
| claimed_by | Execution Reference | No | Current executor; schema **[Open]**. |
| requirements | String[] | No | Searchable. |
| created_at | Datetime | Automatic | — |
| updated_at | Datetime | Automatic | — |
| content_hash | SHA-256 | Automatic | Change detection. |

**[Confirmed]** Acceptance Criteria is **not** part of this schema.

**[Confirmed]** Category identifies the primary classification; tags provide multiple additional classifications. Both are validated against project-level configuration, and adding an allowed value must not require modifying source code.

### 5.2 Project entity

**[Confirmed]** A project is identified by a name and a filesystem location and owns a .moka/ directory.

**[Open]** The complete Project JSON schema (project.json) is undecided (OD-02). It must at minimum be capable of holding project-level configuration (categories, tags, states, transitions), but its exact fields are not settled.

**[FACT]** The repository contains `src/moka/domain/models/Project.py`, a `@dataclass(frozen=True, init=False)` with `name: str` and `path: Path`, plus read-only path properties `moka_path`, `tasks_path`, `config_path` and `history_path`, and a `getTaskById` helper (repository state at 2026-12-11). It is a domain identity object, **not** the authoritative project schema, and must not be treated as one. It no longer carries the legacy `categorys` list described in §23.2 INC-04 (that record is historical).

### 5.3 Actor and execution references

**[Confirmed]** assignee, claimed_by, agent_id and harness are distinct concepts. assignee is the responsible actor; claimed_by is the executor; agent_id is the execution identity when available; harness is the originating environment.

**[UNKNOWN]** The concrete serialization of an Actor Reference and an Execution Reference (field names, nesting, optionality) has not been specified and is not listed among the approved open decisions. It must be designed before Phase 3 and approved by the DEV.

### 5.4 Events

**[Confirmed]** An event record captures a lifecycle occurrence (creation, status change, assignment change, claim, release, completion, cancellation) appended to history/events.jsonl.

**[UNKNOWN]** The event record schema (field names, ordering guarantees, actor representation) is not specified.

### 5.5 Derived index state

**[Confirmed]** Derived state exists to identify records whose derived representation is stale, keyed to content hashes.

**[Open]** Where that per-record state lives and how it is represented (OD-03, OD-18) is undecided. It is constrained by the approved decision that per-task indexing metadata belongs to the task's own JSON, not to a separate per-project manifest (architecture contract C8).

---

## 6. Task lifecycle

### 6.1 Default states

**[Confirmed]** The default workflow states are CAPTURED, PLANNING, READY, IN_PROGRESS, BLOCKED, REVIEW, DONE and CANCELLED.

    CAPTURED -> PLANNING -> READY -> IN_PROGRESS -> REVIEW -> DONE
                                        |
                                        +-> BLOCKED
                                        +-> CANCELLED

The diagram above is illustrative of the default state set, not a mandated transition graph.

### 6.2 Configurable workflow

**[Confirmed]** Projects may customize available states and valid transitions, and Moka must validate configured transitions (an invalid transition is rejected with an explicit error).

**[Open]** The exact workflow schema — how states and transitions are declared in project configuration, whether states are renamed/extended, and the transition policy format — remains to be designed (OD-21).

### 6.3 Lifecycle invariants

**[Confirmed]**

- A task always has exactly one status.
- A status change appends a history event.
- updated_at changes on any modification.
- Completion and cancellation are terminal within the default workflow unless project configuration defines otherwise.


---

## 7. Project organization

### 7.1 Project-per-repository

**[Confirmed]** Each managed project may contain its own .moka/ directory:

    MyProject/
    ├── .moka/
    │   ├── project.json
    │   ├── tasks/
    │   ├── index/
    │   └── history/
    ├── src/
    └── README.md

**[Confirmed]** The project directory contains its task data and associated configuration. .moka/ is authoritative. `.moka/` contains **no** vector data, no embedding model files and no vector-store directory (§3.5); `index/` holds derived metadata/textual indexes only.

### 7.2 Global workspace

**[Confirmed]** A global workspace maintains references to registered projects, may discover and list them, resolve locations, and provide a global entry point for task management.

**[Confirmed]** The workspace must **not** duplicate project documents. .moka/ remains authoritative.

**[Open]** The exact registry location and schema remain open (OD-10).

### 7.3 Discovery

**[Confirmed]** Discovery searches the current directory and parent directories for .moka/, on demand. Global registration supports managing projects from outside their repositories.

### 7.4 Git independence

**[Confirmed]** Git is not part of Moka's architecture. Moka does not execute Git commands, manage branches, create commits, or depend on Git metadata. The earlier Git analogy describes only project-local organization and a CLI-driven workflow.

**[Open]** Whether .moka/ files are versioned by an external Git workflow is the owner's decision, external to Moka (OD-20).

---

## 8. Runtime responsibilities

### 8.1 On-demand execution

**[Confirmed]** Moka must not require a continuously running daemon. The runtime initializes when an operation is requested:

- a CLI command initializes the runtime, executes one operation, and terminates;
- an MCP server is started by the harness and remains active for the MCP connection lifecycle;
- search and indexing execute when requested.

**[Confirmed]** An active MCP process during an existing harness connection does **not** constitute an always-on Moka daemon.

### 8.2 Runtime duties

**[Confirmed]** The runtime must:

1. Resolve the current project.
2. Load project configuration.
3. Initialize required infrastructure.
4. Validate incoming requests.
5. Execute application services.
6. Coordinate JSON persistence.
7. Update derived indexes when appropriate.
8. Report partial failures.
9. Close resources cleanly.

**[Confirmed]** The runtime is the central coordinator, **not** the authoritative storage. Actual persistence is implemented through infrastructure adapters. The runtime must not duplicate domain or infrastructure logic.

**[Confirmed]** Application work is expressed as high-level **Actions** (use cases such as create, update, delete, duplicate or move a task) composed of primitive **Operations** (Read, Write, Update, Delete) that carry an explicit project target. Composition does **not** make an Action atomic or free of races: lost-update prevention, atomic writes, conflict detection, cross-process coordination, claim exclusivity and version validation remain explicit requirements (§16). The contracts are recorded in `.agents/specs/moka-architecture.md` §13.5 and §15.3.

### 8.3 Composition

**[Architectural intention]** Bootstrap performs dependency composition (wiring services to infrastructure adapters). Avoid circular dependencies.

---

## 9. Layered architecture

### 9.1 Architectural style

**[Confirmed]** Moka uses **Layered Architecture + Domain-oriented organization + Modular Monolith**. The application remains a single logical system.

**[Confirmed]** The system avoids premature:

- microkernel architecture;
- plugin registries;
- distributed services;
- event buses;
- complex dependency-injection frameworks;
- persistent background workers.

### 9.2 Intended directory organization

**[Superseded — 2026-12-11]** The tree below is retained as the historical authoring record. The **active** directory reference is `.agents/specs/moka-architecture.md` §5.1 (lowercase, and without any embeddings or vector directories), which supersedes this section. The two vector-related lines were removed from the tree to avoid implying active structure; nothing else in the tree is asserted as current.

**[Architectural intention]** The intended structure at authoring time was:

    Moka/
    ├── src/
    │   └── moka/
    │       ├── Ports/
    │       │   ├── CLI/
    │       │   └── MCP/
    │       ├── Services/
    │       │   ├── Tasks/
    │       │   ├── Projects/
    │       │   ├── Search/
    │       │   └── Indexing/
    │       ├── Domain/
    │       │   ├── Models/
    │       │   ├── Interfaces/
    │       │   ├── DTO/
    │       │   ├── Enums/
    │       │   └── Exceptions/
    │       ├── Infrastructure/
    │       │   ├── Storage/JSON/
    │       │   └── Indexing/
    │       ├── Runtime/
    │       │   ├── Bootstrap/
    │       │   ├── ProjectDiscovery/
    │       │   └── Application/
    │       └── Config/
    ├── tests/
    │   ├── Unit/
    │   ├── Integration/
    │   └── E2E/
    ├── pyproject.toml
    ├── uv.lock
    ├── LICENSE
    └── README.md

**[Superseded]** The PascalCase statement below belongs to the historical tree; it does not describe the active structure.

**[Superseded]** PascalCase is used for the main architectural directories and their subdirectories. Python module filenames may follow conventional lowercase naming.

**[Confirmed]** Directories are not populated with empty files before their responsibilities exist.

**[Superseded]** The tree above was the intended organization at authoring time; it does not describe the current repository, nor the active reference (`.agents/specs/moka-architecture.md` §5.1, which is lowercase). The current divergence is recorded in §23 (INC-01) as a historical finding.

### 9.3 Layer responsibilities

| Layer | Responsibility | Status |
|---|---|---|
| **Ports** | External interfaces (CLI, MCP). Receive requests and delegate to runtime/services. | **[Confirmed]** |
| **Services** | Application operations: tasks, projects, search, indexing coordination. | **[Confirmed]** |
| **Domain** | Core business concepts: entities, models, DTOs, enums, exceptions, contracts. Must not depend on concrete infrastructure. | **[Confirmed]** |
| **Infrastructure** | Concrete implementations: JSON storage, derived-index implementations, low-level technical I/O. | **[Confirmed]** |
| **Runtime** | Assembly and execution: discovery, config loading, service initialization, persistence coordination, indexing triggering, error handling, lifecycle. | **[Confirmed]** |
| **Config** | Application-level and project-level configuration definitions. | **[Confirmed]** |

### 9.4 Dependency direction

**[Confirmed]** Dependency inversion is maintained at infrastructure boundaries:

    CLI / MCP
        |
        v
    Runtime
        |
        v
    Services
        |
        v
    Domain Contracts
        ^
        |
    Infrastructure Implementations

**[Confirmed]** Services depend on abstractions; infrastructure provides concrete implementations; bootstrap composes them; circular dependencies are avoided.

### 9.5 Evolution constraint

**[Confirmed]** Rust may replace selected components in the future (prioritizing components with demonstrated performance/resource constraints: indexing, textual search ranking, high-frequency data operations). Abstractions must **not** be created solely for a hypothetical Rust migration; stable data formats, explicit contracts and separation of infrastructure implementations are preserved instead.

---

## 10. Persistence model

### 10.1 JSON as source of truth

**[Confirmed]** JSON files are the authoritative storage format:

    .moka/
    ├── project.json
    ├── tasks/
    │   └── <task-uuid>.json
    ├── index/
    │   └── <derived metadata/textual indexes>
    └── history/
        └── events.jsonl

**[Confirmed]** Each task has an independent document. The exact derived-index schema remains open (OD-03). `.moka/` holds no vector data and no vector-store directory (§3.5).

### 10.2 Storage rules

**[Confirmed]**

- Persist original data in JSON.
- Use JSON indexes only as derived data.
- Use JSONL for basic event history.
- Use SHA-256 for content integrity and change detection.
- Include schema versioning.
- Use atomic writes.
- Validate documents before persistence.
- Preserve stable task identifiers.
- Prevent accidental data duplication.
- Allow index reconstruction.

**[Confirmed]** No relational SQL persistence in the initial architecture. SQLite, PostgreSQL and FTS5 are not required.

### 10.3 Derived data

**[Confirmed]** The following are **not** authoritative and must be reconstructible from authoritative documents and configuration:

- metadata indexes;
- textual search indexes;
- any ordering/ranking structures derived from task content.

**[Superseded]** Vector representations and vector-store payloads were part of this list until 2026-12-11; they are no longer part of the architecture (§3.5).

### 10.4 Write order

**[Confirmed]** Persistence-first order:

1. Validate the request.
2. Atomically persist the JSON document.
3. Update the derived indexes that Moka maintains.
4. Report success, or degraded index state when step 3 failed.

**[Confirmed]** No distributed-transaction guarantee between JSON persistence and derived indexes may be claimed. If the process fails between steps, the JSON must be preserved and the stale/failed index state must be detectable and recoverable through the manual index commands. A successful JSON write is never proof that a derived index update also succeeded.

---

## 11. Derived index maintenance and validation

**[Superseded — 2026-12-11]** This section previously specified vector ingestion between JSON documents and Qdrant (§11.1–§11.5). Vector ingestion, Qdrant and named vectors were removed from active scope by DEV decision on 2026-12-11 (§3.5). The section is retained — with its identifiers — because the responsibilities that remain are the same category of problem: keeping a derived index consistent with authoritative JSON. It no longer describes a vector store.

### 11.1 Derived index boundary

**[Confirmed]** Moka maintains derived indexes over authoritative JSON documents. The derived index is never the source of truth, and no derived-index component may hold authoritative task data.

**[Confirmed]** Its responsibilities include:

- receiving validated task data after JSON persistence;
- selecting the indexable content (for textual search: title, description, requirements; for metadata: status, priority, category, tags, assignment metadata, project identity);
- validating the record before it is written to the index;
- validating the index schema/version it writes against;
- recording index success, staleness or failure;
- reporting the outcome to the caller.

### 11.2 Pre-index validation

**[Confirmed]** Before a record reaches a derived index, validate:

1. Task UUID.
2. Project identity.
3. Required searchable fields.
4. Field types of the indexable content.
5. Index schema/version compatibility.
6. Content hash used for staleness detection.
7. Metadata field types and allowed filter values.
8. Required index metadata.

**[Confirmed]** The application layer owns business validation; the index implementation enforces its own structural constraints. Index-side validation never replaces application validation.

### 11.3 Pipeline

**[Confirmed]**

    Incoming Action / Operation
          |
          v
    Runtime coordination
          |
          v
    Domain Validation
          |
          v
    Atomic JSON Persistence
          |
          v
    Derived Index Update (metadata / textual)
          |
          v
    Index State Record

**[Confirmed]** JSON persistence takes priority. If the derived-index update fails, the original task remains successfully persisted and the failure is reported as degraded index state.

### 11.4 Index consistency

**[Confirmed]** The system maintains enough derived state to identify records whose index entry is stale, using content hashes to detect actual content change.

**[Confirmed]** Searchable content is title, description and requirements. A change to those fields is followed by an immediate textual-index update attempt (C7). Metadata-only changes (status, priority, category, tags, assignment metadata) must **not** require recomputing the textual representation; they update the metadata index entry only.

**[Confirmed]** A failed index update is reported as stale/degraded and is recoverable only via manual reindexing. The manual-only rule governs recovery from failure; it does not replace the immediate update attempt required after persistence. Synchronization must never be silently claimed as complete.

**[Open]** The concrete representation of the per-record derived state remains open (OD-03, OD-18) and is constrained by the approved decision that per-task indexing metadata belongs to the task's own JSON (architecture contract C8).

### 11.5 Derived index data organization

**[Confirmed]** A derived index holds at most one record per task. A record carries the task UUID, the project identity and the metadata needed for filtering.

**[Confirmed]** Project-scoped filtering must not return tasks from another project. Metadata filters cover project, status, priority, category and tags.

**[Superseded]** The former §11.5 specified one Qdrant `Point` per task with named vectors `title`, `description` and `requirements`. That organization was removed with the vector direction on 2026-12-11; no field layout of a derived record is settled yet (OD-03).


---

## 12. Search architecture

### 12.1 Retrieval scope

**[Confirmed]** Retrieval is local, deterministic and text-based: it matches query terms against task content (title, description, requirements) and applies metadata filters (project, status, priority, category, tags). It returns task identifiers and metadata; the original JSON document is retrieved only when required.

**[Superseded]** The former §12.1 specified semantic retrieval through Sentence Transformers, Qdrant, named vectors, fixed field weights and metadata filtering. That mechanism was removed from active scope on 2026-12-11 (§3.5).

### 12.2 Textual retrieval

**[Confirmed]** A textual retrieval capability is required and must be independently usable.

**[Open]** The algorithm and index architecture are open (OD-04). BM25 is a candidate to be studied, not approved (OD-05). The implementation is local and does not require a vector store (OD-23 closed on 2026-12-11). SQL/FTS5 must not be introduced merely to obtain full-text search.

### 12.3 Hybrid search

**[Superseded]** Hybrid combination of textual and vector results was a requirement between 2026-12-05 and 2026-12-11. With the vector mechanism removed, there is no fusion step; `SearchServices` (architecture contract C9) keeps a single public search surface that combines textual matching and metadata filters. No fusion algorithm (e.g. RRF) is approved or planned.

### 12.4 Query composition

**[Confirmed]** Query composition is deterministic and inspectable: textual terms and filters combine by explicit, documented rules. No generative LLM may be required to route, rewrite or expand a query.

**[Confirmed]** Determinism must not become an excuse for unnecessary complexity: the composition rules stay simple until a real retrieval problem requires more.

### 12.5 Result presentation

| Interface | Behavior | Status |
|---|---|---|
| MCP | Summarized results by default (task ID, title, status, category, short contextual description); complete document retrievable separately. | **[Confirmed]** |
| CLI | Supports summarized and full detail modes; easy human inspection without AI. | **[Confirmed]** |
| Any | Internal index structures (index records, postings, scores' internals) are never exposed in ordinary responses; callers receive task identifiers and metadata. | **[Confirmed]** |

---

## 13. Embedding configuration — SUPERSEDED AND CLOSED (2026-12-11)

**Status: removed from active scope by DEV decision on 2026-12-11 (§3.5).**

**[Superseded]** This section previously specified local embedding execution (Sentence Transformers), model configuration and overrides (provider, model identifier, revision, dimensionality, distance, normalization, embedding schema), named embeddings per field, the fixed weights Title 50% / Description 30% / Requirements 20%, and — in §13.4 — the distinction between retrieval embeddings and model-input embeddings, including the exploratory model-input adapter proposal.

None of that is part of the active specification. There is:

- no embedding model, provider or `EmbeddingService` requirement;
- no embedding configuration, dimension, normalization or schema version;
- no field weighting and no vector compatibility/reindexing rule;
- no model-input adapter, projector or inference-integration requirement;
- no open decision authorizing any of the above. OD-25 is **Closed — out of scope** (§21).

**[FACT — repository state, updated 2026-12-16]** The residual vector code that existed when this section was closed — `src/moka/infra/embeddings/EmbeddingService.py` (an incomplete Sentence Transformers prototype), `tests/TestEmblading.py` and the `sentence-transformers>=6.3.0` dependency in `pyproject.toml` — was **removed by explicit DEV decision on 2026-12-16**, completing the scope removal recorded in §3.5. The repository now contains no embedding code, no embedding dependency and no vector-store code. Reintroducing any of it requires a new explicit DEV decision.

**[FACT — historical record]** `doc/research/moka-model-input-adapter-research.md` remains as closed historical research. It is not a dependency, backlog entry, phase or design input.

---

## 14. MCP interface

**[Confirmed]** The MCP server exposes Moka application services without duplicating business rules and invokes the same Services/Runtime as the CLI. Use the official MCP Python SDK.

**[Confirmed]** MCP connection information is used for best-effort harness identification. Client identity is never a security credential.

**[Confirmed]** The user must not manually select the harness on every MCP operation. Unidentified clients receive a safe fallback.

### 14.1 Initial tool candidates

| Tool | Responsibility |
|---|---|
| get_project_summary | Retrieve project summary |
| search_tasks | Search relevant tasks |
| get_task | Retrieve a complete task |
| get_ready_tasks | List available tasks |
| create_task | Register a task |
| update_task | Update a task |
| claim_task | Claim a task |
| release_task | Release a claim |
| complete_task | Complete a task |
| get_task_dependencies | Retrieve dependencies |

**[Proposed]** The tool set above is an initial candidate list. **[Open]** Exact MCP tool schemas (inputs, outputs, errors) are undecided (OD-14).

---

## 15. CLI interface

**[Confirmed]** The CLI is the primary human interface and must work without generative AI and without a daemon.

### 15.1 Initial command groups

    moka
    ├── project
    │   ├── add
    │   ├── list
    │   ├── show
    │   └── remove
    ├── task
    │   ├── add
    │   ├── create
    │   ├── list
    │   ├── show
    │   ├── search
    │   ├── update
    │   ├── claim
    │   ├── release
    │   └── complete
    └── index
        ├── status
        └── rebuild

**[Proposed]** The structure above is the initial candidate command surface. **[Open]** Final syntax and command details are subject to refinement (OD-17/OD-19).

### 15.2 Creation forms

**[Confirmed]**

    moka task add "Implement authentication"           # quick capture
    moka task create --title "Authentication" \
                     --priority HIGH --category BACKEND # structured

Incremental enrichment is performed by updating an initially incomplete task.

**[UNKNOWN]** HIGH and BACKEND above are illustrative values; the allowed priority/category catalog is project-configured and not yet specified.

### 15.3 Index operations

**[Confirmed]** Manual operations exist in the spirit of moka index status, moka index rebuild, and moka index rebuild --project <project-id>. No automatic background reconstruction.

---

## 16. Concurrency and task reservation

### 16.1 Reservation model

**[Confirmed]**

- Exclusive reservation by default; one primary executor per task.
- Explicit collaboration when requested, recording each participating actor individually.
- Claim, release, lease expiration, recovery of expired claims, conflict detection.

**[Open]** Exact lease duration/policy (OD-13).

### 16.2 Concurrency safety

**[Confirmed]** Prevent lost updates under concurrent modification. Atomic JSON replacement and a suitable locking mechanism must be evaluated. Concurrent file modification must never be assumed safe.

**[Open]** File-locking implementation (OD-12); safe simultaneous CLI+MCP access model (OD-11).

### 16.3 Conflict outcomes

**[Confirmed]** A conflicting claim or a stale-update attempt produces an explicit conflict error and must not silently succeed or overwrite.

---

## 17. Failure handling

**[Confirmed]** The system must explicitly and actionably handle:

| Failure | Required behavior |
|---|---|
| Invalid JSON | Reject with explicit error; never silently discard the original document. |
| Invalid task schema | Reject before persistence. |
| Missing project configuration | Explicit, actionable error. |
| Duplicate UUIDs | Detect and report; prevent duplication. |
| Missing dependencies | Explicit reference error. |
| Circular task dependencies | Detect and reject. |
| Invalid status transitions | Reject per project configuration. |
| Failed task writes | Report; preserve prior state. |
| Concurrent modifications | Detect conflict; prevent lost update. |
| Expired claims | Recoverable via lease expiry. |
| Failed index update | Preserve JSON; report degraded index state. |
| Invalid index record (schema/version/fields) | Reject before the derived index is written. |
| Index storage unavailable | Preserve JSON; report degraded indexing. |
| Interrupted index update | Stale/failed state detectable; manual rebuild recovers it. |
| Index inconsistency | Detectable and recoverable via manual rebuild. |

**[Confirmed]** Errors are explicit and actionable. Never silently discard original task documents. Never treat a successful JSON write as proof that the derived index update also succeeded.


---

## 18. Data integrity

**[Confirmed]** Invariants:

1. **I-1 — JSON authority.** Authoritative task data exists only in JSON documents; derived indexes are never authoritative.
2. **I-2 — Persistence-first.** A persisted task survives any derived-index failure.
3. **I-3 — Stable identity.** Task UUIDs are stable across updates.
4. **I-4 — Hash integrity.** content_hash (SHA-256) reflects authoritative content and drives change detection.
5. **I-5 — Validated persistence.** Documents are validated against the schema before write.
6. **I-6 — Atomic writes.** Partial writes must not leave a corrupt authoritative document.
7. **I-7 — Reconstructible indexes.** Deleting derived indexes must not lose authoritative task information; rebuild restores them.
8. **I-8 — No duplication.** A task is not duplicated across storage locations.
9. **I-9 — Schema version present.** Documents carry a schema version.
10. **I-10 — No silent degradation.** Indexing failures are recorded and reported.

**[Open]** Index consistency/recovery metadata (OD-18) and the derived-index format (OD-03) must be designed to satisfy I-7 and I-10.

---

## 19. Testing strategy

### 19.1 Test categories

**[Confirmed]** Separate categories:

**Unit tests** — domain models, task validation, status transitions, dependency rules, hash computation, textual matching and filter composition, configuration validation.

**Integration tests** — JSON persistence, atomic writes, derived-index updates (metadata and textual), index consistency and recovery, MCP integration.

**End-to-end tests** — project discovery, CLI workflows, MCP workflows, task assignment, task claiming, search, manual index reconstruction.

### 19.2 Mandatory scenarios

**[Confirmed]**

1. Create a task without AI.
2. Create a structured task.
3. Update a task incrementally.
4. Update searchable content and verify that an immediate textual-index update is attempted; if it fails, the record is marked stale/degraded for manual recovery.
5. Update metadata without recomputing the textual representation.
6. Search textually.
7. Filter by metadata.
8. Combine textual terms with filters.
9. Fail the derived-index update while preserving JSON.
10. Recover the index manually.
11. Prevent duplicate task claims.
12. Recover expired claims.
13. Discover projects automatically.
14. Verify that a task remains readable with all derived indexes deleted.

### 19.3 Tooling

**[Proposed]** pytest is a candidate test framework; Ruff and Pyright are candidate lint/type tools. **[Open]** Final tooling adoption is a candidate decision (OD-24). **[FACT]** The repository now contains a `tests/` directory with unittest-style modules (2026-12-11), but `pyproject.toml` still configures no test/lint/type tooling (§23.1 note, INC-05/INC-06 are historical authoring findings).

---

## 20. Development phases

**[Confirmed]** Implementation proceeds in controlled phases; not everything is implemented in one change.

| Phase | Deliverables |
|---|---|
| **1 — Foundation** | Initialize Python project; configure uv; create architectural directories; establish logging/error handling; define bootstrap and runtime initialization; define project discovery; create configuration contracts. |
| **2 — Domain and Persistence** | Task and Project models; status/priority handling; JSON storage; atomic persistence; basic event history; task validation. |
| **3 — Task Management** | Quick capture; structured creation; incremental updates; subtasks; dependencies; project workflows; assignment and reservation. |
| **4 — Indexing Foundation** | Indexing contracts; metadata/textual index format; content hashing; indexing state; manual reconstruction; consistency validation. |
| **6 — Textual Retrieval** | Study BM25; compare textual indexing approaches; select with explicit architectural approval; implement independent textual search; test retrieval quality. |
| **8 — CLI and MCP** | Complete CLI commands; MCP server and tools; harness identification; task reservation and retrieval integration; validate OpenCode and Codex compatibility. |

**[Superseded — 2026-12-11]** The former **Phase 5 (Semantic Retrieval)** and **Phase 7 (Hybrid and Adaptive Search)** were removed with the vector direction (§3.5). They are listed here — and nowhere renumbered — so the removal is traceable. Phase numbers 5 and 7 are intentionally not reused.

**[Confirmed]** Core persistence must precede advanced retrieval; the exact order may otherwise be adjusted for dependencies.

**[Confirmed]** Phase 3 assignment work is gated on the Actor/Execution Reference schema (§5.3) being defined; this is a planning precondition, not a new requirement.

---

## 21. Open architectural decisions

**[Open]** An open decision must remain open until the project owner explicitly approves it. No agent may silently convert a suggestion into a requirement. This list is the **union** of Master Specification §24 and Context Brief §17, deduplicated.

| ID | Decision | Current state | Blocks / affects |
|---|---|---|---|
| **OD-01** | UUID version | Open | Task schema (§5.1), Phase 2 |
| **OD-02** | Complete Project JSON schema | Open | Phase 1–2 |
| **OD-03** | Exact task metadata index representation | Open | Phase 4 |
| **OD-04** | Lexical retrieval algorithm | Open | Phase 6 |
| **OD-05** | Whether BM25 is the appropriate lexical mechanism | Candidate, not approved | Phase 6 |
| **OD-06** | Qdrant local embedded execution vs. local server | **Closed — removed from scope (2026-12-11)**; no Qdrant | — |
| **OD-07** | Final embedding model and version | **Closed — removed from scope (2026-12-11)** | — |
| **OD-08** | Vector score normalization and aggregation / calibration | **Closed — removed from scope (2026-12-11)** | — |
| **OD-09** | Handling of missing searchable fields in textual/metadata ordering | Open | Phase 6 |
| **OD-10** | Workspace registry (location + schema) | Open | Phase 1/3 |
| **OD-11** | Safe data-access model when CLI and MCP operate simultaneously | Open | Phase 4/8 |
| **OD-12** | File locking and concurrent task updates | Open | Phase 2 |
| **OD-13** | Lease expiration policy / duration | Open | Phase 3 |
| **OD-14** | Exact MCP tool contracts (schemas) | Open | Phase 8 |
| **OD-15** | CLI framework (Typer candidate) | Candidate | Phase 1/8 |
| **OD-16** | Data validation framework (Pydantic candidate) | Candidate | Phase 1/2 |
| **OD-17** | Project-level configuration schema | Open | Phase 1–3 |
| **OD-18** | Index consistency and recovery metadata | Open | Phase 4 |
| **OD-19** | Exact CLI command details / final syntax | Open | Phase 8 |
| **OD-20** | Whether .moka/ is tracked by Git | External to Moka (owner decision) | Governance |
| **OD-21** | Exact workflow schema (states + transition policy format) | Open | Phase 3 |
| **OD-22** | Organizational groups (brief §6.1) vs. absent from task schema | Open (ambiguity, AMB-01) | Phase 2/3 |
| **OD-23** | Whether textual search uses a vector store or a separate local implementation | **Closed — implementation is local, without Qdrant (2026-12-11)**; no retrieval algorithm is chosen here (OD-04/05 remain open) | Phase 6 |
| **OD-24** | Test/lint/type tooling adoption (pytest/Ruff/Pyright) | Candidate | Phase 1 |
| **OD-25** | Whether to support optional model-input/vector adapters (retrieval embedding → generative model input), and where their contract and implementation belong. | **Closed — out of scope by DEV decision 2026-12-11.** Not "open", not "future implementation". | Nothing; the initiative is retired |

### 21.1 Category and tag catalogs

**[Confirmed]** The requirement that categories and tags are project-configurable without source-code modification is settled (FR-T7). **[Open]** The concrete catalog representation inside project configuration is part of OD-17.

### 21.2 Details not yet specified (gaps, not decisions)

The following are unspecified, tracked here as **[UNKNOWN]** to avoid silent assumption. They are not approved decisions and require DEV input or later design:

- Allowed priority values (§5.1).
- Actor Reference / Execution Reference serialization (§5.3).
- Event record schema (§5.4).
- Logging facility and log format (Phase 1 mentions logging, without a specification).
- Any project discovery filename detail beyond the agreed project.json.

### 21.3 Decision authority

**[Confirmed]** Architectural choices, public contracts, persistence, security and compatibility decisions belong to the DEV. A proposal in this document remains a proposal until explicitly accepted.


---

## 22. Acceptance criteria

Each criterion below is verifiable by inspection, test or behavioral observation, and is derived **only** from confirmed requirements. Criteria do not assume any open decision is resolved; where an open decision affects a detail, the criterion is phrased at the level the confirmed requirement fixes.

### 22.1 Persistence and data integrity

- **AC-01** (FR-T5, §10.1, I-1) Creating a task produces one independent JSON document at .moka/tasks/<uuid>.json, and no authoritative task data exists only in a derived index.
- **AC-02** (§5.1) A persisted task document contains the confirmed schema fields and **does not** contain an Acceptance Criteria field.
- **AC-03** (§10.2, I-4, I-9) Modifying a task recomputes content_hash (SHA-256) and updates updated_at; the document carries a schema version.
- **AC-04** (§10.2, I-6) An interrupted or failed write does not leave a partially written authoritative task document (atomic-write test).
- **AC-05** (I-7) Deleting all derived indexes and rebuilding restores search results without any loss of authoritative task data.
- **AC-06** (§18, I-8) No operation creates a second authoritative copy of the same task UUID.

### 22.2 Task management and lifecycle

- **AC-07** (FR-T3, FR-T4) A task can be created through quick capture using only a title, with no network access and no LLM call.
- **AC-08** (FR-T3) A task can be created with explicit fields, and an initially incomplete task can be enriched later.
- **AC-09** (FR-T1, FR-T2) A task exists and is usable with no parent, no subtask and no dependency; subtasks and dependencies are accepted when supplied.
- **AC-10** (FR-L2) When project configuration declares transition rules, an invalid transition is rejected with an explicit error and a valid transition succeeds.
- **AC-11** (FR-L4, FR-L5) Lifecycle actions append JSONL events for creation, status change, assignment change, claim, release, completion and cancellation; no conversation transcript is written.
- **AC-12** (FR-T7) Adding a new allowed category or tag value through project configuration takes effect without modifying Python source code.
- **AC-13** (§17) A circular dependency and a missing dependency are each rejected with an explicit, distinguishable error.

### 22.3 Assignment and concurrency

- **AC-14** (FR-R1, §16.3) Two concurrent claim attempts on the same unclaimed task result in exactly one success and one explicit conflict error.
- **AC-15** (FR-R3) A claim with an expired lease can be recovered by another executor, and the expired claim no longer blocks the task.
- **AC-16** (FR-R4, §16.2) Concurrent updates to the same task do not silently lose either update; the loser receives an explicit conflict outcome.
- **AC-17** (FR-A3) A task can carry an assignee while claimed_by is empty.
- **AC-18** (FR-A4, FR-A5) An MCP operation from a client that reports its name/version records that harness without asking the user, while an unidentified client is handled by a fallback and neither is treated as authenticated identity.

### 22.4 Indexing and search

- **AC-19** (§11.3, I-2) With the derived-index update forced to fail, the task JSON remains persisted and readable, and the failure is reported as degraded index state. *(Reformulated from the former embedding/Qdrant criterion on 2026-12-11; the behavior is the same invariant without a vector store.)*
- **AC-20** (§11.4) A metadata-only change (e.g., status, priority, category, tags, assignment) updates the metadata index entry without recomputing the textual representation, while a change to title, description or requirements triggers an immediate textual-index update attempt; a failed attempt leaves a detectable stale/degraded state.
- **AC-21** (§12.1, §11.5) A project-scoped search never returns a task belonging to a different project.
- **AC-22** **[Superseded]** Formerly: "ordinary CLI and MCP responses never include raw embedding arrays." With embeddings removed (§3.5) the criterion is replaced by AC-36.
- **AC-23** (FR-S7) moka index status reports indexing state (including failures) and moka index rebuild reconstructs derived indexes on demand; no automatic background rebuild occurs.
- **AC-24** **[Superseded]** Formerly: "semantic results can be returned from named-vector retrieval with the confirmed initial field weights." Vector retrieval was removed (§3.5); the result-presentation part is preserved as AC-36.
- **AC-25** **[Superseded]** Formerly: "lexical and semantic search are each usable independently of the other." There is a single textual mechanism now; the replacement is AC-35.

### 22.5 Interfaces

- **AC-26** (FR-I3) A create/claim/complete operation performed through MCP produces the same persisted effect as the equivalent CLI operation, because both invoke the same Services/Runtime.
- **AC-27** (FR-I2) Every CLI command completes and exits without a daemon, and none requires generative AI.
- **AC-28** (§7.3) Running a Moka command inside a project subtree discovers the nearest ancestor .moka/; a registered project can be resolved from outside its repository.
- **AC-29** (§7.4) Moka performs no Git operations: execution succeeds with no Git binary available and with no Git metadata present.

### 22.6 Engineering and licensing

- **AC-30** (§3.3, §10.2) The initial dependency tree contains no relational SQL driver and no FTS5 requirement.
- **AC-31** (Master §25; §3.4, §22.6) The repository contains the complete official GPL-3.0 text and declares GPL-3.0-or-later; source files use the agreed SPDX notice.
- **AC-32** (§17) Every handled failure in the §17 table yields an explicit, actionable message; no original task document is silently discarded and no JSON write is reported as proof of successful indexing.

### 22.7 Criteria introduced by the 2026-12-11 revision

The criteria below replace the removed vector criteria. They introduce no new mechanism.

- **AC-33** (§11.2, §17) A derived-index record with an incompatible index schema/version or invalid field types is rejected before it is written, with an explicit error; the task JSON is unaffected.
- **AC-34** (§11.4) Changing title, description or requirements changes the task's content hash and triggers an immediate textual-index update attempt; a metadata-only change does not recompute the textual representation. If the update fails, the stale/degraded record is refreshed only by an explicit manual rebuild.
- **AC-35** (FR-S1, FR-S6) Textual matching and metadata filters are each usable alone and can be combined in one query by explicit deterministic rules, with no LLM call and no vector store.
- **AC-36** (§12.5) MCP returns summarized results by default while the complete document is retrievable separately; CLI supports summarized and full modes; ordinary responses expose task identifiers and metadata, never internal index structures.


---

## 23. Repository state and inconsistencies

This section documents what the repository **actually** contains and every divergence from the specification/brief. Per the brief (§1.2), existing code is **not** reorganized or fixed by this task; mismatches are recorded only.

### 23.1 Verified environment facts (FACT)

| Fact | Evidence |
|---|---|
| Repository root is a Git repository on branch main, cloned from github.com:QuittoGames/Moka.git. | .git/HEAD = ref: refs/heads/main; .git/logs/HEAD shows a single clone entry (2bba920…, author QuittoGames). |
| Python source lives under src/moka/. | src/moka/**. |
| Existing source is a domain skeleton only: Project dataclass + Tags/Categorys enums + main() stub. | src/moka/apps/domain/Models/Project.py, src/moka/apps/domain/Enums/Tags.py, src/moka/apps/domain/Enums/Categorys.py, src/moka/__init__.py. |
| Project is a dataclass with fields name (str), path (Path), categorys (List[str]). | Project.py lines 5-9. |
| Tags enum has DOCKER = "Docker" and PERFORMACE = "Performace". | Tags.py lines 4-6. |
| Categorys enum has BUG, FEATURE, FOR_DEV, FOR_AGENT. | Categorys.py lines 4-8. |
| The moka console script maps to moka:main. | pyproject.toml lines 12-13. |
| pyproject.toml description is the placeholder "Add your description here". | pyproject.toml line 4. |
| pyproject.toml has no license field, no classifiers and no project URLs. | pyproject.toml (whole file, 17 lines). |
| requires-python is ">=3.14" and .python-version is 3.14. | pyproject.toml line 9; .python-version line 1. |
| pyproject.toml has no dev tooling configuration (no pytest/Ruff/Pyright). | pyproject.toml (whole file). |
| uv.lock does not exist, despite the spec requiring it. | Repo-wide glob (hidden included) lists no uv.lock. |
| LICENSE contains the complete GNU GPL v3 text. | LICENSE line 621: END OF TERMS AND CONDITIONS; header lines 1-4. |
| README.md is a one-line stub. | README.md line 1. |
| doc/ contains exactly one file: arquiteture.drawio. | Directory listing of doc/. |
| No tests/ directory exists. | Repo-wide glob. |
| No .agents/ directory or operational state exists. | Repo-wide hidden glob. |
| No documentation other than doc/arquiteture.drawio. | Repo-wide glob. |
| .gitignore covers Python build artifacts and .venv only. | .gitignore lines 1-10. |
| doc/arquiteture.drawio could not be read as text (reported 0 lines; no XML/mxfile markers matched). | read and grep against the file. |

**[FACT — repository state 2026-12-11, outside this authoring snapshot]** The repository has since moved to branch `dev`; `uv.lock` now exists; the package under `src/moka/` contains `domain/`, `config/`, `runtime/`, `services/`, `core/`, `infra/`; `.agents/` (`TODO.md`, `state.json`, `specs/`) exists; and `tests/` now contains unittest modules (`test_runtime.py`, `test_registry_service.py`, `test_project.py`, `test_config.py`; the pre-existing `TestEmblading.py` was removed with the vector scope on 2026-12-16), though no test/lint tooling is configured in `pyproject.toml`. These are recorded only for consistency with the current tree; they change no requirement in this document.

**[FACT — 2026-12-16, outside active scope]** On 2026-12-11 the repository still contained `src/moka/infra/embeddings/EmbeddingService.py` (an incomplete Sentence Transformers prototype that imports `sentence_transformers`) and `pyproject.toml` declared `"sentence-transformers>=6.3.0"` under `dependencies`. Both were **removed by explicit DEV decision on 2026-12-16** (§13). They are **not** part of the active architecture (§3.5) and no longer exist in the repository.

### 23.2 Inconsistencies between repository and specification

| ID | Inconsistency | Evidence | Status / handling |
|---|---|---|---|
| **INC-01** | Existing layout is src/moka/apps/domain/{Models,Enums} but the intended layer structure is src/moka/{Ports,Services,Domain,Infrastructure,Runtime,Config} (Master §4.2). | src/moka/apps/domain/** vs. §9.2. | **Documented, not fixed.** The brief forbids reorganizing existing code during specification authoring. Resolve during Phase 1 with DEV approval. |
| **INC-02** | Tags and Categorys are hardcoded Python enums, contradicting FR-T7 / Master §7.4 (categories/tags must be project-configurable without source-code changes). | Tags.py, Categorys.py vs. §4.2 FR-T7. | **Documented.** Hardcoded enums conflict with the confirmed requirement. Migration to project-configurable catalogs (OD-17) is required before Phase 3. |
| **INC-03** | Enum identifiers are misspelled: Categorys (should be Categories) and PERFORMACE (should be PERFORMANCE). | Categorys.py line 4; Tags.py line 5. | **Documented as an existing-code fact.** Do not silently rename; renaming needs authorization and must not break consumers. |
| **INC-04** | Project model uses categorys: List[str] — a plural category list — conflicting with the single-category-per-task concept and with the still-open project schema (OD-02). | Project.py line 9 vs. §5.1/§5.2. | **Documented.** Treat as a provisional/legacy model, not the authoritative schema. |
| **INC-05** | README.md is a one-line stub and does not describe the project. | README.md line 1. | **Documented.** Not a functional requirement failure, but the public README is far below the documented product. |
| **INC-06** | No tests/ directory and no configured test/lint/type tooling, although §19 requires test categories and Phase 1 mentions tooling. | Repo-wide glob; pyproject.toml. | **Documented.** Tests and tooling are pending; tooling choice is OD-24. |
| **INC-07** | Brief §18.2 suggests docs/GENERAL_SPECIFICATION.md, but the repository's established documentation directory is doc/. | Brief §18.2 vs. doc/. | **Resolved by following the brief's own rule**: use doc/GENERAL_SPECIFICATION.md. |
| **INC-08** | pyproject.toml omits a license field, although LICENSE is GPL-3.0 and §25 requires GPL-3.0-or-later. | pyproject.toml (no license key) vs. §25. | **Documented.** License file itself is correct; packaging metadata needs the SPDX license before publication. |
| **INC-09** | pyproject.toml description is the generator placeholder. | pyproject.toml line 4. | **Documented.** Packaging metadata is unpolished; not a functional requirement. |
| **INC-10** | uv.lock is missing, although Master §3.1 requires maintaining it. | Repo glob. | **Documented.** To be generated when dependencies are first added (Phase 1). |
| **INC-11** | doc/arquiteture.drawio exists but is a 0-byte empty file — the architecture diagram has no content. | `file` reports "empty"; `ls -la` shows 0 bytes (verified during post-write validation). | **FACT (resolved from UNKNOWN).** The architecture diagram is missing; regenerating it belongs to a documentation task. Do not treat it as authoritative architecture evidence. |
| **INC-12** | requires-python ">=3.14" was flagged as a possible conflict with future torch / sentence-transformers / Qdrant-client compatibility. | pyproject.toml line 9, .python-version line 1 vs. the former Phase 5 needs. | **Closed by scope removal (2026-12-11); repository cleanup completed (2026-12-16).** The embedding/vector dependency line was removed from active scope (§3.5), and the `sentence-transformers` dependency together with its prototype code was removed from the repository on 2026-12-16. No embedding/vector dependency remains, so no compatibility requirement exists. |

### 23.3 Spec-internal ambiguity (not a repo inconsistency)

| ID | Ambiguity | Handling |
|---|---|---|
| **AMB-01** | Context Brief §6.1 lists **Groups** as a supported relationship (optional organizational groupings, without necessarily creating execution dependencies), but the Master Specification §7.4 task schema has no group field and §7.1 mentions only subtasks and dependencies. | **Open (OD-22).** Do not add a group field on the basis of the brief alone. The DEV must confirm whether groups are in scope and how they are modeled. |
| **AMB-02** | get_ready_tasks is named but its definition (status = READY? dependency-satisfied? unclaimed?) is unspecified. | **UNKNOWN.** Definition must be fixed with the MCP tool schema (OD-14). |
| **AMB-03** | A search relevance score was described as returned by MCP, but score scale/calibration was Open (OD-08). | **Resolved by the 2026-12-11 revision.** OD-08 is closed with the vector direction; no relevance-score scale is required. Result presentation exposes task identifiers and metadata (AC-36, §12.5), and internal scoring structures are never exposed. |

### 23.4 What was not verified

- **UNKNOWN** — Whether the working tree was clean at authoring time: git status could not be executed (shell execution was unavailable). .git/logs/HEAD shows only the initial clone.
- ~~**UNKNOWN** — Compatibility of Python 3.14 with torch / sentence-transformers / qdrant-client (see INC-12).~~ **Closed 2026-12-11** — no embedding/vector dependency is in active scope.

Note: the doc/arquiteture.drawio UNKNOWN was resolved during post-write validation — the file is 0 bytes (see INC-11).

---

## 24. Traceability appendix

| Source section | Mirrored in this document |
|---|---|
| Master §2 (identity, principles, non-goals) | §1, §2.3, §3 |
| Master §3 (stack, uv, Rust) | §1.2, §9.5 |
| Master §4 (architecture, layers, dependencies) | §9 |
| Master §5 (runtime) | §8 |
| Master §6 (project management, workspace, discovery) | §7 |
| Master §7 (task management, schema, categories/tags) | §4.2, §5, §6 |
| Master §8 (assignment, MCP identity) | §4.3, §14 |
| Master §9 (reservation, lease, concurrency) | §16 |
| Master §10 (history/events) | §4.5 |
| Master §11 (persistence) | §10 |
| Master §12 (ingestion, consistency, atomicity) | §11 — vector ingestion removed 2026-12-11; consistency and atomicity preserved |
| Master §13 (Qdrant, points, filtering, execution mode) | **[Superseded 2026-12-11]** removed from scope; project/metadata filtering preserved in §11.5, §12 |
| Master §14 (embedding engine, weights) | **[Superseded 2026-12-11]** §13 is closed; no active equivalent |
| Master §15 (search) | §12 |
| Master §16 (indexing behavior, manual recovery) | §11.4, §15.3 |
| Master §17 (result presentation) | §12.5 |
| Master §18 (MCP) | §14 |
| Master §19 (CLI) | §15 |
| Master §20 (failure handling) | §17 |
| Master §21 (testing) | §19 |
| Master §22 (roadmap) | §20 |
| Master §23 (engineering rules) | §3.3, §18, §22.6 |
| Master §24 + Brief §17 (open decisions) | §21 |
| Master §25 (license) | §22.6 |
| Brief §2-4 (motivation, philosophy) | §2 |
| Brief §6.1 (task relationships, incl. groups) | §4.2, §23.3 AMB-01 |
| Brief §15 (architectural preferences) | §9 |
| Brief §18 (expected output structure) | Entire document |
| Brief §18.2 (delivery rules) | Document header, §23.2 INC-07 |

> **Note on superseded rows (2026-12-11).** Rows marked superseded record where a Master section *was* mirrored. They do not assert that the content remains a requirement.

---

## 25. Document status

- **Status:** Consolidated specification v1.3 (updated 2026-12-16). Draft for DEV review; v1.2 was the 2026-12-11 state, v1.1 the 2026-12-10 state.
- **Relocation (2026-12-10):** Moved from `doc/GENERAL_SPECIFICATION.md` to `.agents/specs/GENERAL_SPECIFICATION.md` by explicit DEV decision, which makes `.agents/specs/` the central, authoritative specifications location. The document body was preserved on relocation (see the metadata row and relocation note at the top).
- **Revision note (2026-12-10, historical):** Added §13.4 to distinguish Moka retrieval embeddings from optional downstream model-input adapters, and added OD-25. That content is now closed (§13, OD-25).
- **Revision 5 (2026-12-11):** Applied the DEV decision that removed Sentence Transformers, embedding services/providers, Qdrant/VectorStore, named vectors, vector ingestion, field embeddings and weights, model-input adapters, semantic/hybrid retrieval and vector index synchronization from active scope. Consequences: §3.5 records what was removed and what was preserved; §11 was repurposed as derived index maintenance and validation (vector ingestion removed); §12 describes deterministic textual retrieval plus metadata filters, with the algorithm still open; §13 is a closed/superseded section; phases 5 and 7 were removed without renumbering; OD-06/07/08/23/25 were closed; AC-19/AC-20 were reformulated and AC-22/AC-24/AC-25 superseded, with AC-33–AC-36 added; INC-12 was closed. The operation semantics that accompany this revision live in `.agents/specs/moka-architecture.md` (§13.5, §15).
- **Revision 6 (2026-12-16):** Completed the vector scope removal at repository level under explicit DEV decision: deleted `src/moka/infra/embeddings/EmbeddingService.py`, deleted `tests/TestEmblading.py`, removed `sentence-transformers` from `pyproject.toml` and regenerated `uv.lock` (76 transitive packages removed, including torch/transformers). Updated §13, §23.1, §23.2 (INC-12) and this status section accordingly. Validation after removal: default `python -m unittest discover -s tests` runs 31 tests, OK. No other source file, test, specification or dependency was changed.
- **Scope of Revision 5 (2026-12-11):** specification and repository analysis only. No source code, `pyproject.toml`, `README.md`, `.agents/TODO.md`, `.agents/state.json` or `doc/arquiteture.drawio` was modified by that documentation update. Revision 6 is the single authorized exception, limited to the vector artifacts listed above.
- **Authority:** This document is a specification artifact. It does not itself approve any **[Open]** or **[Proposed]** item. Architectural and public-contract decisions remain with the DEV.
- **Next step:** continue the active roadmap for Phases 1–4 and Phase 6 (textual retrieval) through the normal implementation workflow; the textual algorithm/index representation remain open (OD-03, OD-04, OD-05, OD-18). No embedding, vector or adapter work exists in the roadmap or is planned.
