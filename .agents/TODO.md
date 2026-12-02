# TODO — Moka

> **Fonte do plano:** MOKA — Master Specification v0.2 (§22 Development Roadmap,
> §23 Engineering Rules, §24 Open Architectural Decisions, §4 Architecture,
> §7 Task Schema) + MOKA — Project Context Brief (§17 Important Unresolved
> Decisions). Criado pelo task-scheduler em 2026-12-02.
>
> **Estado do repositório na criação (verificado):** esqueleto uv
> (`pyproject.toml` 0.1.0 com descrição placeholder e sem campo `license`,
> `.python-version` = 3.14, sem `uv.lock`), `LICENSE` GPL-3.0 completo,
> `README.md` stub, código inicial em `src/moka/` (`__init__.py` main(),
> `apps/domain/` com Project/Tags/Categorys), `doc/arquiteture.drawio`,
> árvore git limpa (exceto `doc/GENERAL_SPECIFICATION.md` untracked, de outro
> agente em paralelo), 3 commits. Não existiam `TODO.md`, `tests/`, `.agents/`
> nem `docs/` — este é o primeiro plano.
>
> **Convenção do projeto:** documentação humana em `doc/` (singular);
> gestão de agente em `.agents/` (AGENTS.md §16 — este arquivo).
> **NOTA:** allowlist do `task-scheduler` ajustado e APLICADO pelo DEV em
> 2026-12-02 (`docs/TODO*.md` → `.agents/TODO*.md`; o deny em `.agents/**`
> permanece para o resto, com exceções apenas para `TODO*.md` e
> `state.json`). Backlog canônico: `.agents/TODO.md` — convenção do
> projeto = `doc/` (humano) × `.agents/` (agente).
> **Regra de sequência (§22):** persistência núcleo (Fase 2) precede busca
> avançada (Fases 5–7). A ordem exata pode ser ajustada por dependências.

## Standing Constraints (§23 — aplicam a TODAS as tasks)

1. Inspeccionar antes de modificar; preservar comportamento existente que
   funciona; seguir a arquitetura (§4); mudanças pequenas e revisáveis.
2. Sem abstrações especulativas nem dependências desnecessárias; domínio
   independente de infraestrutura; anotações de tipo explícitas; validação
   nas fronteiras; erros explícitos e acionáveis.
3. Testes alinhados ao comportamento real (§21); documentar decisões
   arquiteturais relevantes.
4. **Proibido:** persistência SQL · integração Git · serviços de IA remotos
   obrigatórios · daemon obrigatório · LLM/generative AI no registro básico
   de tasks · rebuild automático de índices · mudança de licença sem
   autorização · inventar soluções para decisões arquiteturais abertas (§24).
5. Nunca descartar silenciosamente documento de task original; escrita de JSON
   com sucesso nunca prova que indexação vetorial também sucedeu (§16.2/§20).

## Legenda

- `[H]` = humano (DEV) · `[A]` = agente · `[S]` = compartilhado (split
  explícito em cada task).
- `[BLOCKED]` = decisão pendente do DEV (seção Blocked); dependentes ficam
  aguardando via `Depends on`.
- Prioridade: `HIGH` / `MEDIUM` / `LOW`.
- `[S]` = implementação compartilhada: DESIGN/APROVAÇÃO com o DEV,
  implementação e testes com o AGENT, salvo reivindicação explícita do DEV.
  Nenhuma task `[H]` é convertida silenciosamente em `[A]`.
- Tasks sem dependência comum podem executar em paralelo (§ RULES:
  Parallelism); nunca em escopos mutáveis conflitantes.

---

## Human

- [ ] [H][HIGH] (DEV) TASK-014 — Fase 2: Definir modelos de domínio Task e
  Project (§7.4)
  - Learning Value: HIGH (domain modeling)
  - Agent Suitability: SUPPORT_ONLY (revisão, testes, validação)
  - Contexto: schema inicial §7.4 — id UUID, title, description, status,
    priority, category, tags, dependencies, subtasks, assignee, claimed_by,
    requirements, created_at, updated_at, content_hash SHA-256; SEM
    Acceptance Criteria. Campo `category`/`tags` deve aceitar catálogos
    configuráveis por projeto (§7.4), não enums fixos de código.
  - Depends on: TASK-002 (framework de validação), TASK-004 (versão de
    UUID — decisão), TASK-005 (schema de project.json — decisão)
  - Done when: modelos definidos com anotações de tipo explícitas, campos
    exatamente conforme §7.4, content_hash e timestamps computados
    automaticamente, e revisão/aprovação do DEV registrada; testes de
    modelo alinhados ao comportamento passam.

