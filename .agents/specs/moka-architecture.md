# MOKA — ARCHITECTURE IMPLEMENTATION CONTRACT

| | |
|---|---|
| **Document type** | Implementation-contract specification (architecture) |
| **Project** | Moka |
| **Status** | **Draft for DEV review** |
| **Date** | 2026-12-05 (rev. 3); 2026-12-10 (rev. 4) |
| **Revision** | rev. 3 — §13 re-baselines repository facts and replaces stale §6/§7 assessments; records the DEV-accepted Core/Operation/Action/Runtime/Scheduler direction and additional unresolved questions. C1–C11 and Q1–Q10 are preserved. **rev. 4 (2026-12-10)** appends §14 (retrieval embeddings vs model-input embeddings; Q18 added) without changing C1–C11 or Q1–Q17. |
| **Repository revision at authoring** | branch `dev`, HEAD `8c144e6`; local `dev` is in sync with `origin/dev` at `8c144e612dd6ec7d6c37ed5d34250afc88e3c3dd63874f02e62b1d1afc4074b1`. This supersedes the `main` / `eee080f` / `fc1de50` baseline in rev. 2. |
| **Toolchain at authoring** | Python 3.14.7, uv 0.12.8 |
| **Complements** | `.agents/specs/GENERAL_SPECIFICATION.md` (product specification, v1.0 draft) |
| **Supersedes** | Specific points enumerated in §8; §13 supersedes the stale repository facts and compliance assessment in §6/§7 |
| **Document location rationale** | Agent-facing specification artifact, therefore `.agents/specs/` (AGENTS.md → `.agents/specs/`); all Moka specifications are centralized there per the DEV's 2026-12-10 decision (see the relocation note in `.agents/specs/GENERAL_SPECIFICATION.md`) |

---

## 1. Metadata

### 1.1 Authority statement

**[DECISION]** This document **records** architectural decisions that the project owner has already approved. It does not approve anything itself.

**[DECISION]** The owner-approved decisions reproduced in §4 (C1–C11) and the conceptual framing in §3 are authoritative inputs. This specification must not weaken them, extend them, or convert them into proposals.

**[DECISION]** Everything this document adds — structural consequences, compliance assessments, gap classifications, supersession records and acceptance criteria — is derived analysis. Where the analysis and an approved decision disagree, the decision prevails and the analysis is a defect in this document.

**[DECISION]** Open questions recorded in §9 remain open. Recording an open question here does not resolve it, and no acceptance criterion in §10 assumes any open question has been answered.

**[FACT]** Architectural decisions, public contracts, persistence, security and compatibility remain the DEV's authority (`RULES.md` → *Architecture*; `.agents/specs/GENERAL_SPECIFICATION.md` §21.3).

### 1.2 Evidence classification legend

Every non-trivial statement in this document carries exactly one label:

| Label | Meaning |
|---|---|
| **FACT** | Verified by direct inspection of the repository at authoring time, or by an executed command whose output is cited. |
| **INFERENCE** | Conclusion derived from verified facts. Never to be read as an observed behavior. |
| **PROPOSAL** | An unapproved candidate. Appears in this document only where an open question is being described, never as a requirement. |
| **DECISION** | An approved choice, with the approving source identified. |
| **UNKNOWN** | Not verified, not specified, or not decidable from the repository. |

**Gap classification vocabulary** (used only in §7, as required by the authoring brief; kept in Portuguese as identifiers):

| Label | Meaning in this document |
|---|---|
| `Estruturalmente compatível` | Current code neither contradicts the decision nor must be undone; the place where the responsibility belongs exists and is correctly named/positioned. Behavior may be absent. |
| `Parcialmente compatível` | Part of the decision is satisfied (typically placement or a data field); the remainder is absent or requires change. |
| `Ausente` | Neither the structure nor the behavior exists. Nothing to undo, nothing to build on. |
| `Ambíguo` | The decision cannot be evaluated against the current code without a question that is itself open (§9). |
| `Conflitante` | Current code contradicts the decision and must change before the decision can be honored. |

### 1.3 Sources

| Source | Kind | Used for |
|---|---|---|
| Owner-approved decisions C1–C11 (authoring brief §A) | DECISION | §4, §10 |
| Conceptual context (authoring brief §B) | DECISION-level framing | §3, §5.3 |
| Reference structure (authoring brief §C) | Organizational reference, explicitly *not* an order to create everything | §5 |
| Observed repository state (authoring brief §D) | Claimed FACT — **independently re-verified and partially corrected**, see §6.6 | §6, §7 |
| `pyproject.toml` | FACT | §6.1 |
| `src/moka/**` (8 modules at HEAD; 11 `.py` files in the working tree at the snapshot) | FACT | §6.2–§6.4 |
| `.agents/specs/GENERAL_SPECIFICATION.md` §9.2, §21, §23, §25 | FACT (as a document), source of supersessions | §8 |
| `.agents/TODO.md` | FACT (as a document), source of conflicts | §8.2 |
| `.agents/state.json` | FACT (as a document) | §6.1, §8.2 |
| Executed commands listed in §6.4 | FACT | §6.4 |

---
## 2. Purpose and scope

### 2.1 What this document is

**[DECISION]** This is the canonical **implementation-contract specification** for Moka's approved architecture.

**[DECISION]** It exists so that an implementing agent can work from one document that states (a) the approved architectural decisions, (b) the structural consequences of those decisions, (c) the verified state of the code today, (d) the exact gaps between the two, and (e) what "conformant" means — without re-deriving any of it.

**[DECISION]** It is durable: it is meant to be read repeatedly across sessions and to be updated when an approved decision changes, not to be regenerated per task.

### 2.2 What this document is not

**[DECISION]** This document is **not**:

- an implementation plan or a task list (decomposition belongs to `.agents/TODO.md` / the task scheduler);
- an approval mechanism (see §1.1);
- a replacement for `.agents/specs/GENERAL_SPECIFICATION.md` (product requirements, domain schema, lifecycle, search behavior, failure handling, testing strategy);
- a license to create the classes, modules or packages it describes (§5.4, §11);
- a resolution of any open question (§9).

### 2.3 Relationship to `.agents/specs/GENERAL_SPECIFICATION.md`

**[FACT]** `.agents/specs/GENERAL_SPECIFICATION.md` is the product specification: what Moka is for, its requirements (FR-*), domain schema (§5), lifecycle (§6), persistence model (§10), search architecture (§12), interfaces (§14, §15), failure handling (§17), data integrity (§18), testing (§19), phases (§20), open decisions (§21) and acceptance criteria (§22). It is dated and reflects the repository as it was when written.

**[DECISION]** This document **complements** it and **supersedes** it only at the specific points listed in §8.

**[FACT]** The two documents were written against different repository revisions: `.agents/specs/GENERAL_SPECIFICATION.md` §23 describes `src/moka/apps/domain/` and states that no `.agents/` directory exists; neither is true at the revision of this document (§6.6, §8.3).

**[INFERENCE]** Where the two documents disagree on architecture, this document is the later record and the one derived from the owner-approved decisions; where they disagree on product requirements, `.agents/specs/GENERAL_SPECIFICATION.md` remains the source.

---

## 3. Conceptual model

### 3.1 What Moka is

**[DECISION]** Moka is a **state-management and context-retrieval system for development projects**: developers and AI agents share one source of truth without each consumer reading and parsing every document.

**[DECISION]** Moka is not owned by one AI tool. It is not primarily a code writer, an LLM orchestrator, or a Git client.

**[FACT]** This framing is consistent with `.agents/specs/GENERAL_SPECIFICATION.md` §1.1 (Moka manages tasks only; external harnesses execute the work) and §3.2 (explicit non-goals).

### 3.2 The three conceptual responsibilities

**[DECISION]** Moka carries three conceptual responsibilities:

1. **Project management** — discover, open, configure and administer projects.
2. **Knowledge management** — persist tasks as individual JSON files, and provide retrieval/search over them.
3. **Execution runtime** — provide a shared environment for consumers (CLI, MCP) to execute operations against that state.

**[INFERENCE]** These three responsibilities are conceptual, not a package map. They do not imply three top-level packages, three processes, or three deployable units; §5 maps them onto packages without forcing a one-to-one correspondence.

### 3.3 Persistence and retrieval intent

**[DECISION]** Tasks are persisted **individually as JSON**. This is fundamental and must not be replaced by a database as the source of truth.

**[DECISION]** Search exists so that the CLI and MCP retrieve only what is relevant, instead of loading everything.

**[DECISION]** The original vision includes lexical search, semantic/embedding search, hybrid retrieval, metadata filters, relevance ranking and future task-relationship exploration.

**[DECISION]** The motivating hypothesis — that better context selection reduces LLM token consumption and improves perceived latency and agent efficiency — is a **goal to investigate**, not a validated implementation. It must not be presented or implemented as an established result.

### 3.4 Consumer independence

**[DECISION]** CLI and MCP are **consumers of the same state and the same operations**. Neither implements its own task-management logic.

**[INFERENCE]** A direct structural consequence: any task-management logic found inside `adapters/cli/` or `adapters/mcp/` is a violation of this decision, regardless of how small it looks.

### 3.5 What this model does not authorize

**[DECISION]** The model does **not** authorize creating `ProjectContext`, `Runtime`, `GlobalConfig`, `ResolvedConfig` or any other named concept as a class. It is guidance for how responsibilities should be organized *if and when* they are implemented. §5.4 and §11 restate this as a hard rule.

---
## 4. Approved architectural decisions (C1–C11)

Each subsection reproduces the approved decision, derives its structural consequence, and records the compliance status of the code at authoring time. **All eleven are DECISION.** Compliance statuses are FACT/INFERENCE as labelled.

### 4.1 C1 — Coordination

**Decision.** Runtime coordinates the complete sequence of an operation. Services execute specialized, smaller operations. Runtime must be recognizable as the execution coordinator; Services stay organized by responsibility; coordination must not move into adapters; Runtime must not absorb all functional logic.

**Structural consequence (INFERENCE).** Exactly one component sequences an operation end-to-end (validate → persist → index attempt → report). That component lives in `runtime/`. Adapters translate a transport request into a call on Runtime and translate the result back; they contain no sequencing. Services expose bounded operations and never call each other in a chain that re-implements the sequence.

**Current compliance: `Parcialmente compatível`.**

- **FACT** `src/moka/runtime/Runtime.py:8-10` declares `@dataclass class Runtime` with a single field `config: Config = GlobalConfig.load()`. It has no methods and performs no coordination.
- **FACT** `src/moka/services/tasks/`, `src/moka/services/projects/` and `src/moka/services/search/` exist and are empty.
- **FACT** `src/moka/adapters/cli/` and `src/moka/adapters/mcp/` exist and are empty.
- **INFERENCE** The only satisfied part of C1 is placement: the coordinator's home exists at the correct path with the correct name. No coordination behavior exists, and no adapter exists that could absorb it.

### 4.2 C2 — Initialization

**Decision.** Runtime starts first; only afterwards does it discover the project and build its operational context. Global initialization must not depend on a pre-loaded `ProjectContext`. Runtime and `ProjectContext` are distinct concepts. Do not assume project discovery precedes Runtime initialization.

**Structural consequence (INFERENCE).** Runtime's constructor must be reachable without a project, without a project directory, and without project discovery having run. Project discovery is an operation Runtime performs (or delegates), not a precondition of its existence. `ProjectContext` — if it is ever implemented — is produced by Runtime after initialization.

**Current compliance: `Parcialmente compatível`.**

- **FACT** No `ProjectContext` type exists anywhere in `src/moka/`; therefore no violation of "global initialization must not depend on a pre-loaded ProjectContext" can exist yet.
- **FACT** `Runtime`'s `config` field default is evaluated in the class body, i.e. at module import time (`src/moka/runtime/Runtime.py:10`). `GlobalConfig.load()` (`src/moka/config/models/GlobalConfig.py:19-23`) raises `FileNotFoundError("Sentigs File Not Exits")` when `~/AppData/Roaming/Moka/setings.json` (Windows) or `~/.config/Moka/setings.json` is absent.
- **FACT** Consequently `import moka.runtime.Runtime` raises `FileNotFoundError: Sentigs File Not Exits` (§6.4). This defect predates the structural refactor and is unchanged by it.
- **INFERENCE** Import-time configuration I/O inverts C2's ordering: the module that is supposed to *start first* cannot be imported until ambient global state already exists. This is the primary obstacle to C2, and it is a defect in the code, not a gap in the decision.

