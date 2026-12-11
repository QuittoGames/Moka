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

- [x] [A][HIGH] (AGENT) TASK-001 — Fase 1: Higiene do projeto (pyproject,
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
  - Concluída: `description` + `license` no `pyproject.toml`; README substituído
    por instruções mínimas de projeto/execução; `uv.lock` já existia coerente
    (`uv lock --check` exit 0). `uv sync`, `uv run moka` e suíte unitária
    passaram. A suíte: 31 testes, exit 0, após corrigir `Project.history_path`
    para `.moka/history/events.jsonl` conforme spec/teste. README/pyproject
    estão no commit `83224ca` feito pelo DEV; o executor não criou commit
    separado. Nenhuma dependência nova.

- [x] [A][MEDIUM] (AGENT) TASK-003 — Fase 1: Validar compatibilidade
  Python 3.14 × torch/sentence-transformers
  - Learning Value: LOW · Agent Suitability: PREFERRED (research/validation)
  - Contexto: UNKNOWN a validar, NÃO é decisão — requires-python >= 3.14
    convive com a stack de embeddings da Fase 5.
  - Depends on: None (paralela)
  - Done when: evidência reproduzível apresentada ao DEV (instalação/import
    real em 3.14 ou matriz de suporte oficial do pacote) com veredito
    compatível/incompatível; se incompatível, escalonar como nova decisão
    `[H][BLOCKED]` — NUNCA rebaixar Python nem trocar stack silenciosamente.
  - Concluída (research-agent): compatível em Python 3.14.3 win_amd64 com
    torch 2.15.0+cpu, sentence-transformers 6.3.0, transformers 5.26.0 e
    tokenizers 0.23.3; imports, operações locais e encode end-to-end passaram.
    PyPI e release notes do PyTorch corroboram wheels cp314-win. Sem mudança
    de arquivos do projeto.

- [ ] [A][MEDIUM] (AGENT) TASK-007 — Fase 1: Executar reorganização
  aprovada para a estrutura §4.2
  - Learning Value: LOW · Agent Suitability: PREFERRED (mechanical rename/move)
  - Contexto: spec proíbe reorganização silenciosa (Context Brief §1.2);
    mover `src/moka/apps/domain/` para `src/moka/{Ports,Services,Domain,
    Infrastructure,Runtime,Config}` SOMENTE após plano aprovado.
  - Depends on: TASK-006 (decisão registrada 2026-12-07: mover agora)
  - Done when: estrutura resultante corresponde a §4.2 (ou variante aprovada
    pelo DEV); imports corrigidos; `uv run moka` continua funcionando;
    nenhum comportamento alterado; nenhum diretório vazio criado além do
    plano aprovado.
  - Status: decisão TASK-006 aprova mover agora, mas ainda falta plano
    arquivo-a-arquivo conforme §4.2. O scheduler não retornou plano (falhas de
    invocação); nenhum arquivo foi movido. Não executar `git mv` sem evitar
    staging acidental das alterações existentes.

- [x] [A][MEDIUM] (AGENT) TASK-030 — Fase 5: Avaliar modelos de embedding
  locais
  - Learning Value: LOW · Agent Suitability: PREFERRED (research)
  - Contexto: §14.1 — modelo pequeno, CPU, local, sem API remota, sem
    fine-tuning; multilingual E5 é candidato a avaliar; modelo final NÃO é
    escolhido aqui.
  - Depends on: TASK-003
  - Done when: comparação entregue ao DEV com evidência por candidato
    (tamanho, dimensionalidade, multilinguismo, desempenho CPU, licença) e
    recomendação — seleção final fica para TASK-031.
  - Concluída (research-agent): E5-small e MiniLM multilíngue têm ~118M
    parâmetros, 384 dimensões e pesos FP32 ~470,64 MB; limites ST de 512 e
    128 tokens, respectivamente. Ambos declaram suporte a inglês/português.
    Benchmark CPU disponível é limitado a Apple M4/frases curtas em inglês
    (613 vs 612 frases/s), não extrapolável para Moka. Proposta: avaliar
    E5-small como candidato e manter MiniLM como baseline; decisão/modelo
    final permanece com DEV/TASK-031. §14.1 no contexto estava stale:
    embeddings estão em `doc/GENERAL_SPECIFICATION.md` §13.1/OD-07.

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
  - Status: não iniciada; bloqueada por TASK-036 pendente e TASK-039 ainda
    não implementada (depende da aprovação de implementação da TASK-038 após
    o estudo). TASK-037 foi excluída pelo DEV; nenhum experimento desta task
    foi executado.

- [x] [A][MEDIUM] (AGENT) TASK-050 — Embeddings: diagnosticar requisitos do
  backend ONNX do sentence-transformers (research)
  - Learning Value: LOW · Agent Suitability: PREFERRED (research)
  - Contexto: `tests/TestEmblading.py` (untracked) falha porque
    `backend="onnx"` + `provider="DmlExecutionProvider"` exige runtime ONNX
    ausente — verificado: `onnxruntime`/`optimum` NÃO estão no `uv.lock`
    nem no `.venv/Lib/site-packages`. NÃO alterar dependências aqui.
    Verificar: pacote correto para DML (`onnxruntime` vs
    `onnxruntime-directml`), se `optimum` é exigido pela
    sentence-transformers 6.3.0, disponibilidade de wheel cp314-win, e a
    alternativa torch (já instalada no `.venv`) que dispensa dependência
    nova.
  - Depends on: None (paralela a TASK-047)
  - Done when: relatório com opções (adicionar dependência / trocar backend
    para torch / manter como script manual) e trade-offs, com evidência
    (docs oficiais/PyPI), entregue ao DEV; ZERO alterações em
    `pyproject.toml`, `uv.lock` ou código.
  - Concluída (research-agent, read-only): DirectML é exposto por
    `onnxruntime-directml`; `backend="onnx"` exige Optimum + ONNX Runtime.
    `sentence-transformers 6.3.0` requer `transformers>=5,<6`, enquanto
    `optimum-onnx 0.1.0` requer `<4.58`, então o resolver uv não encontra
    solução. Wheels cp314-win existem; backend torch é suportado/default e
    está instalado. A alternativa `optimum==1.9.1` não teve compatibilidade
    de API validada. Relatório entregue; nenhuma dependência/arquivo alterado.

- [x] [A][MEDIUM] (AGENT) TASK-052 — Embeddings: executar a decisão da
  TASK-051 e validar o smoke test
  - Learning Value: LOW · Agent Suitability: PREFERRED (dependency/test)
  - Contexto: decisão DEV revisada após TASK-050: trocar o smoke test para
    backend torch; ajustar apenas `tests/TestEmblading.py`, sem dependências.
  - Depends on: TASK-051 (decisão revisada: torch) e TASK-050 (relatório)
  - Done when: `uv run python tests/TestEmblading.py` (ou comando
    equivalente decidido) executa sem erro de backend e imprime o embedding;
    alterações limitadas ao escopo autorizado pela decisão; nada fora do
    escopo decidido modificado.
  - Concluída (code-implementer): selecionado `backend="torch"` e removida
    a configuração ONNX/DirectML. Validação `uv run --no-sync python
    tests/TestEmblading.py`: passed, exit 0, embedding impresso; `git diff
    --check`: passed. Somente `tests/TestEmblading.py` alterado; sem
    stage/commit.

- [ ] [A][MEDIUM] (AGENT) TASK-057 — (RESEARCH) Viabilidade de entrada
  vetorial nativa em LLM: retrieval embedding × model-input embedding
  - Learning Value: MEDIUM · Agent Suitability: PREFERRED (research-only)
  - Contexto: pergunta surgida em discussão técnica (2026-12-10): tasks do
    Moka já possuem embeddings; seria possível enviá-los ao modelo sem
    serializar como texto? Investigar: (a) aceitação de vetores contínuos
    (`inputs_embeds` ou equivalente) por LLMs; (b) backends locais que
    expõem isso (transformers, vLLM, llama.cpp, TGI, SGLang) e suas
    restrições reais; (c) providers hospedados com capacidade equivalente;
    (d) alinhamento entre embeddings do Sentence Transformers (espaço de
    recuperação) e o espaço de entrada de um modelo generativo — projeção
    treinada, encoder/connector, soft prompts; mesma dimensão NÃO implica
    compatibilidade; (e) se OpenCode SDK v2 / plugins
    (`ctx.aisdk.hook("language", ...)`, `LanguageModelV3`) permitem payload
    não textual chegar ao backend sem serialização; (f) transporte entre
    plugin TypeScript e Moka Python (HTTP local, JSON-RPC, IPC/stdio); (g)
    contabilização de tokens/custo para entradas não textuais.
  - Depends on: None (paralela)
  - Proibido: implementar adapter, adicionar dependências, rodar
    fine-tuning, migrar Moka para JavaScript, criar daemon/serviço
    obrigatório, alterar código de produção, alterar specs ou este TODO.
  - Done when: relatório em
    `doc/research/moka-model-input-adapter-research.md` com
    FACT/INFERENCE/PROPOSAL/UNKNOWN por afirmação, matriz de
    compatibilidade (backend × suporte a entrada contínua × restrições ×
    evidência × confidence), respostas explícitas às sete alíneas e lista
    de UNKNOWNs com motivo; nenhuma mutação fora do relatório.

- [ ] [A][HIGH] (AGENT) TASK-059 — (DOCUMENTATION)(MIGRATION) Centralizar
  as especificações em `.agents/specs/`
  - Learning Value: LOW · Agent Suitability: PREFERRED (documentation move)
  - Contexto: DECISÃO DO DEV (2026-12-10): `.agents/specs/` passa a ser o
    local central e autoritativo das especificações do Moka. Migrar
    `doc/GENERAL_SPECIFICATION.md` →
    `.agents/specs/GENERAL_SPECIFICATION.md` preservando o conteúdo;
    consolidar duplicatas sem perder informação; atualizar referências ao
    caminho antigo em `.agents/specs/moka-architecture.md`, `README.md` e
    `.agents/state.json`; remover de `doc/` o que foi migrado (sem duas
    fontes de verdade); preservar o que NÃO é especificação (`doc/audits/`,
    relatórios, pesquisa). Artefatos históricos `.agents/protocol/**` e
    `.agents/reviews/**` citam o caminho antigo com números de linha e NÃO
    devem ser reescritos (snapshot histórico; regenerar via
    codebase-explorer).
  - Depends on: None
  - Não fazer: alterar decisões arquiteturais, converter propostas em
    decisões, modificar código-fonte, criar estrutura documental paralela.
  - Done when: `.agents/specs/GENERAL_SPECIFICATION.md` existe com conteúdo
    preservado; `doc/` contém apenas documentos não-especificação; busca
    por `doc/GENERAL_SPECIFICATION` retorna zero ocorrências em arquivos
    normativos/operativos (specs, README, TODO, state.json); `git status`
    sem remoções inesperadas.
  - Em execução (2026-12-10): `specification-engineer` nesta sessão.

- [ ] [A][MEDIUM] (AGENT) TASK-060 — (DOCUMENTATION) Registrar nas specs o
  conhecimento de embeddings de recuperação × entrada de modelo
  - Learning Value: LOW · Agent Suitability: PREFERRED (documentation)
  - Contexto: persistir, nas especificações canônicas, a distinção
    **retrieval embeddings** (Sentence Transformers + Qdrant; busca
    semântica; calculados em Python) × **model-input embeddings** (entrada
    de modelo generativo; dependente de modelo/revisão/backend). Registrar
    como PROPOSTA não aprovada: adapter de entrada de modelo com declaração
    de compatibilidade source/target; separação Python (cálculo/domínio) ×
    TypeScript (shim do OpenCode); as quatro camadas do caminho MCP (JSON
    estruturado → serialização textual no prompt → tensor numérico →
    integração de inferência); ausência de economia de tokens garantida; e
    manutenção de AC-22 (sem embeddings brutos em respostas MCP comuns).
  - Depends on: TASK-059 (local canônico das specs). TASK-057 alimenta a
    evidência; enquanto ausente, os pontos correspondentes ficam
    UNKNOWN/UNVERIFIED.
  - Done when: spec de produto e contrato de arquitetura registram a
    distinção, a proposta, as restrições (sem migração para JS, sem
    dependência obrigatória de OpenCode/provider, sem injeção por dimensão
    igual, sem daemon obrigatório) e a decisão aberta correspondente;
    propostas permanecem marcadas como não aprovadas; nenhuma decisão
    existente alterada.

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

- [x] [S][MEDIUM] (SHARED) TASK-049 — Workspace: validação da experiência
  Python no editor
  - Split: AGENT prepara checklist de validação e executa verificações
    automatizadas/CLI que não exigem GUI (JSON válido, caminhos existentes,
    `uv run python -c "import sentence_transformers"` etc.); DEV abre o
    VS Code e confirma: interpretador selecionado = `.venv`, terminal
    ativado com uv, Pylance resolve `src`, Test Explorer descobre e roda
    `tests/test_*.py`.
  - Contexto: `python.defaultInterpreterPath` só vale na primeira seleção —
    se o workspace já guardou outra escolha, o DEV precisa reselecionar
    via "Python: Select Interpreter".
  - **Status da parte AGENT (2026-12-05): VERIFICADA** — JSON válido;
    `uv run --no-sync` usa `D:\Projects\Python\Moka\.venv\Scripts\python.exe`;
    `python -m unittest discover -s tests -p 'test_*.py' -v` passou nos 26
    testes.
  - **Status da parte DEV (2026-12-07): CONCLUÍDA** — DEV confirmou que a
    validação manual do VS Code e do ambiente com uv rodou corretamente.
  - Depends on: TASK-048
  - Done when: checklist executado com resultado por item registrado
    (passou/falhou + evidência); qualquer falha vira nova task ou
    OUT-OF-SCOPE FINDING, nunca correção silenciosa fora de `.vscode`.

- [x] [S][HIGH] (SHARED) TASK-053 — Moka: interfaces do sistema de
  execução e de tasks (contract only)
  - Split: AGENT cria somente contratos de interface/tipo permitidos; DEV
    aprova o mapa/compatibilidade (TASK-056) e decide Q11 (TASK-054) e Q12
    (TASK-055) para os detalhes que dependem dessas decisões.
  - Learning Value: MEDIUM (contratos arquiteturais, mas a direção já é
    DECISION no spec §13.5) · Agent Suitability: ALLOWED (escopo mecânico
    e delimitado; as decisões de forma Q11/Q12 permanecem DEV-owned)
  - Ownership Reason: instrução explícita do DEV delimita "contract only";
    direção arquitetural aprovada (C1, C3, §13.5); Architectural Gate
    atendeu — Q11/Q12 extraídas como decisões do DEV (TASK-054/055) em
    vez de resolvidas pelo agente. Fallback de política: `policy-consultant`
    indisponível neste runtime — `task-scheduler-politic.md` aplicado
    inline.
  - Status 2026-12-08 (scheduler em fallback local após falha de provider do
    subagent): planejamento STANDARD revisado, sem alteração de código. A
    spec §13.9 e o Plan Approval Gate exigem aprovação explícita do mapa
    detalhado antes de criar contratos públicos (TASK-056). Q11 impede
    escolher o shape de Operation e, consequentemente, as assinaturas de
    Runtime/Scheduler que a referenciam; Q12 bloqueia SOMENTE a superfície
    de write-coordination do Scheduler. O runtime existente está em
    `src/moka/core/runtime/MokaAplication.py`; `TaskService` já existe em
    `src/moka/services/tasks/TasksService.py`, sem consumers locais
    encontrados, mas compatibilidade externa permanece UNKNOWN.
  - Decisão DEV 2026-12-08 (TASK-056): o contrato atual de `TaskService`
    está aprovado e a classe será concreta em sua implementação futura;
    NÃO convertê-la em Protocol e NÃO criar contrato paralelo. Os caminhos
    Core propostos ficam aprovados somente de forma condicional, sem
    resolver Q11/Q12 nem autorizar suas partes bloqueadas.
  - Subtasks:
    - TASK-053.1 [A] Definir o contrato de capacidades do TaskService perto
      de seu consumer, preservando o módulo e os nomes públicos existentes.
      Status: CONCLUÍDA pelo contrato já existente em `TasksService.py` e
      aprovado pelo DEV; nenhuma alteração de arquivo necessária.
    - TASK-053.2 [A] Definir os contratos Core de Operation/Action sem
      implementação. Status: CONCLUÍDA — `core/operations/Operation.py`
      define Structural Protocol com `project_target` explícito e genérico;
      `core/actions/Action.py` define o contrato executável aprovado em
      TASK-054. Nenhuma semântica de handler foi introduzida.
    - TASK-053.3 [A] Definir os contratos de coordenação de Runtime e
      OperationScheduler, mantendo suas responsabilidades separadas.
      Status: CONCLUÍDA — `core/runtime/Runtime.py` coordena o lifecycle;
      `core/runtime/OperationScheduler.py` cobre admission/concurrency/
      scheduling. Write-coordination permanece fora do contrato, sob Q12.
  - Contexto: spec `.agents/specs/moka-architecture.md` §4.1 (C1 Runtime
    coordena a sequência completa), §4.3 (C3 toda operação com projeto-alvo
    explícito, sem active-project implícito), §10.2 (FC-01 adapters só
    traduzem; FC-03 projeto-alvo explícito), §13.5 (Operation = intenção
    de alto nível; Action = trabalho limitado; Runtime ≠ OperationScheduler;
    Protocol só em fronteira real; contracts near consumers, exceto Core),
    §13.9 (detailed folder map e contratos públicos exigem aprovação DEV;
    nenhuma escrita antes de TASK-056).
  - Escopo candidato (válido somente após TASK-056): arquivos de
    contrato/tipos apenas em
    `src/moka/core/` (execution contracts de Operation/Action e contratos
    de Runtime/OperationScheduler) e em `src/moka/services/tasks/`
    (contrato de capacidades do TaskService), após investigar a colocação
    real no repositório; preservar contratos públicos e convenções de
    nomes existentes.
  - Escopo proibido: implementações concretas de Operation; Action
    handlers; implementação de Runtime ou Scheduler; persistência/
    indexação; repositórios/infra; mudar comportamento de Task ou
    Project; dependências novas; abstrações especulativas; OperationExecutor;
    pacote universal `domain/interfaces` (o `domain/interfaces/Config.py`
    existente permanece onde está — Q4); decidir Q11/Q12 silenciosamente;
    renomear, mover ou apagar arquivos existentes; tocar nas alterações
    já presentes no working tree.
  - Depends on: None para o escopo contract-only concluído. TASK-055
    permanece aberta exclusivamente para uma futura superfície de
    write-coordination do Scheduler, que não foi introduzida.
  - Done when: novos contratos importáveis; `python -m unittest discover
    -s tests -p 'test_*.py'` segue passando; toda Operation identifica
    explicitamente o projeto-alvo; Runtime e OperationScheduler com
    responsabilidades separadas; domain independente de infra/runtime;
    `typing.Protocol` apenas em fronteiras reais; sem herança artificial
    nem registro universal de interfaces; detalhes bloqueados por Q11/Q12
    REPORTADOS como decisão necessária ao DEV (marcados UNKNOWN, nunca
    inventados); nenhum arquivo existente renomeado/movido/deletado.
  - Concluída 2026-12-08: quatro contratos Core criados; `TaskService`
    preservado como contrato concreto atual aprovado. Imports via
    `uv run --no-sync python -c ...`: passed, exit 0. Suíte
    `uv run --no-sync python -m unittest discover -s tests -p 'test_*.py'`:
    31 testes passed, exit 0. `git --no-pager diff --check`: passed,
    exit 0. Fast Verify: PASS, sem findings. Q12 não foi decidida e
    nenhuma superfície de write-coordination foi criada.

---

## Blocked

- [ ] [H][BLOCKED][ADIADO] (DEV) TASK-002 — Fase 1: Decidir adoção de
  tooling candidato (Typer, Pydantic, pytest, Ruff, Pyright)
  - Priority: HIGH
  - Contexto: DEV decidiu "nada ainda" (2026-12-02). Sem ferramentas de dev
    agora; reabrir quando a Fase 1 exigir. Bloqueia TASK-044 (CLI) e
    TASK-016 (validação de dados) até decisão.
  - Depends on: None (paralela)
  - Done when: cada candidato tem veredito adotar/recusar COM justificativa
    registrado pelo DEV.

- [ ] [H][BLOCKED][ADIADO] (DEV) TASK-005 — Fase 1–2: Decidir schema de
  project.json + schema de configuração por nível de projeto
  - Priority: HIGH
  - Contexto: DEV decidiu "adiar" (2026-12-02). Fase 2 segue bloqueada até
    decisão do schema. NÃO inventar campos.
  - Depends on: None (paralela)
  - Done when: schema completo aprovado pelo DEV e registrado; desbloqueia
    TASK-009, TASK-010, TASK-014, TASK-015, TASK-021, TASK-024.

- [ ] [H][BLOCKED][ADIADO] (DEV) TASK-041 — Fase 7: Aprovar política de
  ranking (campos ausentes, calibração de score, método de fusão)
  - Priority: MEDIUM
  - Contexto: DEV decidiu "decidir na Fase 7" (2026-12-02). Evidência vem
    de TASK-040.
  - Depends on: TASK-040 (experimentos entregues)
  - Done when: política de campos ausentes, calibração e método de fusão
    aprovados pelo DEV com base na evidência; desbloqueia TASK-042.

- [ ] [H][BLOCKED][ADIADO] (DEV) TASK-043 — Fase 8: Aprovar schemas/contratos
  exatos das tools MCP
  - Priority: HIGH
  - Contexto: DEV decidiu "adiar Fase 8" (2026-12-02). Candidatas:
    get_project_summary, search_tasks, get_task, get_ready_tasks,
    create_task, update_task, claim_task, release_task, complete_task,
    get_task_dependencies.
  - Depends on: None (paralela)
  - Done when: contratos aprovados pelo DEV; desbloqueia TASK-045.

- [ ] [H][BLOCKED] (DEV) (DECISION) TASK-055 — Decisão Q12: Scheduler
  como fronteira de write-coordination (C5) ou fronteira adicional
  - Priority: MEDIUM
  - Contexto: spec §13.5 [UNKNOWN — Q12] — se o próprio OperationScheduler
    pode fornecer a fronteira lógica de escrita por projeto exigida pelo
    C5, ou se uma fronteira adicional é necessária. NÃO criar um segundo
    `WriteCoordinator` automaticamente.
  - Depends on: None (paralela)
  - Done when: DEV registra a escolha; desbloqueia qualquer superfície de
    write-coordination no contrato do Scheduler (continuação de TASK-053).

- [ ] [H][BLOCKED][HIGH] (DEV) (DECISION) TASK-058 — Decidir se a iniciativa
  de adapter de entrada de modelo existe no Moka
  - Learning Value: HIGH · Agent Suitability: SUPPORT_ONLY (evidência de
    TASK-057)
  - Contexto: decisão posterior ao relatório de TASK-057. Precisa cobrir:
    existência da capacidade; ownership; backends suportados; modelos
    suportados; contrato source/target (source: provider, modelo, revisão,
    dimensão, normalização, schema; target: modelo, revisão, família,
    backend, dimensão, formato de tensor, semântica de sequência,
    metadados auxiliares); transporte; comportamento de fallback;
    requisitos de compatibilidade; metodologia de medição de custo.
    NUNCA pode ser marcada como aprovada por agente.
  - Depends on: TASK-057 (relatório de viabilidade)
  - Done when: DEV registra a decisão com justificativa cobrindo todos os
    itens acima; desbloqueia qualquer implementação de adapter.

---

## Completed

- [x] [H] (DEV) TASK-054 — Decisão Q11: Action executável e Operation
  como Structural Protocol
  - Decisão 2026-12-08: Action usa contrato executável; Operation usa
    Structural Protocol, podendo ter implementações imutáveis (`frozen
    dataclass`) sem herança obrigatória.
  - O tipo de `project_target` permanece genérico para não resolver Q7;
    nenhum modelo de active-project foi introduzido.
  - Desbloqueia: TASK-053.2 e a superfície Operation-dependent de
    TASK-053.3, ambas concluídas sem write-coordination.

- [x] [H] (DEV) TASK-056 — TASK-053: mapa detalhado e compatibilidade
  aprovados de forma delimitada (§13.9/Q17)
  - Decisão 2026-12-08: o contrato atual de `TaskService` está correto e a
    classe será concreta na implementação futura; não criar Protocol nem
    contrato paralelo e não alterar `TasksService.py` nesta task.
  - Os caminhos Core propostos foram aprovados apenas condicionalmente;
    Q11/Q12 continuam abertas e bloqueiam as partes correspondentes. Esta
    decisão não resolve globalmente Q17.
  - Desbloqueia: conclusão de TASK-053.1 pelo contrato existente; nenhuma
    implementação Core é liberada sem TASK-054/TASK-055 conforme aplicável.

- [x] [H] (DEV) TASK-004 — Fase 2: Versão de UUID definida (OD-01)
  - Decisão: **UUIDv7** (time-ordenado). Registrado 2026-12-02.
  - Desbloqueia: TASK-014.

- [x] [H] (DEV) TASK-011 — Fase 1: Localização do registry workspace (OD-10)
  - Decisão: **~/.config/moka/** (XDG). Registrado 2026-12-02.
  - Desbloqueia: TASK-012 (aguarda ainda TASK-010/TASK-005).

- [x] [H] (DEV) TASK-018 — Fase 2–3: Abordagem de concorrência JSON (OD-11/12)
  - Decisão: **só atomic replace** (último escritor vence, sem lockfile).
    Registrado 2026-12-02.
  - Desbloqueia: garantia de concorrência de TASK-026 (aguarda ainda TASK-022).

- [x] [H] (DEV) TASK-025 — Fase 3: Política de lease (OD-13)
  - Decisão: **1 hora default**, configurável por projeto. Registrado
    2026-12-02.
  - Desbloqueia: TASK-026 (aguarda ainda TASK-022).

- [x] [H] (DEV) TASK-027 — Fase 4: Formato do índice de metadata (OD-03/18)
  - Decisão: **JSON agregado único por projeto** (index/metadata.json).
    Registrado 2026-12-02.
  - Desbloqueia: TASK-028 (aguarda ainda TASK-014).

- [x] [H] (DEV) TASK-031 — Fase 5: Modelo de embedding (OD-07)
  - Decisão: **paraphrase-multilingual-MiniLM-L12-v2** (CPU, local,
    multilingual). Sujeito a validação de dimensão/performace na Fase 5
    antes de fixar definitiva. Registrado 2026-12-02.
  - Desbloqueia: TASK-033 (aguarda ainda TASK-009).

- [x] [H] (DEV) TASK-032 — Fase 5: Modo de execução Qdrant (OD-06)
  - Decisão: **servidor local** (CLI e MCP conectam ao mesmo servidor).
    Registrado 2026-12-02.
  - Desbloqueia: TASK-034 (aguarda ainda TASK-033 e TASK-028).

- [x] [H] (DEV) TASK-038 — Fase 6: Estudo de busca léxica autorizado (OD-04/05)
  - Decisão: **estudo comparativo autorizado** (TASK-037 pode rodar; aprovação
    da implementação continua pendente dos resultados — não é aprovação
    arquitetural definitiva). Registrado 2026-12-02.
  - Desbloqueia: TASK-037; TASK-039 ainda aguarda aprovação da implementação
    após o estudo.

- [x] [A] (AGENT) TASK-047 — Workspace: diagnosticar configuração
  VS Code × uv (read-only)
  - Concluída 2026-12-05: relatório FACT/INFERENCE/UNKNOWN entregue ao DEV
    (semântica de `python.defaultInterpreterPath` = só na 1ª seleção;
    chaves `python-envs.*` válidas na extensão instalada 1.46.0; unknowns
    de seleção de interpretador e discovery). Nenhum arquivo alterado.
  - Desbloqueia: TASK-048.

- [x] [A] (AGENT) TASK-048 — Workspace: ajustar `.vscode/settings.json`
  para uv + `.venv` como interpretador padrão
  - Concluída 2026-12-05: `python.defaultInterpreterPath` =
    `${workspaceFolder}/.venv`, `python-envs.alwaysUseUv` habilitado,
    `python-envs.workspaceSearchPaths` restrito a `./.venv`; ativação de
    terminal, `python.analysis.extraPaths` (`src`) e discovery de testes
    preservados. Validação: JSON válido; alteração APENAS em `.vscode/`.
  - Desbloqueia: TASK-049 (parte AGENT já verificada — ver status na task).

- [x] [H] (DEV) TASK-006 — Fase 1: Decisão de timing/plano da reorganização
  - Decisão: **mover agora** — DEV aprovou a execução da TASK-007 nesta
    ciclagem (registrado 2026-12-07). As alterações não commitadas em `src/`
    devem ser preservadas pelo executor (nenhuma revertida).
  - Desbloqueia: TASK-007.

- [x] [H] (DEV) TASK-051 — Embeddings: decisão sobre o erro de backend ONNX
  - Decisão inicial (2026-12-07): adicionar runtime ONNX via uv.
  - Decisão revisada pelo DEV após TASK-050 (2026-12-07): trocar o smoke test
    para backend torch; não adicionar runtime ONNX. Evidência: conflito de
    requisitos de `transformers` entre sentence-transformers 6.3.0 e
    optimum-onnx 0.1.0; torch já instalado.
  - Desbloqueia: TASK-052 (backend torch; somente `tests/TestEmblading.py`).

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
- **Bloco workspace/uv (atualizado em 2026-12-07):** TASK-047 → TASK-048 →
  TASK-049 concluídas; TASK-050 concluída (ONNX incompatível com a resolução
  atual); TASK-051 revisada pelo DEV para backend torch; TASK-052 em execução.
  TASK-006 DECIDIDA (mover agora) → TASK-007 liberada, ainda aguardando plano
  arquivo-a-arquivo e execução cuidadosa sem stagear alterações existentes.
- **OUT-OF-SCOPE FINDING (registrado, não corrigido):** nome
  `tests/TestEmblading.py` não segue o padrão `test_*.py` do discovery
  configurado no `.vscode/settings.json` (e contém código de módulo
  executável); renomear/reestruturar excede o escopo autorizado — vira
  decisão do DEV se quiser cobri-lo pelo Test Explorer.
- **Idempotência:** ao reexecutar o scheduler, atualizar esta task list
  existente - nunca duplicar IDs.
- **DECISÃO DO DEV (2026-12-10) — centralização de specs:** `.agents/specs/`
  é o local central e autoritativo das especificações do Moka
  (`GENERAL_SPECIFICATION.md` = spec de produto; `moka-architecture.md` =
  contrato de arquitetura). `doc/` mantém apenas o que não é especificação
  (auditorias, relatórios, pesquisa). `.agents/TODO.md` continua sendo
  planejamento operacional; `.agents/state.json`, estado operacional.
  Motivo: eliminar a fragmentação entre `doc/` e `.agents/` (TASK-059).
- **Nota conceitual (2026-12-10):** `retrieval embedding` (Sentence
  Transformers + Qdrant; usado para localizar tasks) ≠ `model-input
  embedding` (entrada de um modelo generativo). Dimensão igual NÃO implica
  compatibilidade semântica; embedding de recuperação nunca é injetado como
  entrada neural sem adapter validado para aquele modelo/revisão/backend.
  JSON estruturado via MCP, serialização textual no prompt, tensor numérico
  e integração de inferência são quatro camadas diferentes. Ver TASK-057,
  TASK-058 e TASK-060.
- **Proveniência de artefatos históricos:** `.agents/protocol/docs/
  codebase-explorer.json`, `.agents/protocol/tasks/temp/moka-arch-reorg.json`
  e `.agents/reviews/config-refactor-audit.json` citam
  `doc/GENERAL_SPECIFICATION.md` com números de linha. São snapshot
  histórico e NÃO serão reescritos (trocar o caminho sem reajustar as
  linhas produziria evidência falsa); regenerar via `codebase-explorer`
  quando necessário.