---

## Agent

- [ ] [A][HIGH] (AGENT) TASK-001 — Fase 1: Higiene do projeto (pyproject,
  uv.lock, README)
  - Learning Value: LOW · Agent Suitability: PREFERRED (tooling/dependency)
  - Contexto: esqueleto uv já existe (§3.1 exige `pyproject.toml` + `uv.lock`);
    esta task cobre apenas o restante. LICENSE já está correto (GPL-3.0) —
    não alterar.
  - Depends on: None
  - Done when: `description` deixa de ser placeholder; campo `license` =
    `GPL-3.0-or-later` presente (§25); `uv.lock` gerado e commitado;
    `uv sync` e `uv run moka` funcionam; README deixa de ser stub com
    propósito mínimo e comando de execução; nenhum comportamento de código
    alterado; sem dependências novas além das justificadas.

- [ ] [A][MEDIUM] (AGENT) TASK-003 — Fase 1: Validar compatibilidade
  Python 3.14 × torch/sentence-transformers
  - Learning Value: LOW · Agent Suitability: PREFERRED (research/validation)
  - Contexto: UNKNOWN a validar, NÃO é decisão — requires-python >= 3.14
    convive com a stack de embeddings da Fase 5.
  - Depends on: None (paralela)
  - Done when: evidência reproduzível apresentada ao DEV (instalação/import
    real em 3.14 ou matriz de suporte oficial do pacote) com veredito
    compatível/incompatível; se incompatível, escalonar como nova decisão
    `[H][BLOCKED]` — NUNCA rebaixar Python nem trocar stack silenciosamente.

- [ ] [A][MEDIUM] (AGENT) TASK-007 — Fase 1: Executar reorganização
  aprovada para a estrutura §4.2
  - Learning Value: LOW · Agent Suitability: PREFERRED (mechanical rename/move)
  - Contexto: spec proíbe reorganização silenciosa (Context Brief §1.2);
    mover `src/moka/apps/domain/` para `src/moka/{Ports,Services,Domain,
    Infrastructure,Runtime,Config}` SOMENTE após plano aprovado.
  - Depends on: TASK-006 (decisão de timing/plano)
  - Done when: estrutura resultante corresponde a §4.2 (ou variante aprovada
    pelo DEV); imports corrigidos; `uv run moka` continua funcionando;
    nenhum comportamento alterado; nenhum diretório vazio criado além do
    plano aprovado.

- [ ] [A][MEDIUM] (AGENT) TASK-030 — Fase 5: Avaliar modelos de embedding
  locais
  - Learning Value: LOW · Agent Suitability: PREFERRED (research)
  - Contexto: §14.1 — modelo pequeno, CPU, local, sem API remota, sem
    fine-tuning; multilingual E5 é candidato a avaliar; modelo final NÃO é
    escolhido aqui.
  - Depends on: TASK-003
  - Done when: comparação entregue ao DEV com evidência por candidato
    (tamanho, dimensionalidade, multilinguismo, desempenho CPU, licença) e
    recomendação — seleção final fica para TASK-031.

- [ ] [A][MEDIUM] (AGENT) TASK-037 — Fase 6: Estudar BM25 e comparar
  abordagens de indexação léxica
  - Learning Value: LOW · Agent Suitability: PREFERRED (research)
  - Contexto: §15.2 — candidatos: índice invertido custom, BM25, indexação
    de texto do Qdrant, sparse vectors, outras soluções locais. PROIBIDO
    introduzir SQL/FTS5 só para full-text search.
  - Depends on: None (paralela às Fases 1–5)
  - Done when: estudo com trade-offs e alternativas entregue ao DEV
    (persistir em `doc/` só se o DEV pedir), cobrindo explicitamente a
    pergunta "Qdrant vs implementação local separada" (Context Brief §17.6)
    — seleção fica para TASK-038.