### 4.3 C3 — Multi-project MCP

**Decision.** One MCP server serves multiple projects; each operation explicitly identifies its target project. Do not organize the architecture around one implicitly active project. Runtime must be compatible with resolving different project contexts. Global state and project-specific resources stay conceptually separate. Do not implement multi-project management if it does not exist yet.

**Structural consequence (INFERENCE).** No operation may read "the current project" from an implicit global. The target project is a parameter of the operation. Global state (user configuration, workspace registry) is not stored together with project-scoped resources (tasks, indexes, project configuration). Runtime must be able to hold or resolve more than one project context over its lifetime.

**Current compliance: `Ausente`.**

- **FACT** No MCP server exists (`src/moka/adapters/mcp/` is empty).
- **FACT** No operation surface exists that could carry or omit a project target.
- **FACT** `Runtime` holds exactly one `config: Config` field, typed against the global-config contract (`src/moka/runtime/Runtime.py:10`); no project-scoped state is held.
- **FACT** `Project` carries its own `localConfig: Config` (`src/moka/domain/models/Project.py:14`), i.e. project configuration is modeled as belonging to the project, which is consistent with "global state and project-specific resources stay conceptually separate".
- **INFERENCE** Nothing in the code contradicts C3; the decision is simply not yet exercised. Per C3's own closing instruction, multi-project management is not to be implemented at this stage.

### 4.4 C4 — Qdrant

**Decision.** Qdrant is the intended vector store. Its execution mode (embedded vs server) will be decided after a concurrent-access prototype. Do not choose in advance; do not create a dependency that blocks the experiment; preserve any existing implementation without anticipating a migration.

**Structural consequence (INFERENCE).** The vector-store integration must be written so that switching execution mode is a localized change, not a rewrite of services. No configuration key, default value, docstring, module path or import may encode "embedded" or "server" as a settled fact.

**Current compliance: `Estruturalmente compatível`.**

- **FACT** `src/moka/infra/` contains only an empty `indexes/` directory. There is no `vector/`, no `qdrant/`, no Qdrant dependency (`pyproject.toml:10` — `dependencies = []`), and no configuration key referencing a vector store.
- **INFERENCE** No decision is anticipated in code because no vector-store code exists. Nothing blocks the concurrent-access prototype.
- **FACT** At the planning level the decision **is** anticipated: `.agents/TODO.md` TASK-032 records "Modo de execução Qdrant (OD-06) — Decisão: **servidor local**". This contradicts C4 and is recorded as a conflict in §8.2. It is a plan-level artifact, not code.

### 4.5 C5 — Concurrency

**Decision.** Exactly one logical write coordinator per project. All changes are received and serialized by it. The write-coordination responsibility must have an identifiable boundary. Do not create multiple independent write paths. Do not implement new locking or IPC mechanisms in this stage.

**Structural consequence (INFERENCE).** There is one named component — per project — through which every mutation passes, and that component is identifiable by inspection. Services may *request* a change; they do not write. "Do not implement new locking or IPC in this stage" means the boundary is established by structure now, and its concurrency mechanism is decided later.

**Current compliance: `Ausente`.**

- **FACT** No persistence code exists: no JSON writer, no storage module, no repository type, no `.moka/` handling anywhere under `src/moka/`.
- **FACT** No write path exists at all, therefore neither a single coordinator nor multiple independent paths exist.
- **INFERENCE** C5 is unviolated by absence only. The boundary it requires has no home yet; `infra/persistence/` does not exist (§7.2).
- **FACT** `.agents/TODO.md` TASK-018 records a related planning decision ("só atomic replace (último escritor vence, sem lockfile)"). That decision concerns the file-level mechanism, not the logical coordinator, but the two must be reconciled by the DEV; see §8.2.

### 4.6 C6 — Status, categories, tags

**Decision.** Task states are fixed in code. Categories and tags are project-configurable. Statuses belong to the stable domain vocabulary. Categories/tags depend on project configuration. Do not turn statuses into dynamic values during this refactor. Workflow-transition customization remains open.

**Structural consequence (INFERENCE).** The status vocabulary is a Python enum (or equivalent fixed definition) inside `domain/`. Category and tag values are **not** Python literals; they are read from project configuration and validated against it at the boundary. Adding a category or a tag is a configuration edit, never a source-code edit.

**Current compliance: `Conflitante`.**

- **FACT** `src/moka/domain/enums/Categorys.py` hardcodes `BUG = "Bug"`, `FEATURE = "Feature"`, `FOR_DEV = "For Dev"`, `FOR_AGENT = "For Agent"` at HEAD. In the working-tree snapshot that file is **deleted** and a correctly-spelled `Categories.py` (untracked, 7 lines) exists instead (§6.7).
- **FACT** `src/moka/domain/enums/Priority.py` (working tree, untracked) adds a further fixed vocabulary with a single member `NORMAL`. C6 says nothing about priority; whether it should stay fixed or become configurable is **UNKNOWN**.
- **FACT** `src/moka/domain/enums/Tags.py:4-6` hardcodes `DOCKER = "Docker"`, `PERFORMACE = "Performace"` at HEAD; the file is **deleted in the working-tree snapshot** (§6.7). The deletion alone does not satisfy C6: no configuration-backed tag source exists, so tags are simply unavailable at the snapshot.
- **INFERENCE** Hardcoded category values (and, at HEAD, tag values) directly contradict "categories and tags are project-configurable". Adding a value today still requires editing source code. The `Categorys` → `Categories` rename fixes spelling only; it does not make categories configurable, and deleting `Tags.py` removes values without providing a configuration source. This remains the **only** `Conflitante` decision in this document and the highest-priority structural conflict.
- **FACT** `src/moka/domain/enums/State.py:3-11` (working tree, untracked) defines eight statuses in code — `CAPTURED`, `PLANNING`, `READY`, `IN_PROGRESS`, `BLOCKED`, `REVIEW`, `COMPLETE`, `CANCELLED`, each with `value == name` — consistent with C6's "states are fixed in code".
- **FACT** The eight-member `State` exists only in the working tree; HEAD has no `State.py`. At the snapshot the enum compiles and imports (§6.4 V-4/V-7) and no longer carries the tuple-value defect of the earlier three-member version (§6.5 D-02).
- **INFERENCE** `State` is C6-compatible in kind and now matches the eight default states of `.agents/specs/GENERAL_SPECIFICATION.md` §6.1 in count; the remaining divergence is naming (`COMPLETE` vs `DONE`). Reconciling the name is not decided here.
- **UNKNOWN** Whether workflow-transition customization will eventually make states project-configurable is explicitly left open by C6 (§9, Q1).

### 4.7 C7 — Index synchronization

**Decision.** The operation must persist JSON first and attempt indexing immediately. If indexing fails, the pending state is recorded and recovery happens only through a manual command. Authoritative persistence and indexing are distinct responsibilities; indexing is not a source of truth. Do not introduce workers or automatic retries.

**Structural consequence (INFERENCE).** The write sequence inside one operation is: persist → attempt index → record outcome. The persistence step and the indexing step are different components with different owners. Failure of indexing never fails the operation's persistence, and never triggers a retry loop, background task or worker.

**Current compliance: `Ausente`.**

- **FACT** No persistence, no indexing, no embedding and no operation sequencing exist in `src/moka/`.
- **INFERENCE** Nothing contradicts C7; there is simply nothing to comply with yet.
- **FACT** `.agents/specs/GENERAL_SPECIFICATION.md` §10.4 and §11.3 already describe a persistence-first order; C7 confirms that order and additionally fixes the recovery channel (manual only) and the prohibition on workers/automatic retries.

### 4.8 C8 — Synchronization state

**Decision.** Indexing metadata belongs to the task's own JSON. Do not move it to a separate manifest. Do not change document formats in this stage. Preserve existing fields and formats. If the project does not yet have these metadata, record the absence — do not implement them.

**Structural consequence (INFERENCE).** Any per-task indexing state (content hash, model identity, indexed-at, pending/failed marker) is a field **inside** `.moka/tasks/<uuid>.json`. There is no per-project index manifest holding that information.

**Current compliance: `Ausente`.**

- **FACT** No task document exists in the repository. There is no `.moka/` directory, no `tasks/`, no task JSON, and no index manifest.
- **FACT** `Task` (`src/moka/domain/models/Task.py`, working tree, untracked) models identity, title, state, priority, tags, category, creation/update timestamps, completion, dependencies, subtasks and references. None of these is indexing metadata (content hash, model identity, indexed-at, pending/failed marker), and there is no serialization. The module does not compile at the snapshot (§6.5 D-09).
- **INFERENCE** The absence of per-task indexing metadata is therefore a recorded fact, not an implementation gap to be closed now. C8 explicitly instructs to record the absence and not implement it in this stage.
- **FACT** `.agents/TODO.md` TASK-027 records "Formato do índice de metadata (OD-03/18) — Decisão: **JSON agregado único por projeto** (index/metadata.json)". That is a separate-manifest design and therefore conflicts with C8. Recorded in §8.2.

### 4.9 C9 — Search

**Decision.** There is a single public search port. `SearchServices` controls the retrieval strategy and may combine vector, lexical and filters. The consuming interface does not choose internal mechanisms. Specialized mechanisms may remain separate internally. Strategy coordination belongs to `SearchServices`. The final combination/ranking/mechanism-selection strategy remains open.

**Structural consequence (INFERENCE).** Callers see one search operation. Mechanism selection (vector, lexical, filters, or a combination) happens behind it, inside the search service. Lexical and vector implementations may remain distinct components underneath; that separation is an internal detail, not part of the caller's contract.

**Current compliance: `Ausente`.**

- **FACT** `src/moka/services/search/` exists and is empty.
- **FACT** `src/moka/infra/indexes/` exists and is empty; there is no vector, lexical or embedding implementation.
- **INFERENCE** No public search port exists, and no caller exists that could bypass one. The only structural contribution today is the correct location for the coordinating service.

### 4.10 C10 — Executor identity

**Decision.** The identity supplied by the MCP client identifies the executor of a claim. Preserve the origin of that identity; do not replace it arbitrarily with another identity model; do not treat client identity as authentication or as a guarantee of process uniqueness.

**Structural consequence (INFERENCE).** When a claim is recorded, the executor field holds the client-supplied identity as received. There is no server-side derivation, normalization into a different identity model, or substitution. No code path may treat that value as proof of who the caller is, nor assume it uniquely identifies a process.

**Current compliance: `Ausente`.**

- **FACT** No claim, lease, reservation or executor concept exists in `src/moka/`. `Task` has no `assignee`, `claimed_by`, `agent_id` or `harness` field (`src/moka/domain/models/Task.py`, working tree).
- **FACT** No MCP client identity handling exists (`src/moka/adapters/mcp/` is empty).
- **INFERENCE** C10 is consistent with `.agents/specs/GENERAL_SPECIFICATION.md` §4.3 FR-A5 ("client metadata is self-reported and must never be treated as authenticated identity"); C10 confirms that framing and adds the instruction not to replace the origin identity.

### 4.11 C11 — CLI

**Decision.** The CLI is command-and-argument based. It does not use interactive menus as its primary interface. Preserve the command-execution model; keep the CLI adapter separate from functional responsibilities; do not introduce interactive interfaces.

**Structural consequence (INFERENCE).** The CLI entry point accepts a command and arguments and dispatches once. There is no menu loop, no prompt-driven navigation, no TUI as the primary surface. The adapter's only job is parsing and presentation.

**Current compliance: `Ausente`.**

- **FACT** `src/moka/Main.py:1-2` is `def main() -> None: print("Hello from moka!")` — no argument parsing, no commands.
- **FACT** `pyproject.toml:12-13` maps `moka = "moka.Main:main"`; the built wheel declares the same entry point (§6.4).
- **FACT** `src/moka/adapters/cli/` exists and is empty.
- **INFERENCE** The current entry point is argument-less but not interactive, so it does not contradict C11; it simply implements none of it. The correct adapter location exists.

---
## 5. Reference structure and package responsibilities

### 5.1 Structure

**[DECISION]** The following structure is the approved organizational reference:

```text
moka/
├── domain/{models/, enums/, exceptions/}
├── services/{tasks/, projects/, search/, config/}
├── infra/{persistence/, embeddings/, indexes/, vector/qdrant/}
├── adapters/{cli/, mcp/}
├── config/{models/, ConfigResolver.py}
├── runtime/{Runtime.py, ProjectContext.py}
├── Bootstrap.py
└── Main.py
```

**[DECISION]** Main architectural directories use lowercase names. This is a change from `.agents/specs/GENERAL_SPECIFICATION.md` §9.2, which declares PascalCase; see §8.1.

**[DECISION]** Do not create empty packages just to fill the tree. If a file's responsibility is unclear, keep its position and record the doubt.

### 5.2 Package responsibilities

| Package | Responsibility (DECISION) | Must not contain (INFERENCE from §3 and C1–C11) |
|---|---|---|
| `domain/` | Fundamental models, concepts and rules. | Infrastructure imports, I/O, persistence, transport concerns. |
| `services/` | Specialized functional operations (tasks, projects, search, config). | Operation sequencing across an entire operation (that is Runtime, C1); transport parsing. |
| `infra/` | Persistence, indexing, embeddings, technical integrations (vector store). | Business rules; authority over state (persistence is authoritative, indexes are derived, C7). |
| `adapters/` | Entry interfaces: CLI and MCP. | Task-management logic (C1, §3.4); sequencing (C1). |
| `config/` | Configuration models, loading and resolution. | Project discovery; runtime lifecycle. |
| `runtime/` | Lifecycle, project discovery, operation coordination. | All functional logic (C1); being the authoritative store (`.agents/specs/GENERAL_SPECIFICATION.md` §8.2). |
| `Bootstrap.py` | Initial dependency composition. | Runtime behavior; business rules. |
| `Main.py` | Application entry point. | Coordination; business rules. |

### 5.3 Composition rules from the conceptual framing

**[DECISION]** Prefer composition over artificial inheritance. Do not add abstractions or interfaces merely to look academically layered.

**[DECISION]** Adapt the organization to Python. Do not mechanically copy a Java backend layout.

**[INFERENCE]** The reference structure contains a `config/ConfigResolver.py` and a `runtime/ProjectContext.py` that are named after concepts discussed in the conceptual framing (§B). Their presence in the reference does not authorize their creation; §3.5 and §5.4 apply.

**[DECISION — DEV update, 2026-12-05]** Keep `GlobalConfig` as the typed user-level configuration model. Project-local overrides are read by `ConfigService` from the path exposed by `Project.config_path` and remain plain configuration data; do not create a separate `ProjectConfig` model. Preserve precedence `Defaults → GlobalConfig → Project-local data → CLI Overrides → ResolvedConfig`.

**[INFERENCE — baseline superseded]** The implementation now has a `ConfigService` boundary for global and project-local file access and a `ConfigResolver` for precedence composition. The repository baseline in §6 predates these changes and must not be used to describe the current code.

### 5.4 Status of the structure

**[DECISION]** The structure in §5.1 is an **organizational reference, not an order to create everything**.

**[DECISION]** A package that exists without a responsibility is a defect, not progress. A package that has a responsibility and does not exist yet is a gap, not a violation.

**[FACT]** The current tree (§6.2) already contains empty directories — `adapters/cli/`, `adapters/mcp/`, `domain/exceptions/`, `infra/indexes/`, `services/projects/`, `services/search/`, `services/tasks/` — created by the structural refactor. They are not tracked by Git, which does not record empty directories.

**[INFERENCE]** Their existence is therefore a local, unversioned artifact. A fresh clone will not reproduce them. This is a fact an implementer must know before assuming the tree is stable.

---

## 6. Current implemented state (FACT)

All statements in this section are **FACT** unless labelled otherwise. Verification commands and their outputs are recorded in §6.4.

**Snapshot rule.** The normative implemented state is HEAD `eee080f`. The working tree is uncommitted, in-progress Human-Scope work, recorded separately in §6.7 as a snapshot taken at **2026-12-03T21:50-03:00**. Statements marked *(working tree)* describe that snapshot only; they are not part of the committed architecture. **The working tree changed repeatedly while this revision was being written** (the `Task` model and the enum set were edited several times), so working-tree details here are point-in-time evidence, not a stable contract.

**[FACT] Baseline superseded after this revision was written.** The repository then advanced through `5b5d165` ("Add enums for Categories, Priority, and State; implement Task model"), `8a2ba78` ("merge") and `fc1de50` ("Implement configuration system with scopes, loader and composition root"). HEAD is now **`fc1de50`**, with 14 tracked modules — including `config/ConfigResolver.py`, `config/models/ProjectConfig.py`, `domain/enums/ConfigScope.py`, `infra/persistence/RegisteryService.py` and `runtime/MokaAplication.py` — and `Tags.py`, `Categorys.py` and `runtime/Runtime.py` no longer exist at HEAD. Sections §6 and §7 below still describe `eee080f` plus the 21:50 working-tree snapshot and **must be re-baselined**; the new modules were not analyzed in this revision.

### 6.1 Repository and toolchain

| Fact | Evidence |
|---|---|
| Branch `main`, HEAD `eee080f` ("Fix Struture of project"), in sync with `origin/main`. | `git rev-parse HEAD`, `git status --short --branch`. |
| Parent commit is `dd3ed06` ("Merge branch 'main' of https://github.com/QuittoGames/Moka"). | `git log --oneline -6`. |
| HEAD `eee080f` tracks exactly 8 modules under `src/moka/`: `Main.py`, `__init__.py`, `config/models/GlobalConfig.py`, `domain/enums/Categorys.py`, `domain/enums/Tags.py`, `domain/interfaces/Config.py`, `domain/models/Project.py`, `runtime/Runtime.py`. | `git ls-tree -r --name-only eee080f -- src/moka`. |
| Nothing is staged. | `git status --porcelain=v1`. |
| Working tree at the snapshot (§6.7): `D domain/enums/Categorys.py`, `D domain/enums/Tags.py`, `?? .agents/specs/`, `?? domain/enums/Categories.py`, `?? domain/enums/Priority.py`, `?? domain/enums/State.py`, `?? domain/models/Task.py`. | `git status --porcelain=v1` at 2026-12-03T21:50-03:00. |
| Python 3.14.7; uv 0.12.8. | `python --version`, `uv --version`. |
| `pyproject.toml`: name `moka`, version `0.1.0`, description `"Add your description here"`, author `QuittoGames <brunamoreiraquitto@gmail.com>`, `requires-python = ">=3.14"`, `dependencies = []`, console script `moka = "moka.Main:main"`, build backend `uv_build>=0.12.8,<0.13.0`. | `pyproject.toml:1-17`. |
| No `license` field, no classifiers, no project URLs, no dev tooling configuration. | `pyproject.toml` (whole file, 17 lines). |
| No `uv.lock`; no `tests/` directory; no `docs/` directory. | `git ls-files` (§6.4) and directory inspection. |
| `.agents/TODO.md` and `.agents/state.json` exist **and are tracked**. | `git ls-files`. |
| `.agents/specs/` did not exist before this document. | `.agents/` inspection. |
| `.agents/state.json` last records `updated_at: 2026-12-02T18:28:56-03:00` and objective "planning complete; awaiting DEV decisions for Phase 1". | `.agents/state.json:1-3`. |

### 6.2 Package tree

Working-tree snapshot. Markers: **(tracked)** = present at HEAD; **(untracked)** = new file, absent at HEAD; **(deleted)** = tracked at HEAD, removed in the working tree; **(untracked dir)** = empty directory, never versioned.

```text
src/moka/
├── __init__.py                      0 bytes                          (tracked)
├── Main.py                          2 lines / 50 bytes              (tracked)
├── adapters/
│   ├── cli/                         empty                            (untracked dir)
│   └── mcp/                         empty                            (untracked dir)
├── config/
│   └── models/
│       └── GlobalConfig.py          26 lines / 721 bytes            (tracked)
├── domain/
│   ├── enums/
│   │   ├── Categories.py            7 lines / 127 bytes             (untracked)
│   │   ├── Categorys.py             6 lines at HEAD                 (deleted)
│   │   ├── Priority.py              4 lines / 71 bytes              (untracked)
│   │   ├── State.py                 11 lines / 246 bytes            (untracked)
│   │   └── Tags.py                  6 lines at HEAD                 (deleted)
│   ├── exceptions/                  empty                            (untracked dir)
│   ├── interfaces/
│   │   └── Config.py                16 lines / 299 bytes            (tracked)
│   └── models/
│       ├── Project.py               14 lines / 255 bytes            (tracked)
│       └── Task.py                  113 lines / 2750 bytes          (untracked; does not compile)
├── infra/
│   └── indexes/                     empty                            (untracked dir)
├── runtime/
│   └── Runtime.py                   10 lines / 248 bytes            (tracked)
└── services/
    ├── projects/                    empty                            (untracked dir)
    ├── search/                      empty                            (untracked dir)
    └── tasks/                       empty                            (untracked dir)
```

**[FACT]** No subpackage contains an `__init__.py`. Imports resolve through Python's implicit namespace packages (§6.4). At the snapshot every module except `domain/models/Task.py` compiles, and `domain/enums/Categorys.py` plus `domain/enums/Tags.py` are no longer importable because they were deleted in the working tree.

**[FACT]** The reference structure's `infra/persistence/`, `infra/embeddings/`, `infra/vector/qdrant/`, `services/config/`, `config/ConfigResolver.py`, `runtime/ProjectContext.py` and `Bootstrap.py` do not exist.

### 6.3 Module contents

| Module | Content (FACT) | Notes |
|---|---|---|
| `Main.py` | `def main() -> None:` / `print("Hello from moka!")` | No argument parsing. |
| `domain/models/Project.py` | `@dataclass class Project:` with `name: str`, `path: Path`, `categorys: List[str]`, `localConfig: Config` | Imports `Config` from `moka.domain.interfaces.Config`; unused `from re import I`. No field defaults, so `localConfig` is required positionally. |
| `domain/models/Task.py` *(working tree, untracked)* | `@dataclass class Task:` with underscore-prefixed fields `id`, `_title`, `_state`, `_tags`, `_category`, `_createdAt`, `_updateAt`, `_priority`, `_completed_at`, `_depends_on`, `_subtask_ids`, `_references`, plus `updateDate()`, `addDependecy()` and property getters/setters | **Does not compile** (`SyntaxError` at line 40; V-1, V-3). Imports `Priority` from `moka.domain.enums.Priority`. No indexing metadata, no claim/executor field, no persistence. |
| `domain/enums/Categorys.py` *(tracked at HEAD, deleted in working tree)* | `class Categorys(Enum):` `BUG`, `FEATURE`, `FOR_DEV`, `FOR_AGENT` | Tab-indented. Class name misspelled. |
| `domain/enums/Categories.py` *(working tree, untracked)* | `class Categories(...)` — correctly-spelled successor of `Categorys` | 7 lines; imports successfully (V-8). The `Categorys` → `Categories` move is a rename in progress, not a decided contract change. |
| `domain/enums/Priority.py` *(working tree, untracked)* | Single member `NORMAL` | 4 lines; `[(p.name, p.value) for p in Priority]` → `[('NORMAL', 'NORMAL')]`. New fixed vocabulary, not covered by C6. |
| `domain/enums/State.py` *(working tree, untracked)* | `class State(Enum):` 8 members `CAPTURED`, `PLANNING`, `READY`, `IN_PROGRESS`, `BLOCKED`, `REVIEW`, `COMPLETE`, `CANCELLED` | Each member has `value == name`; the earlier tuple defect is gone (V-7). |
| `domain/enums/Tags.py` *(tracked at HEAD, deleted in working tree)* | `class Tags(Enum):` `DOCKER = "Docker"`, `PERFORMACE = "Performace"` | Tab-indented. Misspelling preserved at HEAD. |
| `domain/interfaces/Config.py` | `class Config(ABC)` with `@staticmethod @abstractmethod load() -> "Config"`, `@abstractmethod save(self) -> None`, `@staticmethod __validate_path(path) -> bool` | Name-mangled private static helper. |
| `config/models/GlobalConfig.py` | `@dataclass class GlobalConfig(Config)` with `clientPlatform: str = platform()` and `globalPath: Path` (Windows → `~/AppData/Roaming/Moka`, else `~/.config/Moka`); `load()` raises `FileNotFoundError("Sentigs File Not Exits")` if `setings.json` is missing; `save()` is `pass` | Unused imports: `field`, `pydoc.cli`, `tkinter.filedialog.askopenfile`. Typos `setings`/`Sentigs` preserved. |
| `runtime/Runtime.py` | `@dataclass class Runtime:` with `config: Config = GlobalConfig.load()` | Field default evaluated at class-body time. Unused imports: `ast.Global`, `re.I`. |