- [ ] [A][MEDIUM] (AGENT) TASK-040 — Fase 7: Experimentos de ranking
  (campos ausentes, calibração de score, fusão léxica+semântica)
  - Learning Value: LOW · Agent Suitability: PREFERRED (experiments)
  - Contexto: §14.4 exige validação experimental de tratamento de campos
    ausentes e calibração; §15.3 avalia RRF como candidato. NÃO decidir a
    política aqui — só produzir evidência.
  - Depends on: TASK-036, TASK-039
  - Done when: experimentos executados em datasets de teste representativos
    com resultado comparável por estratégia (incl. RRF vs alternativas e
    cenários com campos ausentes) entregues ao DEV; método documentado.

---

## Shared

- [ ] [S][HIGH] (SHARED) TASK-008 — Fase 1: Estabelecer logging e
  tratamento de erros
  - Split: DEV define/aprova taxonomia de erros; AGENT implementa logging
    configurável e erros explícitos/acionáveis (§20) + testes.
  - Depends on: TASK-002
  - Done when: convenção de erros documentada e aprovada; falhas de
    entrada/sistema produzem mensagens explícitas e acionáveis; logging
    inicializado pelo runtime sem daemon; testes passam.

- [ ] [S][HIGH] (SHARED) TASK-009 — Fase 1: Criar contratos de configuração
  (camada Config)
  - Split: DEV aprova o contrato; AGENT implementa definições e carga de
    config app-level e project-level (§4.3 Config) + testes.
  - Depends on: TASK-005 (decisão de schema), TASK-006 (decisão de
    estrutura/timing)
  - Done when: contratos de config existem na localização aprovada, carga
    validada na fronteira (§23.8), schema versionado conforme decisão, e
    aprovação do DEV registrada; testes de validação de config passam.

- [ ] [S][MEDIUM] (SHARED) TASK-010 — Fase 1: Definir project discovery
  (busca de `.moka/` no diretório atual e pais)
  - Split: DEV aprova comportamento; AGENT implementa + testes E2E de
    descoberta (§21).
  - Depends on: TASK-005 (schema de project.json para reconhecer/validar
    `.moka/`)
  - Done when: descoberta on-demand acha `.moka/` subindo a árvore de
    diretórios; ausência de projeto gera erro explícito; registro global
    NÃO é escopo aqui (TASK-012); testes de descoberta passam.

- [ ] [S][MEDIUM] (SHARED) TASK-012 — Fase 1: Implementar registro global
  de projetos (workspace)
  - Split: DEV aprova semântica; AGENT implementa add/list/resolve + testes.
  - Depends on: TASK-011 (decisão de schema do registry), TASK-010
  - Done when: projetos podem ser registrados, listados e resolvidos de
    fora dos repositórios; workspace NÃO duplica documentos de projeto
    (`.moka/` continua autoritativo, §6.2); testes passam.

- [ ] [S][HIGH] (SHARED) TASK-013 — Fase 1: Definir bootstrap e
  inicialização do runtime
  - Split: DEV aprova design do composition root; AGENT implementa + testes.
  - Depends on: TASK-008, TASK-009, TASK-010
  - Done when: bootstrap compõe dependências conforme §4.4 (inversão nas
    fronteiras de infra); runtime inicializa on-demand, executa a operação
    e encerra sem daemon (§5.1); sem lógica de domínio/infra duplicada no
    runtime; testes de inicialização passam.

- [ ] [S][MEDIUM] (SHARED) TASK-015 — Fase 2: Tratar status e priority
  (estados padrão e transições)
  - Split: DEV aprova modelo de transições; AGENT implementa + testes.
  - Depends on: TASK-014, TASK-005 (config de workflow por projeto, §7.2)
  - Done when: estados padrão CAPTURED/PLANNING/READY/IN_PROGRESS/BLOCKED/
    REVIEW/DONE/CANCELLED implementados; priority opcional tratada;
    transições inválidas rejeitadas com erro explícito; testes de
    transição passam.

- [ ] [S][HIGH] (SHARED) TASK-016 — Fase 2: Implementar persistência JSON
  (um documento por task)
  - Split: DEV aprova contrato de storage; AGENT implementa + testes
    unitários e de integração.
  - Depends on: TASK-014, TASK-005 (decisão), TASK-002 (framework de
    validação)
  - Done when: cada task persiste como documento JSON independente por
    UUID em `.moka/tasks/`; schema versionado; validação ANTES da escrita;
    documento inválido rejeitado com erro explícito; identificadores
    estáveis preservados; NENHUMA persistência SQL introduzida; testes
    §21 (JSON persistence, schema validation) passam.