### 6.4 Verified behaviors (snapshot 2026-12-03T21:50-03:00)

All commands were executed in `D:\Projects\Python\Moka` with `PYTHONPATH=src` where imports were involved.

| # | Command | Result |
|---|---|---|
| V-1 | `python -m compileall -q src` | **FAIL** — exit 1. `Task.py` line 40: `SyntaxError: invalid syntax` on `return [if self.depends_on is not None else self.depends_on]`. |
| V-2 | `import moka` | **PASS**. |
| V-3 | `import moka.domain.models.Task` | **FAIL** — `SyntaxError: invalid syntax (Task.py, line 40)`. |
| V-4 | `import moka.domain.enums.State` | **PASS**. |
| V-5 | `import moka.runtime.Runtime` | **FAIL** — `FileNotFoundError: Sentigs File Not Exits` (verified earlier in this session; `Runtime.py` is byte-identical to HEAD). |
| V-6 | `from moka.Main import main; main()` | **PASS** — prints `Hello from moka!`. |
| V-7 | `[(s.name, s.value) for s in State]` | 8 pairs, each with `value == name`: `CAPTURED`, `PLANNING`, `READY`, `IN_PROGRESS`, `BLOCKED`, `REVIEW`, `COMPLETE`, `CANCELLED`. No tuple defect. |
| V-8 | `import moka.domain.enums.Categories`; `import moka.domain.enums.Priority` | **PASS** both. `[(p.name, p.value) for p in Priority]` → `[('NORMAL', 'NORMAL')]`. |
| V-9 | `import moka.domain.enums.Categorys`; `import moka.domain.enums.Tags` | **FAIL** — `ModuleNotFoundError` for both (both files deleted in the working tree; still present at HEAD). |
| V-10 | `uv build` | Not re-run at this snapshot. It passed at authoring (`moka-0.1.0.tar.gz`, `moka-0.1.0-py3-none-any.whl`) and the wheel entry point was `[console_scripts]` / `moka = moka.Main:main`. Building does not byte-compile modules, so the broken `Task.py` would not by itself fail the build (INFERENCE). |
| V-11 | `git status --porcelain=v1` after verification | Unchanged by the verification run. |

**[FACT]** V-5 is a **pre-existing defect**: `Runtime`'s `config` field default calls `GlobalConfig.load()` in the class body, so importing the module performs configuration I/O. The same behavior existed before the structural refactor (`.agents/specs/GENERAL_SPECIFICATION.md` §23 records the pre-refactor layout; the module body is unchanged apart from its import paths).

**[FACT]** No test suite exists and no test was run. The verifications above are import, compile, entry-point and packaging checks — they are not behavioral tests of Moka's features, because no feature is implemented.

### 6.5 Pre-existing defects and preserved noise

Recorded so that no implementer mistakes them for intentional design.

| ID | Defect | Classification | Evidence |
|---|---|---|---|
| **D-01** | `Runtime.config` default is evaluated at import time; `import moka.runtime.Runtime` raises `FileNotFoundError`. Also means all `Runtime()` instances share one default object. | FACT (behavior) / INFERENCE (shared-object consequence) | `runtime/Runtime.py:10`; V-5. |
| **D-02** | The earlier three-member `State` held `COMPLETE` as the tuple `('COMPLETE',)` because of a trailing comma. | FACT (historical) | Resolved in the working tree: the current 8-member `State` has `value == name` for every member (V-7). `State.py` does not exist at HEAD. |
| **D-03** | `State` vocabulary vs `.agents/specs/GENERAL_SPECIFICATION.md` §6.1 (8 default states). | FACT (content) / INFERENCE (divergence) | The working tree now declares 8 members, matching the document in count, but uses `COMPLETE` where the document uses `DONE`. Untracked, so not part of the committed vocabulary. |
| **D-04** | `GlobalConfig.save()` is `pass` — no persistence. | FACT | `config/models/GlobalConfig.py:25-26`. |
| **D-05** | Settings filename `setings.json` and error message `Sentigs File Not Exits` are misspelled. | FACT | `config/models/GlobalConfig.py:20-21`. |
| **D-06** | `Project.localConfig` has no default, so `Project` cannot be constructed from the three documented fields alone. | FACT | `domain/models/Project.py:14`. |
| **D-07** | `Project.categorys` is a plural list of strings, while the product model treats category as a single primary classification. | FACT (field) / INFERENCE (conflict with product model) | `domain/models/Project.py:12`. |
| **D-08** | Unused imports: `re.I` in `Project.py` and `Runtime.py`; `ast.Global` in `Runtime.py`; `field`, `pydoc.cli`, `tkinter.filedialog.askopenfile` in `GlobalConfig.py`. | FACT | Module headers. |
| **D-09** | `Task.py` does not compile: `SyntaxError: invalid syntax` at line 40 (`return [if self.depends_on is not None else self.depends_on]`). | FACT | V-1, V-3. Untracked, in-progress file; **not** a regression of the refactor. |
| **D-10** | The working tree deletes `Categorys.py` and `Tags.py` and adds `Categories.py`, so the committed enum vocabulary and the working-tree vocabulary disagree. | FACT | `git status --porcelain=v1`; V-9. Not a defect to fix here — an uncommitted rename in progress. |
| **D-11** | `Priority` is a new fixed single-member enum (`NORMAL`), outside the C6 vocabulary discussion. | FACT / UNKNOWN (whether it should stay fixed) | `domain/enums/Priority.py`; V-8. |

**[DECISION]** These defects are **not** to be fixed by this specification. Fixing them is implementation work and requires the normal workflow and, where they touch contracts, the DEV's decision. They are recorded because an implementer will otherwise re-discover them and may mistake them for intended structure.

### 6.6 Corrections to the authoring brief

**[FACT]** The authoring brief's observed-state section (input §D) differs from the repository in three points. The repository was treated as authoritative.

| Brief claim | Verified reality |
|---|---|
| HEAD is `dd3ed06` and the refactor is "staged, not committed". | HEAD is `eee080f`; the refactor is **committed**; nothing is staged. |
| The tree contains no `Task.py` and no `State.py`. | Both exist on disk and are **untracked** (`domain/models/Task.py`, `domain/enums/State.py`). |
| (not mentioned) | `.agents/TODO.md` and `.agents/state.json` are tracked files in the repository. |

**[INFERENCE]** The untracked modules (`Task.py`, `State.py`, `Categories.py`, `Priority.py`) were added after the refactor commit. Their authorship is not recorded in Git history. They are part of the current working tree but not of the committed architecture, and `Task.py` does not compile at the snapshot (D-09).

### 6.7 Working-tree snapshot (uncommitted, Human Scope)

Snapshot taken **2026-12-03T21:50-03:00** with `git status --porcelain=v1`. None of these entries is attributed to this specification, none was reverted, and none is part of HEAD `eee080f`.

| Entry | Evidence at the snapshot | Spec impact |
|---|---|---|
| `D src/moka/domain/enums/Categorys.py` | Tracked at HEAD, deleted in the working tree. | C6 stays `Conflitante`; see §4.6. |
| `D src/moka/domain/enums/Tags.py` | Tracked at HEAD, deleted in the working tree. | Tags become unavailable rather than configurable; no configuration-backed replacement exists (§4.6). |
| `?? src/moka/domain/enums/Categories.py` | 7 lines; imports successfully (V-8). | Correctly-spelled successor of `Categorys`; an in-progress rename, not a decided contract change. |
| `?? src/moka/domain/enums/Priority.py` | 4 lines; single member `NORMAL` (V-8). | New fixed vocabulary; C6 does not cover priority (D-11). |
| `?? src/moka/domain/enums/State.py` | 11 lines; 8 members with `value == name` (V-4, V-7). | C6 status vocabulary now present in code, but untracked and named `COMPLETE` where `.agents/specs/GENERAL_SPECIFICATION.md` §6.1 uses `DONE`. |
| `?? src/moka/domain/models/Task.py` | 113 lines; does not compile (V-1, V-3). | C7/C8/C10 stay `Ausente`: no persistence, indexing metadata or executor field exists (§4.8, §4.10). |
| `?? .agents/specs/` | This document. | None. |

**[FACT]** The working tree changed repeatedly while this revision was written: `Categorys.py` went from *modified* to *deleted*, and `Task.py` was rewritten several times (observed at 27, 107 and 113 lines, with the syntax error moving from line 18 to line 40). Working-tree statements in §6 are therefore point-in-time evidence only.

**[DECISION]** This specification does not resolve, complete or judge that in-progress work. Once the enum rename and the `Task` model are committed, §4.6, §4.8, §4.10 and §6 must be re-baselined against the new HEAD.

---

## 7. Gap analysis

### 7.1 Decisions C1–C11

| Decision | Status | What exists | What is missing or wrong | Evidence |
|---|---|---|---|---|
| **C1** Coordination | `Parcialmente compatível` | `runtime/Runtime.py` exists with the coordinator's name and location. | No coordination behavior; `Runtime` has no methods; services and adapters empty. | `runtime/Runtime.py:8-10`; empty `services/*`, `adapters/*`. |
| **C2** Initialization | `Parcialmente compatível` | No `ProjectContext` exists, so no pre-loading violation is possible. | Runtime cannot be imported without pre-existing global settings (D-01); no discovery; no operational context. | `runtime/Runtime.py:10`; `config/models/GlobalConfig.py:19-23`; V-5. |
| **C3** Multi-project MCP | `Ausente` | `Project.localConfig` keeps project configuration on the project. | No MCP server, no operation surface, no project resolution; single global config field on Runtime. | `domain/models/Project.py:14`; `adapters/mcp/` empty. |
| **C4** Qdrant | `Estruturalmente compatível` | Nothing references a vector store; `dependencies = []`. | Nothing to change; mode remains open. **Plan-level conflict in TASK-032 (§8.2).** | `pyproject.toml:10`; `infra/indexes/` empty. |
| **C5** Concurrency | `Ausente` | — | No persistence, no write path, no coordinator boundary; `infra/persistence/` does not exist. | `src/moka/infra/` contents. |
| **C6** Status/categories/tags | **`Conflitante`** | `State` enum in `domain/enums/` (statuses in code — correct in kind). | `Tags` and `Categorys` are hardcoded Python enums, contradicting "project-configurable". `State` is incomplete and carries D-02. | `domain/enums/Tags.py:4-6`; `domain/enums/Categorys.py:4-8`; `domain/enums/State.py:3-6`. |
| **C7** Index synchronization | `Ausente` | — | No persistence, no indexing attempt, no pending-state recording, no manual recovery command. | No persistence or indexing code. |
| **C8** Synchronization state | `Ausente` | — | No task JSON exists, therefore no per-task indexing metadata exists (recorded absence, per C8). **Plan-level conflict in TASK-027 (§8.2).** | `domain/models/Task.py`; no `.moka/`. |
| **C9** Search | `Ausente` | `services/search/` exists (empty). | No public search port, no lexical/vector mechanism, no strategy coordination. | `services/search/` empty. |
| **C10** Executor identity | `Ausente` | — | No claim/lease concept, no executor field, no MCP identity handling. | `domain/models/Task.py`; `adapters/mcp/` empty. |
| **C11** CLI | `Ausente` | `adapters/cli/` exists (empty); console script registered. | `main()` ignores arguments entirely; no commands. No contradiction (no interactive menu). | `Main.py:1-2`; `pyproject.toml:12-13`; V-9. |

**Summary:** 1 `Conflitante` (C6) · 2 `Parcialmente compatível` (C1, C2) · 1 `Estruturalmente compatível` (C4) · 7 `Ausente` (C3, C5, C7, C8, C9, C10, C11).

### 7.2 Reference components

| Component | Status | Evidence / note |
|---|---|---|
| `domain/models/` | `Parcialmente compatível` | Exists: `Project.py`, `Task.py`. `Task` is a two-field stub; `Project` carries legacy `categorys` and a required `localConfig` (D-06, D-07). |
| `domain/enums/` | **`Conflitante`** | Exists: `Tags.py`, `Categorys.py`, `State.py`. Configurable values are hardcoded (C6); `State` is incomplete and carries D-02. |
| `domain/exceptions/` | `Ausente` | Directory exists, empty; no exception type defined anywhere. |
| `domain/interfaces/` | `Ambíguo` | Contains `Config.py`. Whether the configuration contract belongs in `domain/interfaces/` or in `config/` is open (§9, Q4): `Project` imports `Config` from `domain/interfaces/`, so moving it to `config/` would introduce a `domain → config` dependency. |
| `services/tasks/` | `Ausente` | Empty. |
| `services/projects/` | `Ausente` | Empty. |
| `services/search/` | `Ausente` | Empty. |
| `services/config/` | `Ausente` | Does not exist. |
| `infra/persistence/` | `Ausente` | Does not exist. |
| `infra/embeddings/` | `Ausente` | Does not exist. |
| `infra/indexes/` | `Ausente` | Directory exists, empty. |
| `infra/vector/qdrant/` | `Ausente` | Does not exist. |
| `adapters/cli/` | `Ausente` | Directory exists, empty. |
| `adapters/mcp/` | `Ausente` | Directory exists, empty. |
| `config/models/` | `Parcialmente compatível` | `GlobalConfig.py` exists at the reference path with lowercase directories. Carries D-01 (via `Runtime`), D-04, D-05. |
| `config/ConfigResolver.py` | `Ausente` | Does not exist. Its existence in the reference does not authorize creation (§5.4). |
| `runtime/Runtime.py` | `Parcialmente compatível` | Exists at the reference path; placement correct, behavior absent (D-01). |
| `runtime/ProjectContext.py` | `Ausente` | Does not exist. Creation is not authorized by §3.5. |
| `Bootstrap.py` | `Ausente` | Does not exist. |
| `Main.py` | `Parcialmente compatível` | Exists at the reference path; stub only. |

### 7.3 What the gap analysis does not claim

**[INFERENCE]** A status of `Ausente` means "not implemented", never "must be implemented now". Several `Ausente` rows correspond to work that C3, C4 and C8 explicitly defer, and all of them depend on decisions still open (§9). The gap table locates work; it does not schedule it.

---

## 8. Supersessions and divergences vs `.agents/specs/GENERAL_SPECIFICATION.md`

**[DECISION]** Nothing in this section was applied to `.agents/specs/GENERAL_SPECIFICATION.md` or `.agents/TODO.md`. Both files are unmodified. The conflicts are recorded here only.