- [ ] [S][HIGH] (SHARED) TASK-017 — Fase 2: Implementar persistência
  atômica
  - Split: DEV aprova mecanismo; AGENT implementa + testes de concorrência
    de escrita.
  - Depends on: TASK-016
  - Done when: substituição atômica de JSON (sem arquivo parcial visível);
    falha de escrita não descarta nem corrompe documento original (§20);
    duplicação acidental de documentos prevenida; integridade por
    content_hash verificada; testes de escrita atômica passam. Trava de
    processo concorrente é escopo de TASK-018/TASK-026, não aqui.

- [ ] [S][MEDIUM] (SHARED) TASK-019 — Fase 2: Implementar histórico
  básico de eventos (JSONL)
  - Split: DEV aprova escopo de eventos; AGENT implementa + testes.
  - Depends on: TASK-016
  - Done when: `.moka/history/events.jsonl` registra apenas eventos de
    ciclo de vida (criação, mudança de status, assignment, claim/release,
    conclusão, cancelamento); NÃO persiste conversas/transcrições (§10);
    append tolerante a falha parcial; testes passam.

- [ ] [S][HIGH] (SHARED) TASK-020 — Fase 2: Implementar validação de tasks
  (fronteiras)
  - Split: DEV aprova regras; AGENT implementa + testes.
  - Depends on: TASK-014, TASK-015, TASK-002
  - Done when: todos os casos §20 aplicáveis a fronteira são rejeitados com
    erro explícito e acionável (JSON inválido, schema inválido, UUID
    duplicado, dependências ausentes, ciclo, transição inválida); testes
    unitários de validação passam.

- [ ] [S][MEDIUM] (SHARED) TASK-021 — Fase 2: Migrar enums hardcoded de
  Tags/Categorys para catálogos configuráveis por projeto (reconciliação)
  - Split: DEV decide/aprova o design de catálogo config-driven (domain
    design); AGENT executa a migração mecânica + testes após aprovação.
  - Contexto: código atual usa `Categorys`/`Tags` fixos com identificadores
    errados (`Categorys`, `PERFORMACE`) vs §7.4 (categories/tags controlados
    por configuração do projeto, validação enum-like sem modificar
    source-code). Valores atuais (Bug, Feature, For Dev, For Agent, Docker,
    Performace) viram defaults/exemplo de config.
  - Depends on: TASK-005 (decisão de config schema), TASK-014
  - Done when: nenhum valor de category/tag é fixado em código-fonte;
    validação enum-like vem da config do projeto; identificadores
    errados corrigidos; comportamento preservado; testes passam; design
    aprovado pelo DEV registrado antes da migração.

- [ ] [S][HIGH] (SHARED) TASK-022 — Fase 3: Implementar criação e
  atualização de tasks (quick capture, estruturada, incremental)
  - Split: DEV aprova contrato dos serviços; AGENT implementa + testes.
  - Depends on: TASK-014, TASK-016, TASK-017, TASK-019, TASK-020
  - Done when: os três métodos §7.3 funcionam nos serviços (add mínimo,
    create com campos explícitos, update que enriquece depois); nenhuma
    operação consome LLM/tokens (§7.3, §23.17); persistência antecede
    qualquer indexação; testes dos 3 métodos passam.

- [ ] [S][HIGH] (SHARED) TASK-023 — Fase 3: Implementar subtasks e
  dependências
  - Split: DEV aprova regras; AGENT implementa + testes.
  - Depends on: TASK-022, TASK-020
  - Done when: subtasks e dependências são opcionais (task independente por
    padrão, §7.1); referências UUID íntegras; ciclo de dependências
    detectado e rejeitado; descomposição não exige hierarquia; testes de
    regras de dependência passam.

- [ ] [S][MEDIUM] (SHARED) TASK-024 — Fase 3: Implementar workflows de
  projeto (transições configuráveis)
  - Split: DEV aprova semântica de workflow; AGENT implementa + testes.
  - Depends on: TASK-015, TASK-009, TASK-005
  - Done when: projeto pode customizar estados e transições válidas via
    config; transições configuradas são validadas na carga (§7.2); padrão
    continua funcionando sem config custom; testes passam.

- [ ] [S][HIGH] (SHARED) TASK-026 — Fase 3: Implementar assignment e
  reservation (claim/release/lease)
  - Split: DEV aprova modelo de concorrência; AGENT implementa + testes de
    conflito.
  - Depends on: TASK-022, TASK-019, TASK-018 (decisão de locking),
    TASK-025 (decisão de lease)
  - Done when: `assignee` (responsável) separado de `claimed_by`
    (executor); reserva exclusiva por padrão (§9.1); claim/release,
    detecção de conflito, expiração e recuperação de claim expirado
    funcionam; colaboração múltipla só explícita (§9.2); sem lost updates
    entre processos (§9.4); testes dos cenários 12–13 (§21) passam.

- [ ] [S][HIGH] (SHARED) TASK-028 — Fase 4: Definir contratos de indexação
  e implementar content hashing/deteção de mudanças
  - Split: DEV aprova contratos; AGENT implementa + testes.
  - Depends on: TASK-027 (decisão de formato), TASK-014
  - Done when: contratos de indexação definidos (fronteira Services ↔
    Infrastructure, §4.4); SHA-256 distingue mudança de conteúdo pesquisável
    (title/description/requirements) de mudança só de metadata (§12.4);
    mudança de metadata NÃO dispara regeneração de embeddings; testes
    passam.

- [ ] [S][HIGH] (SHARED) TASK-029 — Fase 4: Implementar índice de metadata,
  reconstrução manual e validação de consistência
  - Split: DEV aprova formato operacional; AGENT implementa + testes.
  - Depends on: TASK-028, TASK-016
  - Done when: índice de metadata derivado é reconstruível 100% dos
    documentos JSON autoritativos; `index status` e `index rebuild`
    (escopo de serviço) funcionam — apenas MANUAL, sem rebuild automático
    (§16.3, §23.18); consistência índice×JSON validada e drift reportado;
    dados derivados nunca viram fonte autoritativa; testes passam.

- [ ] [S][HIGH] (SHARED) TASK-033 — Fase 5: Implementar provider de
  embeddings Sentence Transformers
  - Split: DEV aprova contrato; AGENT implementa + testes.
  - Depends on: TASK-031 (decisão de modelo), TASK-009
  - Done when: embeddings gerados localmente em CPU via Sentence
    Transformers com modelo aprovado; config global com override por
    projeto (provider, model id, revision, dims, distância, normalização,
    embedding schema version — §14.2); embeddings separados para
    title/description/requirements (§14.3); sem API remota, sem
    fine-tuning; testes do provider passam.

- [ ] [S][HIGH] (SHARED) TASK-034 — Fase 5: Implementar integração Qdrant
  (named vectors e filtros)
  - Split: DEV aprova contrato do adapter; AGENT implementa + testes de
    integração.
  - Depends on: TASK-031, TASK-032 (decisão de modo), TASK-033, TASK-028
  - Done when: um Point por task com named vectors `title`,
    `description`, `requirements`; payload mínimo (task_id, project_id,
    metadata de indexação — sem duplicar documento completo, §13.2);
    filtro por projeto impede vazamento entre projetos (§13.3); contrato
    Storage/VectorStore independente do modo de execução (§13.4); testes
    de integração Qdrant passam.

- [ ] [S][HIGH] (SHARED) TASK-035 — Fase 5: Implementar pipeline de
  ingestão vetorial com validação
  - Split: DEV aprova regras de validação; AGENT implementa + testes.
  - Depends on: TASK-034, TASK-017, TASK-016
  - Done when: os 10 itens de validação §12.2 executam ANTES do Qdrant
    (UUID, identidade do projeto, campos pesquisáveis, nomes/dimensões de
    vetores, valores numéricos finos, identidade do modelo, tipos de
    payload, metadata obrigatória); persistência JSON ANTES de indexar
    (§12.3); falha de embedding/Qdrant preserva JSON, reporta falha e
    marca estado de indexação — nunca sync completo silencioso (§16.2);
    testes dos cenários 9–10 (§21) passam.

- [ ] [S][MEDIUM] (SHARED) TASK-036 — Fase 5: Implementar núcleo de
  busca vetorial (scores por campo + filtros)
  - Split: DEV aprova apresentação de relevância; AGENT implementa + testes.
  - Contexto: agregação com pesos fixos 50/30/20 e política de campos
    ausentes/calibração ficam para TASK-041/TASK-042 — decisões abertas
    (§24) não podem ser inventadas aqui.
  - Depends on: TASK-034
  - Done when: busca retorna identificadores de task + scores por campo
    com filtros de metadata; raw de embeddings nunca é exposto (§17.3);
    busca por projeto isolada; testes de recuperação passam.