**[FACT — 2026-12-10]** The product specification was later relocated from its original `doc` location into `.agents/specs/` by explicit DEV decision (recorded in that document's metadata row and §25). The relocation preserved the document body; it did not alter the content this section records as unmodified. The only edits made at relocation are a metadata location row, a relocation note, and a §25 relocation bullet.

### 8.1 Layout and naming — supersedes §9.2

**[FACT]** `.agents/specs/GENERAL_SPECIFICATION.md` §9.2 declares the intended directory organization as PascalCase (`Ports/`, `Services/`, `Domain/`, `Infrastructure/`, `Runtime/`, `Config/`) and states, as **[Confirmed]**, "PascalCase is used for the main architectural directories and their subdirectories."

**[DECISION]** The owner-approved reference structure (§5.1) uses lowercase (`domain/`, `services/`, `infra/`, `adapters/`, `config/`, `runtime/`, plus `Bootstrap.py` and `Main.py` at package root). This supersedes §9.2 for the main architectural directories.

**[FACT]** The repository already implements the lowercase form (§6.2), so §9.2's **[Confirmed]** PascalCase statement is contradicted by the code as well as by the approved reference.

| §9.2 (superseded) | Approved reference (current) |
|---|---|
| `Ports/CLI/`, `Ports/MCP/` | `adapters/cli/`, `adapters/mcp/` |
| `Services/Tasks/`, `Services/Projects/`, `Services/Search/`, `Services/Indexing/` | `services/tasks/`, `services/projects/`, `services/search/`, `services/config/` — indexing moves to `infra/indexes/` |
| `Domain/Models/`, `Domain/Interfaces/`, `Domain/DTO/`, `Domain/Enums/`, `Domain/Exceptions/` | `domain/models/`, `domain/interfaces/`, `domain/enums/`, `domain/exceptions/` — no `DTO/` in the reference |
| `Infrastructure/Storage/JSON/`, `Infrastructure/Indexing/`, `Infrastructure/Vector/Qdrant/`, `Infrastructure/Embeddings/SentenceTransformers/` | `infra/persistence/`, `infra/indexes/`, `infra/vector/qdrant/`, `infra/embeddings/` |
| `Runtime/Bootstrap/`, `Runtime/ProjectDiscovery/`, `Runtime/Application/` | `Bootstrap.py` at package root; `runtime/Runtime.py`; `runtime/ProjectContext.py` |
| `Config/` | `config/models/`, `config/ConfigResolver.py` |
| `tests/Unit/`, `tests/Integration/`, `tests/E2E/` (PascalCase) | Not addressed by the reference structure. **UNKNOWN** whether test directories follow the same lowercase convention; no `tests/` exists (§6.1). |

**[INFERENCE]** Two consequences follow, both of which the implementer must not resolve unilaterally: (a) the `Services/Indexing/` → `infra/indexes/` move changes which layer owns indexing, and that is consistent with C7's "authoritative persistence and indexing are distinct responsibilities"; (b) `.agents/specs/GENERAL_SPECIFICATION.md` §9.3's layer table still describes "Services ... indexing coordination", which no longer matches the approved reference.

**[FACT]** `.agents/specs/GENERAL_SPECIFICATION.md` §9.4 (dependency direction: adapters → runtime → services → domain contracts, with infrastructure implementing) is **not** superseded and remains consistent with the approved structure.

### 8.2 Open decisions contradicted by `.agents/TODO.md`

**[FACT]** `.agents/TODO.md` records owner decisions taken on 2026-12-02 that conflict with approved decisions in this document. This document does not modify `.agents/TODO.md`; it records the conflict for the DEV.

| Conflict | `.agents/TODO.md` records | Approved decision | Assessment |
|---|---|---|---|
| **Qdrant execution mode** | TASK-032: "Modo de execução Qdrant (OD-06) — Decisão: **servidor local** (CLI e MCP conectam ao mesmo servidor). Registrado 2026-12-02." | **C4**: mode decided after a concurrent-access prototype; do not choose in advance. | **Direct conflict.** `.agents/specs/GENERAL_SPECIFICATION.md` §11.5 and §21 OD-06 also leave the mode open. Under C4 the mode is not decided. Resolution belongs to the DEV. |
| **Index metadata location** | TASK-027: "Formato do índice de metadata (OD-03/18) — Decisão: **JSON agregado único por projeto** (`index/metadata.json`)." | **C8**: indexing metadata belongs to the task's own JSON; do not move it to a separate manifest. | **Direct conflict.** TASK-027 describes a per-project manifest; C8 forbids one. Resolution belongs to the DEV. |
| **Concurrency mechanism** | TASK-018: "Abordagem de concorrência JSON (OD-11/12) — Decisão: **só atomic replace** (último escritor vence, sem lockfile)." | **C5**: exactly one logical write coordinator per project; all changes received and serialized by it; do not implement new locking or IPC in this stage. | **Tension, not necessarily a conflict.** TASK-018 addresses the file-level mechanism; C5 addresses the logical coordinator. "Last writer wins" is a file-level policy that does not by itself provide a single coordinator, and C5 forbids adding locking now. The two must be reconciled; C5 does not resolve the file-level mechanism. |
| **Embedding model** | TASK-031: model `paraphrase-multilingual-MiniLM-L12-v2` selected. | Not addressed by C1–C11. `.agents/specs/GENERAL_SPECIFICATION.md` §21 OD-07 lists the model as "Under evaluation". | **Documentation divergence only**, recorded for completeness. Out of scope for this specification; no C-decision governs it. |

**[INFERENCE]** The Qdrant and index-metadata conflicts are the two that could cause an implementer to build the wrong thing, because both are recorded in the planning artifact as settled. An implementer working from `.agents/TODO.md` alone would produce a design that violates C4 and C8.

### 8.3 Stale repository-state facts in §23

**[FACT]** `.agents/specs/GENERAL_SPECIFICATION.md` §23 documents the repository as it was before the structural refactor. The following §23 statements are no longer true and are superseded by §6 of this document. The product specification file is not modified by this revision.

| §23 statement | Current reality |
|---|---|
| §1.3, §23.1: source is `src/moka/apps/domain/` with "four Python files". | Source is the lowercase reference tree: 8 tracked modules at HEAD plus empty directories, with further uncommitted modules in the working tree (§6.2). |
| §23.1: "No `.agents/` directory or operational state exists." | `.agents/TODO.md` and `.agents/state.json` exist and are tracked. |
| §23.1: "doc/ contains exactly one file: arquiteture.drawio." | `.agents/specs/GENERAL_SPECIFICATION.md` also exists and is tracked. |
| §23.2 INC-01: "Existing layout is `src/moka/apps/domain/{Models,Enums}`". | No longer true; the layout is lowercase and matches the approved reference. INC-01 is **resolved by the refactor commit `eee080f`**. |
| §23.2 INC-11 / §23.4: the architecture diagram file `arquiteture.drawio` is 0 bytes; git status could not be executed. | Not re-verified at authoring time — **UNKNOWN** whether the drawio file still exists or is still empty. Git status **was** executed (§6.1). |
| §23.4: "UNKNOWN — whether the working tree was clean". | Resolved: nothing staged; the uncommitted working-tree changes are recorded in §6.7. |

**[FACT]** The following §23 findings remain valid and are **not** superseded: INC-02 (hardcoded enums conflict with configurable categories/tags — now also reinforced by C6 and extended to `State`), INC-03 (misspelled identifiers), INC-04 (`Project.categorys` plural list), INC-05 (README stub), INC-06 (no tests, no tooling), INC-08 (no `license` field), INC-09 (placeholder description), INC-10 (no `uv.lock`).

**[DECISION]** `.agents/specs/GENERAL_SPECIFICATION.md` §25 ("document status: no source code, `pyproject.toml`, `README.md` or the architecture diagram file was modified") remains accurate for that document's own authoring session and is not contradicted here.

---

## 9. Open questions and UNKNOWNs

**[DECISION]** The following are **preserved as open**. This specification does not resolve them, and no acceptance criterion in §10 depends on their resolution.

| ID | Open question | Why it is open | Blocks |
|---|---|---|---|
| **Q1** | Workflow-transition customization — whether, and how, projects may customize states and valid transitions. | C6 fixes states in code for now and explicitly leaves transition customization open. `.agents/specs/GENERAL_SPECIFICATION.md` §21 OD-21 remains open. | Any transition-validation behavior; TASK-015/TASK-024 in `.agents/TODO.md`. |
| **Q2** | Search strategy — final combination, ranking, score normalization and mechanism-selection policy. | C9 assigns strategy coordination to `SearchServices` but leaves "the final combination/ranking/mechanism-selection strategy" open. `.agents/specs/GENERAL_SPECIFICATION.md` §21 OD-04/05/08/09 remain open. | Search implementation beyond a single public port. |
| **Q3** | Qdrant execution mode (embedded vs server). | C4 defers it to a concurrent-access prototype. Contradicted at plan level by TASK-032 (§8.2). | Vector-store integration; TASK-034. |
| **Q4** | Location of the `Config` contract — `domain/interfaces/` vs `config/`. | `domain/interfaces/Config.py` is kept because `Project` imports it; moving it to `config/` would introduce a `domain → config` dependency, which inverts the intended dependency direction. No approved decision settles this. | Package ownership of the configuration contract; `.agents/specs/GENERAL_SPECIFICATION.md` §21 OD-17. |
| **Q5** | Migration of misspelled and legacy identifiers (`Categorys`, `PERFORMACE`, `setings`, `Sentigs`, `Project.categorys`, `COMPLETE` vs `DONE`). | C6 and C8 forbid changing formats and dynamicizing statuses "in this stage"; renaming identifiers can break consumers and requires authorization. `.agents/specs/GENERAL_SPECIFICATION.md` §23.2 INC-03 records the same constraint. | Any rename; TASK-021 in `.agents/TODO.md`. |
| **Q6** | Task JSON index metadata — the fields, names and format that would live inside each task document. | C8 fixes *where* the metadata belongs (inside the task JSON) and explicitly instructs to record its absence rather than implement it now. No task JSON exists. | Index synchronization; TASK-028/TASK-029. |
| **Q7** | Multi-project resolution — how an operation's explicit project target is represented and resolved. | C3 requires that each operation identify its target project and that Runtime be compatible with resolving different project contexts, but C3 also says not to implement multi-project management if it does not exist. | MCP server; any operation surface; TASK-010/TASK-012. |
| **Q8** | Write-coordinator design — the concrete shape of the single logical write coordinator per project, and its relationship to the file-level mechanism. | C5 fixes the *existence* and the *boundary* of the coordinator and forbids new locking/IPC at this stage; it does not fix the design. TASK-018 records a file-level policy that must be reconciled (§8.2). | Persistence; TASK-016/TASK-017/TASK-018. |
| **Q9** | MCP tool contracts — tool names, inputs, outputs, errors. | `.agents/specs/GENERAL_SPECIFICATION.md` §14.1 lists candidates as **[Proposed]**; §21 OD-14 leaves the schemas open. C3 and C10 constrain the design but do not define the contracts. | MCP adapter; TASK-043/TASK-045. |
| **Q10** | CLI command surface — final command groups, syntax and options. | C11 fixes the *model* (command-and-argument based, non-interactive) but not the surface. `.agents/specs/GENERAL_SPECIFICATION.md` §15.1 lists a candidate surface and §21 OD-19 leaves details open. | CLI adapter; TASK-044. |

**Additional UNKNOWNs carried forward without resolution:**

- **UNKNOWN** Whether the architecture diagram file `arquiteture.drawio` still exists, and whether it is still empty. Not re-verified at authoring time.
- **UNKNOWN** Whether test directories should follow the lowercase convention of the approved reference (§8.1). No `tests/` exists.
- **UNKNOWN** Whether `State` should be renamed to match the eight states of `.agents/specs/GENERAL_SPECIFICATION.md` §6.1, or whether the product spec's state set is itself to be revised. D-03 records the divergence; it does not decide it.
- **UNKNOWN** The authorship and intent of the untracked modules (`Task.py`, `State.py`, `Categories.py`, `Priority.py`). Git history does not record them (§6.6).

---

## 10. Acceptance criteria

**[DECISION]** Criteria are split into two groups. Group A is verifiable **today**, by inspection or by the commands in §6.4. Group B is verifiable **only once the corresponding behavior exists**; each criterion is derived strictly from an approved decision and assumes no open question resolved.

### 10.1 Group A — structural conformance (verifiable today)

| ID | Criterion | Basis | Current result |
|---|---|---|---|
| **SC-01** | The package tree under `src/moka/` contains only the reference directory names (`domain/`, `services/`, `infra/`, `adapters/`, `config/`, `runtime/`) plus `Main.py` and `__init__.py`; no `apps/`, `core/`, or `Ports/` directory exists. | §5.1, §8.1 | **PASS** (§6.2). |
| **SC-02** | No main architectural directory uses PascalCase. | §5.1, §8.1 | **PASS** (§6.2). |
| **SC-03** | Importing a module does not execute configuration I/O at import time. | §5.1, §6.4 | **FAIL** — `moka.runtime.Runtime` raises `FileNotFoundError` on import (D-01, V-5). `Task.py` also fails to import, but for a syntax error rather than configuration I/O (SC-04). |
| **SC-04** | `python -m compileall -q src` exits 0. | §6.4 V-1 | **FAIL** at the snapshot — exit 1, `Task.py:40` `SyntaxError` (D-09). The failing file is untracked in-progress work; every tracked module compiles. |
| **SC-05** | The declared console script is `moka.Main:main` in `pyproject.toml` **and** in the built wheel's `entry_points.txt`. | §6.4 V-10 | **PASS** at authoring; not re-run at this snapshot. |
| **SC-06** | The distribution builds (`uv build`) and the wheel contains every module present under `src/moka/`. | §6.4 V-10 | **PASS** at authoring; not re-run at this snapshot. |
| **SC-07** | No package is populated with placeholder files that have no responsibility. | §5.4 | **PASS** — empty directories exist, but they contain no placeholder modules. |
| **SC-08** | No file outside the reference structure's responsibility map exists under `src/moka/`. | §5.2 | **PASS** — 8 modules at HEAD, 11 `.py` files in the working tree, all mappable (§6.3). |

**[INFERENCE]** Two structural criteria fail at the snapshot. SC-03 fails for a defect that predates the refactor, and it is listed as a criterion because C2 makes it a genuine architectural requirement, not merely a bug: Runtime must be able to start before anything else is available. SC-04 fails only because of the untracked, in-progress `Task` model (D-09); no tracked module fails to compile, so this is not a refactor regression.

### 10.2 Group B — future implementation criteria

Each criterion is written at the level the corresponding decision fixes, and deliberately stops where an open question begins.

| ID | Criterion | Basis | Deliberately not specified |
|---|---|---|---|
| **FC-01** | For any operation exposed by any adapter, the sequence of steps is owned by Runtime. Adapters translate request/response only. No adapter imports a persistence, indexing or embedding component. | C1 | The internal decomposition of the sequence; the number of services. |
| **FC-02** | Importing any `runtime` module performs no configuration I/O. Runtime initialization loads global configuration; project discovery happens after Runtime exists. | C2 | How discovery is implemented; whether `ProjectContext` exists at all. |
| **FC-03** | Every operation accepts an explicit project target. No operation reads an implicitly active project from module-level or process-level global state. Global configuration and project-scoped resources are not stored in the same container. | C3 | How the target is represented or resolved (Q7). |
| **FC-04** | No module outside the vector-store integration references an execution mode. Switching embedded ↔ server requires no change to services, adapters or domain. | C4 | Which mode is chosen (Q3). |
| **FC-05** | Exactly one component per project receives and serializes mutations. Inspection finds no second code path that writes task JSON. | C5 | The concurrency mechanism; whether a file lock is used (Q8). |
| **FC-06** | No category or tag value appears as a Python literal in validation logic. Adding a category or tag requires only a project-configuration change. The status vocabulary is defined in code and is not loaded from project configuration. | C6 | Whether transitions become configurable (Q1); the catalog format (Q5, Q6). |
| **FC-07** | An operation persists JSON before attempting indexing. Indexing failure leaves the persisted document intact, records a pending state, and triggers no retry, worker or background task. Recovery is reachable only through an explicit manual command. | C7 | The shape of the pending state (Q6); the manual command surface (Q10). |
| **FC-08** | Indexing metadata for a task is stored inside that task's own JSON document. No per-project manifest carries it. | C8 | The field names and format (Q6). |
| **FC-09** | Exactly one public search entry point exists. Callers pass no mechanism selector; lexical/vector/filter selection happens behind that entry point. | C9 | Ranking, combination and selection policy (Q2). |
| **FC-10** | A recorded claim stores the client-supplied executor identity unmodified. No code path re-derives it into a different identity model, and no code path treats it as authentication or as a unique process identifier. | C10 | The claim/lease data model (Q9). |
| **FC-11** | The CLI dispatches on a command plus arguments in a single invocation. No menu loop, prompt-driven navigation or TUI is the primary interface. The CLI adapter contains no task-management logic. | C11 | The command surface and syntax (Q10). |

**[DECISION]** A Group B criterion may be verified only when the behavior it describes exists. It must not be reported as passing on the basis of the current stub code.

### 10.3 Criteria deliberately not defined

**[DECISION]** This specification defines **no** acceptance criterion for: workflow transitions, ranking or score behavior, Qdrant mode, project-resolution mechanics, claim/lease semantics, MCP tool schemas, CLI syntax, or task-document field formats. Those belong to the open questions in §9 and must be specified after the DEV resolves them.

**[INFERENCE]** Defining such criteria now would silently resolve an open decision — the failure mode this document exists to prevent.

---

## 11. Non-goals of this specification

**[DECISION]** This specification does not, and must not be used to:

1. **Implement code.** No source file, test, `pyproject.toml`, `README.md`, a `doc`-directory file, `.agents/TODO.md` or `.agents/state.json` is modified by it. The only artifact it creates is this file.
2. **Create the classes it names.** `Runtime`, `ProjectContext`, `GlobalConfig`, `ResolvedConfig`, `ConfigResolver`, `Bootstrap` and `SearchServices` appear here as concepts and reference locations, not as an instruction to create them (§3.5, §5.4).
3. **Change document formats.** C8 forbids it in this stage; no field, filename or schema is introduced here.
4. **Change configuration semantics.** The `Defaults → GlobalConfig → Project-local data → CLI Overrides → ResolvedConfig` precedence is established and must remain unchanged.
5. **Resolve open decisions.** §9 is preserved, not answered.
6. **Approve anything.** See §1.1.
7. **Replace `.agents/specs/GENERAL_SPECIFICATION.md`.** Product requirements, domain schema, lifecycle, search behavior, failure handling, data integrity and testing strategy remain there.
8. **Schedule work.** No task IDs are assigned, no priorities set, no dependencies declared. That is `.agents/TODO.md`'s job.
9. **Justify a Java-style layering.** The structure is adapted to Python; no abstraction is introduced for academic symmetry (§5.3).

---

## 12. Traceability

| Section | Decisions covered | Primary source |
|---|---|---|
| §1 Metadata, authority | — | Authoring brief §A (decisions as DECISION); `RULES.md` |
| §2 Purpose and scope | — | `.agents/specs/GENERAL_SPECIFICATION.md` §1, §25 |
| §3 Conceptual model | §3.1–3.5 framing | Authoring brief §B |
| §4.1 | **C1** | Authoring brief §A |
| §4.2 | **C2** | Authoring brief §A |
| §4.3 | **C3** | Authoring brief §A |
| §4.4 | **C4** | Authoring brief §A; `.agents/specs/GENERAL_SPECIFICATION.md` §11.5, §21 OD-06 |
| §4.5 | **C5** | Authoring brief §A; `.agents/TODO.md` TASK-018 |
| §4.6 | **C6** | Authoring brief §A; `.agents/specs/GENERAL_SPECIFICATION.md` §4.2 FR-T7, §21.1 |
| §4.7 | **C7** | Authoring brief §A; `.agents/specs/GENERAL_SPECIFICATION.md` §10.4, §11.3 |
| §4.8 | **C8** | Authoring brief §A; `.agents/TODO.md` TASK-027 |
| §4.9 | **C9** | Authoring brief §A; `.agents/specs/GENERAL_SPECIFICATION.md` §12 |
| §4.10 | **C10** | Authoring brief §A; `.agents/specs/GENERAL_SPECIFICATION.md` §4.3 FR-A5 |
| §4.11 | **C11** | Authoring brief §A; `.agents/specs/GENERAL_SPECIFICATION.md` §15 |
| §5.1 | C1–C11 structural consequence | Authoring brief §C |
| §5.2 | C1–C11 | Authoring brief §C; `.agents/specs/GENERAL_SPECIFICATION.md` §9.3 |
| §5.3 | §3 framing | Authoring brief §B |
| §5.4 | §3.5, §11 | Authoring brief §C |
| §6.1–§6.5 | — (observed state) | Repository inspection; commands V-1…V-10; `pyproject.toml`; `.agents/state.json` |
| §6.6 | — (corrections) | Repository inspection vs authoring brief §D |
| §7.1 | C1–C11 | §4, §6 |
| §7.2 | Reference components | Authoring brief §C, §D |
| §8.1 | C6, §5.1 | `.agents/specs/GENERAL_SPECIFICATION.md` §9.2, §9.3, §9.4 |
| §8.2 | C4, C5, C8 | `.agents/TODO.md` TASK-018, TASK-027, TASK-031, TASK-032 |
| §8.3 | — (stale facts) | `.agents/specs/GENERAL_SPECIFICATION.md` §1.3, §23 |
| §9 | All open questions | `.agents/specs/GENERAL_SPECIFICATION.md` §21; authoring brief §D |
| §10.1 | C2, §5.1 | §6.4 |
| §10.2 | C1–C11 | §4 |
| §11 | — (boundaries) | Authoring brief §C, §D; `RULES.md` |

---

## 13. Revision 3 — repository re-baseline and architecture direction (2026-12-05)

> **Authority.** This section supplements the original contract and is authoritative where it corrects stale repository observations in §6/§7. It does not approve an implementation plan. C1–C11 and existing Q1–Q10 remain unchanged. The detailed folder map and internal contracts below remain subject to DEV review.

### 13.1 Repository baseline (FACT)

**[FACT]** Repository root is `D:\Projects\Python\Moka`; branch `dev`, HEAD `8c144e6`; `origin/dev` resolves to `8c144e612dd6ec7d6c37ed5d34250afc88e3c3dd63874f02e62b1d1afc4074b1`, matching local HEAD. This replaces rev. 2's stale `main` baseline.

**[FACT]** At the start of this task, the working tree contained DEV-owned, uncommitted changes: `.agents/TODO.md`, `.vscode/settings.json`, `pyproject.toml`, `uv.lock`; `tests/TestEmblading.py` was untracked. They were inspected and left unchanged. In particular, working-tree `pyproject.toml` adds `sentence-transformers>=6.3.0`; `uv.lock` reflects that dependency. During this task, this specification was updated and the Explorer produced `.agents/protocol/docs/codebase-explorer.json` plus `.agents/protocol/tasks/temp/moka-arch-reorg.json`; those two artifacts are currently untracked. Do not overwrite or discard the DEV's pre-existing work.

**[FACT]** `.agents/` is tracked and contains `TODO.md`, `state.json`, `specs/moka-architecture.md`, and `reviews/config-refactor-audit.json`. `.specify/` is absent; Spec Kit is not initialized. No Spec Kit command was run.

**[FACT]** Toolchain: `.venv` Python 3.14.3; PATH `python` is Python 3.14.7 from msys64; uv 0.12.8. `pyproject.toml` declares Python `>=3.14`, uv_build, and the console script `moka = "moka.Main:main"`.

### 13.2 Current source state (FACT; replaces stale §6/§7 observations)

Current package tree under `src/moka/`:

```text
Main.py
config/ConfigResolver.py
config/models/{GlobalConfig,ResolvedConfig}.py
domain/enums/{Categories,Priority,State}.py
domain/exceptions/{FileAlreadyExistsError,InvalidPathError,NotAFileError}.py
domain/interfaces/Config.py
domain/models/{Project,Task}.py
infra/embeddings/EmbeddingService.py
infra/persistence/RegisteryService.py
runtime/MokaAplication.py
services/config/ConfigService.py
services/search/SearchEgine.py        # empty
services/tasks/TasksService.py        # empty
```

**[FACT]** No `core/` or `Bootstrap.py`, and no concrete Qdrant/vector/index implementation, exists. The directories `adapters/cli/`, `adapters/mcp/`, `services/projects/`, and `infra/indexes/` exist but are empty. `__pycache__/` directories are runtime artifacts, not source modules.

| Module | Verified responsibility/state |
|---|---|
| `Main.py` | Calls `ConfigService.load_global()` then `MokaAplication.initialize(config=...)`; no CLI argument dispatch. |
| `runtime/MokaAplication.py` | Dataclass singleton containing `GlobalConfig` and `Project | None`; `initialize/getInstance/getConfig/getProject`; no import-time config I/O. Its optional singleton project is incompatible with C3's explicit per-operation target. |
| `services/config/ConfigService.py` | Static global/project load, resolution and save; uses `RegisteryService`; rejects non-object JSON. |
| `config/ConfigResolver.py` | Pure precedence composition `defaults < global < project < CLI` into `ResolvedConfig`. |
| `GlobalConfig.py`, `ResolvedConfig.py` | Frozen dataclasses with data and `to_dict`; GlobalConfig has global/settings paths and performs no I/O itself. |
| `domain/interfaces/Config.py` | Abstract `Config.to_dict()` contract; its location remains Q4. |
| `Project.py` | Frozen identity (`name`, `path`) and `.moka` path properties. `tasks_path` points to aggregate `.moka/tasks.json`, conflicting with per-task JSON. |
| `Task.py` | Dataclass with task fields/properties; no serialization, revision, indexing metadata, claim identity or `content_hash`. Unused imports include `ast.Not`, `curses.noecho`, `pickle.NONE`, and `importlib.resources.read_text`. |
| `Categories.py`, `Priority.py`, `State.py` | Fixed enums: categories `BUG/FEATURE/FOR_DEV/FOR_AGENT`; priority only `NORMAL`; eight states including `COMPLETE` (not `DONE`). Categories conflict with C6's project-configurable requirement. |
| `RegisteryService.py` | Low-level file read/write; write uses same-directory temporary file, flush/fsync and `os.replace`. Cleanup catches only `OSError` (audit finding F-1). It is not a logical write coordinator. |
| `EmbeddingService.py` | Incomplete direct Sentence Transformers prototype: `encode(config)` lacks `self` and uses `config.model`; provider/service ownership is unresolved. |
| `SearchEgine.py`, `TasksService.py` | Empty files (0 bytes); do not populate merely to match a tree. |

**[FACT]** The project audit artifacts are the audit document `config-refactor-audit.md` under the `doc` audits directory and `.agents/reviews/config-refactor-audit.json`; their recorded result is APPROVED WITH MINOR ISSUES, findings F-1–F-8.

### 13.3 Verification evidence (FACT)

| Check | Result |
|---|---|
| `python -m compileall -q src tests` | **passed**, exit 0. |
| `.venv\Scripts\python.exe -m unittest discover -s tests -p "test_*.py"` | **passed**, 26/26 tests. |
| Default `python -m unittest discover -s tests` | **failed**, one import error: untracked `tests/TestEmblading.py` requires missing `numpy` under the PATH interpreter. Explorer also recorded that default discovery with `.venv` advances past NumPy but fails on missing `onnxruntime`. This is a DEV working-tree script, not evidence of a product test failure. |
| `uv build --offline` | **passed**, source distribution and wheel built. |
| Imports of source modules | **failed for `moka.domain.models.Task` on Windows** with `ModuleNotFoundError: _curses` due to `from curses import noecho`; other checked imports succeeded. |
| Runtime import-time configuration I/O | **passed**: importing `moka.runtime.MokaAplication` succeeds without loading configuration. The old rev. 2 D-01 import-time I/O observation is resolved. |

**[FACT]** `compileall` does not execute imports and therefore does not detect the `Task.py` `_curses` failure. `Task.py` is DEV-owned learning-critical work (TASK-014 [H]); this architecture update does not alter it.

### 13.4 Re-evaluated C1–C11 compliance (FACT/INFERENCE)

| Decision | Current status | Assessment |
|---|---|---|
| C1 — Runtime coordinates complete operations | `Parcialmente compatível` | Runtime-like holder exists, but no operation coordination. |
| C2 — Runtime initializes before project discovery; no import-time config I/O | `Parcialmente compatível` | Import-time I/O is fixed; project discovery/operational context are absent. |
| C3 — Multi-project MCP; each operation explicitly targets a project | `Conflitante` | `MokaAplication` retains one optional singleton project; no operation surface or MCP exists. |
| C4 — Qdrant mode decided after prototype | `Estruturalmente compatível` | No Qdrant implementation commits to a mode; TODO TASK-032 says local server and conflicts at plan level. |
| C5 — One identifiable logical write coordinator per project | `Ausente` | No task persistence path/coordinator; `RegisteryService` is only file I/O. TASK-018 is a file-level concurrency policy, not this boundary. |
| C6 — Fixed states; project-configurable categories/tags | `Conflitante` | `State` is fixed as intended, but categories are hardcoded; state terminal label differs (`COMPLETE` vs product spec `DONE`). |
| C7 — Persist first, index immediately, manual recovery only | `Ausente` | No task persistence/indexing flow. |
| C8 — Index metadata in each task JSON | `Ausente` | No task JSON metadata; TASK-027 proposes aggregate metadata and conflicts with C8. |
| C9 — Single public search entry point | `Ausente` | `SearchEgine.py` is empty. |
| C10 — Preserve MCP-client executor identity | `Ausente` | No claim or MCP identity handling. |
| C11 — Command/argument CLI, not interactive menu | `Ausente` | `Main` is only a composition stub; no CLI adapter/commands. |

These statuses do not authorize implementation. In particular, C5/C7/C8 remain absent by design scope, not because atomic replacement provides those guarantees.

### 13.5 DEV-accepted architectural direction; detailed design remains open

**[DECISION — architectural direction accepted by DEV, 2026-12-05]**

- Moka is a **Modular Monolith + Layered Architecture**; no microservices and no full Microkernel adoption.
- Core is the execution-mechanism boundary. **Operation** is high-level intent; **Action** is bounded lower-level work. Runtime coordinates the complete operation; **OperationScheduler** controls execution/admission/concurrency. These are separate responsibilities.
- Services are Moka functional capabilities; Infrastructure supplies concrete technical implementations; Adapters translate CLI/MCP transport.
- Use `typing.Protocol` only across meaningful boundaries and place contracts near consumers (except Core execution contracts). No universal interface layer, root `ports/`, empty symmetry packages, or artificial inheritance.
- The detailed tree, signatures, internal contracts and exact class set remain subject to DEV review. This architectural direction is not implementation authorization.

**[PROPOSAL — folder map for DEV review, not settled]**

```text
moka/
├── adapters/{cli,mcp}/
├── core/{operations,actions,runtime}/
├── domain/{models,enums,exceptions}/
├── services/{config,projects,tasks,search,indexing,embeddings}/
├── infra/{persistence,embeddings,indexes}/
├── config/{models,ConfigResolver.py}
├── Bootstrap.py       # only if explicit composition justifies it
└── Main.py
```

Do not create every listed package now. This candidate omits current `domain/interfaces/` and leaves `ProjectContext` placement unresolved; it does not authorize moving `Config` (Q4).

**Operation / Action:** Operation carries high-level request intent; it must not absorb all rules, persistence and indexing. Action represents one bounded part of execution; an Operation may need several. **Q11 remains open:** declarative Action (description + resource/effect, executed by handler) vs executable Action (execution contract). Compare scheduler resource-conflict visibility, testability, dependency direction, infrastructure coupling, dependency representation, execution complexity and async compatibility. Immutable dataclass / structural Protocol shape is also undecided.

**Runtime / OperationScheduler:** Runtime owns sequence, project target/context, service composition and result/failure reporting. Scheduler admits operations, coordinates bounded concurrency/dependencies and per-project mutation serialization/backpressure; it must not implement business rules, read/write task JSON, rank search results, become a second Runtime, distributed workflow engine or daemon. Every operation explicitly identifies its project; no global active-project model.

**[UNKNOWN — Q12]** Whether OperationScheduler itself can provide C5's identifiable logical write-coordination boundary, or an additional boundary is required. Do not create a second `WriteCoordinator` automatically.

**[DECISION — configuration semantics reaffirmed by DEV, 2026-12-05]** Keep typed `GlobalConfig`; `ConfigService` loads project-local overrides from `Project.config_path` as plain data; do not create `ProjectConfig`; preserve `Defaults → GlobalConfig → Project-local data → CLI Overrides → ResolvedConfig`. Q4 continues to block relocating `Config`.

**Embeddings — PROPOSAL / Q16:** split `EmbeddingService` (only if it has meaningful application orchestration) → `EmbeddingProvider` contract → concrete Sentence Transformers provider in Infrastructure. If the current behavior is just a vendor wrapper, it may be an infrastructure provider without a Service wrapper.

**Search — DECISION C9:** `SearchService` remains the single public search entry point; lexical/vector retrieval may be internal. Ranking, score normalization and fusion stay open under Q2.

**Lifecycle/cache — DECISION direction:** no required daemon; CLI is short-lived, MCP is long-lived under its client; same conceptual Runtime. Load project config/resources lazily; process-local cache is disposable, not source of truth; no persistent JSON cache by default; no eager loading of all tasks or import-time config I/O.

**Persistence/concurrency — preserve C5/C7/C8:** JSON remains authoritative, one document per task at `.moka/tasks/<task-uuid>.json`; persist JSON first, attempt indexing immediately, record result in task metadata, no background worker/automatic retry; manual recovery. No new lock/IPC in this stage; `os.replace` is atomic replacement, not a transaction or lost-update guarantee. Do not add `lock: bool` to Task.

**[UNKNOWN]** Q13 idempotency-record storage/lifetime; Q14 revision/`expected_revision` protocol; Q15 concurrent CLI/MCP process coordination. Adapter-supplied idempotency keys should remain in the operation envelope, not Task absent a domain reason. Idempotency does not replace optimistic concurrency; a separate read and `os.replace` is not multiprocess compare-and-swap. An in-process lock does not coordinate processes.

### 13.6 Migration map (PROPOSAL; DEV approval required before source edits)

| Existing file | Candidate destination | Reason / dependencies | Behavior & compatibility | Tests / gate |
|---|---|---|---|---|
| `Main.py` | Keep `Main.py`, minimal entry point | Entry/composition; possibly delegates to Bootstrap | Keep `moka.Main:main` | `test_runtime.py`; no behavior change if only composition extraction |
| `runtime/MokaAplication.py` | Candidate `core/runtime/Runtime.py` | Runtime coordination; remove singleton active-project model for C3 | API behavior changes if singleton/getters removed; requires DEV approval | `test_runtime.py`; public/internal compatibility decision |
| `services/config/ConfigService.py` | Keep `services/config/` | Functional configuration capability | Preserve current load/resolve/save semantics | `test_config.py` |
| `config/ConfigResolver.py` | Keep `config/` | Pure precedence resolver | None; preserve precedence | `test_config.py` |
| `config/models/GlobalConfig.py` | Keep `config/models/` | Typed global model (approved) | None | `test_config.py` |
| `config/models/ResolvedConfig.py` | Keep `config/models/` | Effective config result | None | `test_config.py` |
| `domain/interfaces/Config.py` | Keep until Q4; no move approved | Current contract; moving may invert dependencies | None if kept; otherwise import/API impact | Config tests; Q4 gate |
| `domain/models/Project.py` | Keep `domain/models/` | Domain project identity; `.tasks/tasks.json` mismatch recorded, not migrated here | Do not change persistence paths/schema silently | Tests/import callers; C3/C5 and format gates |
| `domain/models/Task.py` | Keep `domain/models/` | Domain entity; human-owned TASK-014 | No schema/serialization change; do not clean imports in this refactor | Windows import currently fails; DEV-owned |
| `domain/enums/Categories.py` | Keep domain location pending config design | C6 requires project-configurable categories | Changing enum/API is behavior change; Q5/TASK-021 gate | Tests/callers must be inspected |
| `domain/enums/State.py` | Keep domain location | Fixed vocabulary C6 | `COMPLETE` vs `DONE` unresolved; no rename | Q5 gate |
| `domain/enums/Priority.py` | Keep pending decision | Current fixed `NORMAL`; configurability unknown | None absent explicit decision | No priority decision in C1–C11 |
| `infra/persistence/RegisteryService.py` | Keep `infra/persistence/` | Low-level I/O, not logical coordinator | Preserve atomic write behavior; no concurrency claim | `test_registry_service.py` |
| `infra/embeddings/EmbeddingService.py` | Keep until Q16; possible provider split | Vendor integration vs functional capability | Prototype repair is new behavior, not a move-only refactor | No current embedding unit tests |
| `services/search/SearchEgine.py` | Possible removal/replacement with `SearchService` later | Empty, no consumers; C9 public port not implemented | Deleting empty module can break external imports; confirm API consumers first | Search tests absent; DEV approval |
| `services/tasks/TasksService.py` | Possible removal/replacement later | Empty, no consumers | Deleting empty module can break external imports; confirm first | Task service tests absent; DEV approval |

No source file is moved, renamed, deleted or created by this specification. `documentation/codebase-explorer` produced a global report and task-context artifact before its session ended with a usage-limit error; both pass the local schema/freshness inspection. The report confirms no local consumers for `Task`, `EmbeddingService`, `SearchEgine` or `TasksService`. Its code/import findings remain useful because source files were not changed; its documentation/spec and worktree snapshot predates this revision and must not be reused for those fields without revalidation. External consumer completeness remains unknown.

### 13.7 Product-documentation reconciliation and planning conflicts

**[FACT]** `.agents/specs/GENERAL_SPECIFICATION.md` is the human-facing product specification and was not modified. The documentation writer is not permitted to write the `doc` directory; updating it requires the DEV to adjust permissions or edit it. Required reconciliation:

- §1.3 / §23: old repository layout/state; current source tree is lowercase; `tests/`, tracked `.agents/`, and `uv.lock` exist.
- §9.2: historical PascalCase layout; superseded by lowercase direction.
- §5.2: old `Project.categorys` description; current `Project` has `name` and `path` plus path properties.
- §19.3: “no tests/”; unittest tests exist (26 `test_*.py` cases pass in `.venv`).
- Status naming: product spec says `DONE`, code enum says `COMPLETE`; preserve as an unresolved divergence (Q5), do not silently choose.

**[FACT]** `.agents/TODO.md` conflicts requiring DEV resolution; neither this revision nor the agent edits the TODO:

- TASK-018: atomic-replace/no-lockfile does not itself establish C5 logical write coordination.
- TASK-027: aggregate `index/metadata.json` conflicts with C8 metadata in each task JSON.
- TASK-032: local Qdrant server conflicts with C4's undecided execution mode.

### 13.8 New open questions (Q1–Q10 preserved)

| ID | Question | Blocks |
|---|---|---|
| Q11 | Declarative vs executable Action; Operation immutability/Protocol shape | Core execution contract |
| Q12 | Can Scheduler be C5's per-project logical write boundary? | Scheduler/write coordination |
| Q13 | Idempotency record storage and lifetime | Duplicate side-effect semantics |
| Q14 | Task revision and `expected_revision` protocol | Optimistic concurrency |
| Q15 | Cross-process coordination for simultaneous CLI and MCP | Concurrency guarantees |
| Q16 | Whether embeddings warrant an application Service or only an infrastructure provider | Embedding boundary |
| Q17 | Final placement of Runtime/ProjectContext/Config contract; reconcile candidate tree with Q4 | Folder map and dependency direction |

### 13.9 Implementation gate

**[DECISION]** This document is not approval to modify production source. Before structural implementation, the DEV must approve the detailed folder map and migration table, and resolve any public contract, persistence format, concurrency guarantee or structural decision that the proposed moves require. Do not implement Scheduler internals, Action semantics, multiprocess locks/IPC, idempotency storage, task schema/revision, or search ranking without separate explicit approval.

---

## 14. Revision 4 — retrieval embeddings vs model-input embeddings (2026-12-10)

> **Authority.** This section supplements the implementation contract. It records a technical distinction and an unapproved proposal; it approves nothing, changes no C1–C11 decision, resolves no existing open question (Q1–Q17) and authorizes no implementation. The new open question Q18 is appended in §14.9.

**Provenance.** Technical discussion of 2026-12-10; tasks TASK-057 (feasibility research), TASK-058 (DEV decision on whether the initiative exists) and TASK-060 (this record) in `.agents/TODO.md`. The detailed feasibility report is expected under the `doc` research directory as moka-model-input-adapter-research.md; it is **pending** and may not exist yet, so every point that depends on it is marked UNKNOWN.

### 14.1 Two different embeddings (FACT)

**[FACT]** A **retrieval embedding** is the vector Moka produces through Sentence Transformers for semantic search, ranking and Qdrant named-vector retrieval (C9; product spec §11, §12, §13; weights title/description/requirements = 50/30/20). It is computed locally in Python and consumed only by vector search.

**[FACT]** A **model-input embedding** is a representation compatible with the input layer of a specific generative model. It is a different artifact from a retrieval embedding and is **not** interchangeable with it. **Equal dimensionality does not imply semantic compatibility**: a 384-dimensional retrieval embedding inserted into a model that accepts 384-dimensional input is not thereby functional.

### 14.2 Four layers that must not be confused (FACT)

The path `getTasks() → MCP → runtime → LLM` crosses four distinct layers:

1. **Structured JSON transport** — the MCP payload carries task data as JSON.
2. **Textual serialization in the prompt** — the harness/runtime renders that data as text the model tokenizes.
3. **Native numeric tensor** — a representation already in the model's input space.
4. **Model/backend-specific inference integration** — how a given inference backend accepts and processes such a tensor.

**[FACT]** MCP on its own eliminates neither tokenization nor the need to serialize task data as text, and it provides no universal API for injecting tensors. Layer 1 does not become layer 3 or 4.

### 14.3 PROPOSAL — model-input adapter (not approved)

**[PROPOSAL]** A possible future capability is an adapter in the path:

`Moka retrieval embedding → model adapter → compatible model input → inference backend`.

**[PROPOSAL]** A transformation of the form `V_target = W·V_source + b` is only a mathematical starting point, not a compatibility guarantee. It requires alignment/training and empirical validation; it is not a decision and not an implementation authorization.

**[PROPOSAL]** Any declared compatibility must identify three groups of fields:

- **source:** embedding provider, model, revision, dimensionality, normalization, embedding schema, field identity;
- **target:** generative model, revision, family, inference backend, expected dimensionality, tensor format, sequence semantics, auxiliary metadata;
- **adapter:** identifier, version, compatibility declaration, transformation method, training/alignment provenance, validation results.

**[FACT]** Changing the source or the target can invalidate the adapter.

### 14.4 Python × TypeScript boundary

**[DECISION — consistent with product spec §1, §3.2, §3.3]** Moka Core, Sentence Transformers, vector search and (possibly) adapter computation remain in Python. A harness plugin (TypeScript, OpenCode) is only an integration shim. Migrating Moka to JavaScript is not allowed; a mandatory daemon/service is not allowed; a mandatory inference provider is not allowed.

**[PROPOSAL / UNKNOWN]** If a harness plugin and the Moka Python core must communicate, the transport is an open decision: a local HTTP contract, JSON-RPC, or IPC/stdio. No transport is approved here.

### 14.5 Cost and tokens (UNKNOWN)

**[UNKNOWN]** Receiving embeddings does not imply lower billing. Prompt tokens, provider-billed tokens, actual sequence length, vector-payload size, context consumption, memory/compute requirements and latency are distinct quantities. **No savings percentage may be asserted without reproducible measurement.** No such measurement exists yet.

### 14.6 OpenCode integration (UNVERIFIED)

**[UNKNOWN — UNVERIFIED]** Candidate integration points mentioned in the discussion — `ctx.aisdk.hook("language", ...)`, `LanguageModelV3`, AI SDK integration, request interception — are **not verified in this environment**. Verifying them requires pinning the OpenCode version/commit, reading the real hook contract, and confirming whether a non-textual payload survives the full cycle (streaming, tools, structured messages). A plugin hook does not create vector-input support in a provider that does not implement it.

### 14.7 Architectural constraints (mandatory)

**[DECISION — restating existing constraints]** None of the following may be violated by this initiative:

- no migration of Moka to JavaScript;
- no mandatory dependency on OpenCode;
- no mandatory inference provider;
- no automatic training and no unapproved fine-tuning;
- no injection based on equal dimensionality alone;
- no raw embedding arrays in ordinary MCP responses (AC-22 is preserved);
- no change to the authoritative persistence model;
- no speculative microservices and no mandatory daemon;
- nothing in this section may be implemented without an explicit DEV decision.

### 14.8 Moka operating model (FACT)

**[FACT]** Moka is a local-first task-management system written in Python. It is not an agent, not an LLM orchestrator and not an inference engine. The CLI and the MCP server use the same core/services. External harnesses (OpenCode, Codex, Claude, any MCP client) execute the work. Embeddings and Qdrant are derived and reconstructible; JSON is the source of truth; persistence precedes indexing. The semantic-search requirement remains valid and is independent of this adapter initiative.

### 14.9 New open question

| ID | Question | Blocks |
|---|---|---|
| Q18 | Whether a model-input adapter exists in Moka at all, and if so: ownership, supported models/backends, source/target compatibility contract, transport, fallback behavior, and cost-measurement methodology (see TASK-058). | Any adapter implementation; TASK-058 (DEV decision). |

**End of document.** Draft for DEV review. It records approved decisions and architectural direction; it approves nothing itself and authorizes no code change.