- [ ] [S][HIGH] (SHARED) TASK-039 — Fase 6: Implementar busca léxica
  independente
  - Split: DEV aprova integração; AGENT implementa + testes de qualidade.
  - Depends on: TASK-038 (decisão de implementação aprovada)
  - Done when: busca léxica funciona INDEPENDENTEMENTE da vetorial (§15);
    implementação exatamente a aprovada em TASK-038 (nada de SQL/FTS5);
    testes de qualidade de recuperação executados e passando; mecanismo
    permanece separado e substituível.

- [ ] [S][HIGH] (SHARED) TASK-042 — Fase 7: Implementar agregação
  léxica+semântica e roteamento adaptativo determinístico
  - Split: DEV aprova política final; AGENT implementa + testes.
  - Depends on: TASK-041 (decisão de política), TASK-036, TASK-039
  - Done when: fusão híbrida implementa exatamente a estratégia aprovada
    (ex.: RRF se aprovado) com pesos de campo fixos 50/30/20; tratamento
    de campos ausentes conforme política aprovada; roteamento adaptativo
    determinístico e inspecionável, SEM LLM (§15.4); comparação de
    qualidade léxica vs semântica vs híbrida em datasets registrada;
    testes passam.

- [ ] [S][MEDIUM] (SHARED) TASK-044 — Fase 8: Completar comandos do CLI
  - Split: DEV revisa/aprova sintaxe final; AGENT implementa + testes E2E.
  - Contexto: §19 — grupos `project` (add/list/show/remove), `task`
    (add/create/list/show/search/update/claim/release/complete), `index`
    (status/rebuild); sintaxe final sujeita a refinamento com o DEV.
  - Depends on: TASK-002 (framework de CLI), TASK-022, TASK-026, TASK-029,
    TASK-042
  - Done when: todos os comandos §19 funcionam; apresentação completa e
    resumida disponível (§17.2); `index rebuild` é manual; nenhuma
    operação exige daemon ou LLM; sem arrays brutos de embedding na saída;
    revisão de sintaxe pelo DEV registrada; testes E2E de CLI (§21)
    passam.

- [ ] [S][HIGH] (SHARED) TASK-045 — Fase 8: Implementar servidor MCP,
  tools e identificação de harness
  - Split: DEV aprova contratos das tools; AGENT implementa + testes de
    integração MCP.
  - Depends on: TASK-043 (decisão de schemas), TASK-022, TASK-026,
    TASK-042
  - Done when: servidor usa o MCP Python SDK oficial e expõe os serviços
    SEM duplicar regras de negócio (§18); tools aprovadas implementadas;
    identificação best-effort do client (nome+versão, fallback seguro,
    metadata nunca tratada como credencial — §8.2); CLI e MCP usam o
    mesmo Runtime/Services; testes de integração MCP passam.

- [ ] [S][HIGH] (SHARED) TASK-046 — Fase 8: Integração de reservação e
  busca nas duas ports + validação OpenCode/Codex
  - Split: DEV define critérios de aceitação de compatibilidade; AGENT
    executa cenários E2E e reporta evidência.
  - Depends on: TASK-044, TASK-045
  - Done when: cenários E2E §21 completos passam (descoberta, criação sem
    AI, claim exclusivo, recuperação de lease expirado, busca
    léxica/semântica/híbrida nos dois interfaces, reconstrução manual de
    índice); compatibilidade com OpenCode e Codex validada com evidência
    documentada; nenhuma regra §23 quebrada.

---

## Blocked

- [ ] [H][BLOCKED] (DEV) TASK-002 — Fase 1: Decidir adoção de tooling
  candidato (Typer, Pydantic, pytest, Ruff, Pyright)
  - Priority: HIGH
  - Contexto: §3 — "Typer, Pydantic, pytest, Ruff and Pyright are candidate
    implementation technologies. Their adoption should be justified during
    project initialization." Inclui explicitamente as decisões abertas
    "CLI framework" e "Data validation framework" (§24).
  - Depends on: None (paralela)
  - Done when: cada candidato tem veredito adotar/recusar COM justificativa
    registrado pelo DEV; framework de CLI (bloqueia TASK-044) e framework
    de validação de dados (bloqueia TASK-016) aprovados; nenhuma adoção
    silenciosa.

- [ ] [H][BLOCKED] (DEV) TASK-004 — Fase 2: Decidir versão de UUID
  - Priority: HIGH
  - Contexto: §7.4/§24 — "exact UUID version is not yet specified"; NÃO
    presumir v4 ou v7.
  - Depends on: None (paralela)
  - Done when: versão aprovada pelo DEV e registrada; bloqueia TASK-014.

- [ ] [H][BLOCKED] (DEV) TASK-005 — Fase 1–2: Decidir schema de
  project.json + schema de configuração por nível de projeto
  - Priority: HIGH
  - Contexto: cobre §24 "Project schema" + Context Brief §17.2 (project
    JSON) e §17.17 (project-level configuration schema), incluindo: campos
    de identidade, schema versioning, config de workflow/estados (§7.2),
    catálogos de category/tags (§7.4) e base para overrides de embedding
    (§14.2). NÃO inventar campos — decisão do DEV.
  - Depends on: None (paralela; TASK-004 pode ser decidida em conjunto)
  - Done when: schema completo aprovado pelo DEV e registrado; desbloqueia
    TASK-009, TASK-010, TASK-014, TASK-015, TASK-021, TASK-024.

- [ ] [H][BLOCKED] (DEV) TASK-006 — Fase 1: Decidir timing/plano da
  reorganização para a estrutura §4.2
  - Priority: MEDIUM
  - Contexto: código atual em `src/moka/apps/domain/` difere da estrutura
    pretendida `src/moka/{Ports,Services,Domain,Infrastructure,Runtime,
    Config}`; Context Brief §1.2 proíbe reorganizar código existente
    silenciosamente. Decisão: mover agora (Fase 1) ou adiar — e até quando.
  - Depends on: None (paralela)
  - Done when: DEV decide timing e aprova plano de movimentação; só então
    TASK-007 executa.

- [ ] [H][BLOCKED] (DEV) TASK-011 — Fase 1: Decidir schema do workspace
  registry (localização + formato)
  - Priority: MEDIUM
  - Contexto: §6.2 — "Exact registry location and schema remain open
    implementation decisions" (§24 Workspace registry; Context Brief
    §17.14).
  - Depends on: TASK-005 (identidade do projeto referenciada no registry)
  - Done when: localização e schema do registry aprovados pelo DEV;
    desbloqueia TASK-012.

- [ ] [H][BLOCKED] (DEV) TASK-018 — Fase 2–3: Decidir abordagem de file
  locking e modelo de acesso a dados concorrente
  - Priority: HIGH
  - Contexto: §9.4/§24 — atomic JSON replacement vs mecanismo de lock;
    Context Brief §17.11 (acesso seguro quando CLI e MCP operam
    simultaneamente) e §17.12 (locking e updates concorrentes). Deve
    cobrir JSON e, se aplicável, acesso simultâneo ao storage do Qdrant
    (relacionado a TASK-032).
  - Depends on: None (paralela)
  - Done when: mecanismo aprovado pelo DEV com justificativa; desbloqueia
    a garantia de concorrência de TASK-026.

- [ ] [H][BLOCKED] (DEV) TASK-025 — Fase 3: Decidir política de lease
  (duração, expiração, recuperação)
  - Priority: HIGH
  - Contexto: §9.3/§24 — "Exact lease durations remain configurable and
    undecided" (Context Brief §17.13). NÃO inventar default.
  - Depends on: None (paralela)
  - Done when: política (valores default + configurabilidade) aprovada
    pelo DEV; desbloqueia TASK-026.

- [ ] [H][BLOCKED] (DEV) TASK-027 — Fase 4: Decidir formato do índice de
  metadata e estado/recuperação de indexação
  - Priority: HIGH
  - Contexto: §11.1/§24 — "exact derived-index schema remains open";
    Context Brief §17.3 (metadata index representation) e §17.16 (index
    consistency and recovery metadata).
  - Depends on: None (paralela)
  - Done when: formato do índice + campos de estado de indexação
    aprovados pelo DEV; desbloqueia TASK-028.

- [ ] [H][BLOCKED] (DEV) TASK-031 — Fase 5: Selecionar modelo de embedding
  (identidade e configuração)
  - Priority: HIGH
  - Contexto: §14/§24 — "Embedding model: Under evaluation" (Context Brief
    §17.7). Evidência vem de TASK-030; a ESCOLHA é do DEV.
  - Depends on: TASK-030 (avaliação entregue)
  - Done when: modelo, revisão e parâmetros (dims, distância, normalização,
    embedding schema version) aprovados pelo DEV; desbloqueia TASK-033,
    TASK-034.

- [ ] [H][BLOCKED] (DEV) TASK-032 — Fase 5: Decidir modo de execução
  Qdrant (local embedded vs local server)
  - Priority: HIGH
  - Contexto: §13.4/§24 — "Requires validation"; deve considerar CLI e MCP
    acessando o mesmo banco simultaneamente (Context Brief §17.10) e não
    presumir que clientes independentes dividem storage com segurança.
    Agent Support: rodar a validação comparativa dos dois modos como
    evidência.
  - Depends on: None (paralela; validação de suporte pode correr antes)
  - Done when: evidência de validação dos dois modos entregue e modo
    final aprovado pelo DEV; desbloqueia TASK-034.

- [ ] [H][BLOCKED] (DEV) TASK-038 — Fase 6: Aprovar implementação de
  indexação léxica (seleção arquitetural explícita)
  - Priority: HIGH
  - Contexto: §22 Fase 6 exige "Select an implementation with explicit
    architectural approval"; §24 lexical indexing implementation = Open,
    BM25 = candidato não aprovado (Context Brief §17.4–17.6). Estudo vem
    de TASK-037; a APROVAÇÃO é do DEV — NUNCA converter sugestão em
    requisito.
  - Depends on: TASK-037 (estudo entregue)
  - Done when: abordagem (ex.: BM25, índice invertido, Qdrant text/sparse)
    aprovada explicitamente pelo DEV com justificativa; desbloqueia
    TASK-039.

- [ ] [H][BLOCKED] (DEV) TASK-041 — Fase 7: Aprovar política de ranking
  (campos ausentes, calibração de score, método de fusão)
  - Priority: MEDIUM
  - Contexto: §24 — "Missing-field ranking policy: Open" e "Vector score
    calibration: Requires experiments" (Context Brief §17.8–17.9); RRF é
    candidato a fusão (§15.3). Evidência vem de TASK-040; aprovação é do
    DEV.
  - Depends on: TASK-040 (experimentos entregues)
  - Done when: política de campos ausentes, calibração e método de fusão
    aprovados pelo DEV com base na evidência; desbloqueia TASK-042.

- [ ] [H][BLOCKED] (DEV) TASK-043 — Fase 8: Aprovar schemas/contratos
  exatos das tools MCP
  - Priority: HIGH
  - Contexto: §18/§24 — "Exact MCP tool schemas: Open" (Context Brief
    §17.15); candidatas: get_project_summary, search_tasks, get_task,
    get_ready_tasks, create_task, update_task, claim_task, release_task,
    complete_task, get_task_dependencies. Agent Support: rascunho de
    proposta; aprovação é do DEV.
  - Depends on: None (paralela)
  - Done when: contratos (nomes, parâmetros, formatos de resultado,
    sumário vs documento completo) aprovados pelo DEV; desbloqueia
    TASK-045.

---

## Completed

- _Nenhuma task concluída sob este TODO ainda. Estado baseline verificado
  na criação (ver cabeçalho); marcação exige evidência._

---

## Notas de contexto

- **Decisão fora do escopo do Moka:** "Git tracking policy for `.moka/`"
  (§24) é externa ao Moka — escolha do dono fora do sistema; sem task.
- **Sem tasks de prazo:** roadmap sem datas; ordem dada por dependências.
- **Regra crítica:** persistência núcleo (Fase 2: TASK-016/017) antecede
  qualquer busca avançada (Fases 5–7).
- **Paralelismo inicial seguro:** TASK-001, TASK-002, TASK-003, TASK-004,
  TASK-005, TASK-006, TASK-018, TASK-025, TASK-027, TASK-037 e TASK-043
  não têm dependências e podem iniciar em paralelo (escopos distintos).
- **Idempotência:** ao reexecutar o scheduler, atualizar esta task list
  existente — nunca duplicar IDs.
