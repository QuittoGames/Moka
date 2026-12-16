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
> textual (Fase 6). As antigas Fases 5 e 7 (vetorial/híbrida) foram removidas
> do escopo em 2026-12-11 e seus números não são reutilizados. A ordem exata
> pode ser ajustada por dependências.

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
   com sucesso nunca prova que a atualização de um índice derivado
   (metadata/textual) também sucedeu. Persistir JSON primeiro, tentar
   atualizar o índice e reportar degradação; recovery de falha é manual.
6. **Escopo vetorial encerrado pelo DEV em 2026-12-11:** embeddings, Sentence
   Transformers, Qdrant/VectorStore, named vectors, model-input adapters,
   busca semântica/vetorial e fusão híbrida não são trabalho ativo nem
   decisão futura pendente. Pesquisas anteriores são apenas histórico.
   Busca ativa = textual + filtros determinísticos; BM25 continua candidato
   não aprovado. **Remoção concluída no nível de código em 2026-12-16
   (TASK-061):** o protótipo `infra/embeddings/EmbeddingService.py`, o
   script `tests/TestEmblading.py` e a dependência `sentence-transformers`
   (pyproject + uv.lock) foram removidos por decisão explícita do DEV.
   Reintroduzir qualquer um exige nova decisão explícita.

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
- `CANCELLED — OUT OF SCOPE` = trabalho não executado e removido do roadmap
  por decisão do DEV; preservado para rastreabilidade, nunca conta como
  implementação concluída nem pode ser retomado sem nova decisão do DEV.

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
  - Encerramento de escopo (2026-12-11): validação histórica concluída; a
    stack de embeddings à qual se refere foi removida do roadmap pelo DEV.
    Não é requisito de compatibilidade atual nem trabalho a retomar.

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
    embeddings estão em `.agents/specs/GENERAL_SPECIFICATION.md`
    §13.1/OD-07 (migrado de `doc/` por decisão do DEV em 2026-12-10).
  - Encerramento de escopo (2026-12-11): avaliação histórica concluída; o
    DEV removeu embeddings do Moka. OD-07 está fechada e nenhum modelo
    candidato orienta implementação atual.

- [ ] [A][MEDIUM] (AGENT) TASK-037 — Fase 6: Estudar BM25 e comparar
  abordagens de indexação textual
  - Learning Value: LOW · Agent Suitability: PREFERRED (research)
  - Contexto: busca ativa é somente textual + filtros determinísticos.
    Candidatos: índice invertido local, BM25 e outras implementações
    textuais locais sem modelos de IA. PROIBIDO introduzir SQL/FTS5 só para
    full-text search. Qdrant, sparse/dense vectors, embeddings e fusão
    híbrida estão fora do escopo desde 2026-12-11.
  - Depends on: None (paralela às Fases 1–4)
  - Done when: estudo com trade-offs e alternativas textuais locais entregue
    ao DEV (persistir em `doc/` só se o DEV pedir), sem escolher algoritmo
    por conta própria; BM25 permanece candidato não aprovado e a seleção da
    implementação fica para TASK-038.

- [ ] [A][MEDIUM] (AGENT) TASK-040 — Fase 6: Experimentos de ranking
  textual (campos ausentes, ordenação e calibração de score)
  - Learning Value: LOW · Agent Suitability: PREFERRED (experiments)
  - Contexto: produzir evidência para a política textual de TASK-041 após a
    implementação aprovada em TASK-039. NÃO decidir algoritmo nem política
    aqui. Não há fusão léxica+semântica, RRF híbrido, embeddings ou vetores.
  - Depends on: TASK-039
  - Done when: experimentos executados em datasets representativos comparam
    ordenação textual, tratamento de campos ausentes e calibração de score;
    resultados e método são entregues ao DEV, sem promover candidato a
    decisão aprovada.
  - Status: não iniciada; aguarda TASK-039, que depende da aprovação da
    implementação após TASK-037/TASK-038.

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
  - Encerramento de escopo (2026-12-11): diagnóstico histórico; backend de
    embeddings não é mais requisito nem trabalho ativo do Moka.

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
  - Encerramento de escopo (2026-12-11): smoke test histórico concluído; não
    evidencia implementação de busca nem permanece como trabalho ativo.

- [x] [A][MEDIUM] (AGENT) TASK-057 — (RESEARCH) Viabilidade de entrada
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
  - Concluída (2026-12-11, main agent; research-agent ficou sem permissão de
    escrita e devolveu a evidência, verificada depois em fonte primária):
    relatório em `doc/research/moka-model-input-adapter-research.md`.
    vLLM aceita `prompt_embeds` base64 `(num_tokens, hidden_size)` com
    `--enable-prompt-embeds`; SGLang aceita `input_embeds` (evidência
    herdada). `@opencode/plugin@2.5.1` expõe `AISDKHooks.language` com
    `language?: LanguageModelV3`; o lock local fixa `@opencode-ai/plugin@1.18.3`
    sem `node_modules` → resolução do runtime UNKNOWN. Como o shape é por
    posição, entrada vetorial ocupa posições proporcionais ao conteúdo:
    NÃO comprime tokens. TGI, `llama-server` HTTP e providers hospedados
    permanecem UNKNOWN; nenhuma medição de custo/latência foi executada.
    Nenhum código ou dependência alterado.
  - Encerramento de escopo (2026-12-11): pesquisa concluída e preservada
    apenas como histórico. Em TASK-058 o DEV decidiu não seguir com adapters;
    suas perguntas UNKNOWN não são decisões abertas do Moka.

- [x] [A][HIGH] (AGENT) TASK-059 — (DOCUMENTATION)(MIGRATION) Centralizar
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
    por `doc/GENERAL_SPECIFICATION` retorna zero ocorrências em referências
    normativas/operativas (specs, README, TODO, state.json), EXCETO as
    citações históricas intencionais — nota de relocação e INC-07 na spec de
    produto, a descrição desta migração neste TODO e os snapshots em
    `.agents/protocol/**` e `.agents/reviews/**`; `git status` sem remoções
    inesperadas.
  - Concluída (2026-12-11): `git mv` preservou o histórico (rename
    `RM doc/GENERAL_SPECIFICATION.md -> .agents/specs/...`); 47 referências
    ao caminho antigo corrigidas em `moka-architecture.md` mais 8 code-spans
    `doc/...`; `README.md` e `.agents/state.json` atualizados pelo main
    agent depois que os subagentes atingiram o limite de uso; `doc/` contém
    apenas `audits/` e `research/`. Nenhuma decisão arquitetural alterada.
    O DEV integrou esse trabalho nos commits `59a6749` e `03549d2`, que
    também trouxeram de `origin/dev` o commit paralelo `1fd9b6e`
    (`docs(spec): record model-input adapter exploration`); merge auditado,
    sem marcadores de conflito.

- [x] [A][MEDIUM] (AGENT) TASK-060 — (DOCUMENTATION) Registrar nas specs o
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
  - Concluída (2026-12-11): spec de produto §13.4 ("Retrieval embeddings and
    downstream model-input adaptation") + OD-25 (`Proposed, not approved`;
    `None of the current phases`); contrato `moka-architecture.md` §14
    (Revision 4: §14.1 distinção, §14.2 quatro camadas, §14.3 proposta de
    adapter com contrato source/target/adapter e backends verificados,
    §14.4 fronteira Python×TypeScript, §14.5 custo/tokens, §14.6 OpenCode,
    §14.7 restrições, §14.8 modelo operacional, §14.9 Q18). §14 revisado
    após TASK-057 para substituir o UNVERIFIED genérico pelos fatos
    verificados. C1-C11, Q1-Q17, OD-01..OD-24 e AC-01..AC-22 intactos;
    nenhum AC criado; nenhum código alterado.
  - Encerramento de escopo (2026-12-11): este registro foi superseded pela
    decisão do DEV que removeu toda a infraestrutura vetorial. Permanece
    como evidência histórica, não como requisito ou direção de implementação.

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
    (title/description/requirements) de mudança só de metadata; mudança de
    metadata atualiza somente a entrada de metadata e NÃO recompõe a
    representação textual; mudança textual dispara tentativa imediata de
    atualização do índice; testes passam. Nenhum índice vetorial é criado.

- [ ] [S][HIGH] (SHARED) TASK-029 — Fase 4: Implementar índice de metadata,
  reconstrução manual e validação de consistência
  - Split: DEV aprova formato operacional; AGENT implementa + testes.
  - Depends on: TASK-028, TASK-016
  - Gate arquitetural preservado: TASK-027 (manifest agregado por projeto)
    conflita com C8 (metadata de indexação dentro do JSON de cada task).
    Esta revisão NÃO resolve o conflito; não implementar esse formato até
    reconciliação explícita do DEV. O índice textual derivado é separado da
    metadata de sincronização e não usa vetores.
  - Done when: índice de metadata derivado é reconstruível 100% dos
    documentos JSON autoritativos; `index status` e `index rebuild`
    (escopo de serviço) funcionam — apenas MANUAL, sem rebuild automático
    (§16.3, §23.18); consistência índice×JSON validada e drift reportado;
    dados derivados nunca viram fonte autoritativa; testes passam.

- [ ] [S][HIGH] (SHARED) TASK-039 — Fase 6: Implementar busca textual
  e filtros determinísticos
  - Split: DEV aprova algoritmo/integração; AGENT implementa + testes de
    qualidade.
  - Depends on: TASK-038 (decisão de implementação aprovada)
  - Done when: busca textual funciona de forma independente e se combina
    com filtros de metadata por regras explícitas; implementação exatamente
    a aprovada em TASK-038 (nada de SQL/FTS5, embeddings ou vector store);
    testes de qualidade de recuperação executados e passando; mecanismo
    permanece separado e substituível atrás do único port público de busca.

- [ ] [S][MEDIUM] (SHARED) TASK-044 — Fase 8: Completar comandos do CLI
  - Split: DEV revisa/aprova sintaxe final; AGENT implementa + testes E2E.
  - Contexto: §19 — grupos `project` (add/list/show/remove), `task`
    (add/create/list/show/search/update/claim/release/complete), `index`
    (status/rebuild); sintaxe final sujeita a refinamento com o DEV.
  - Depends on: TASK-002 (framework de CLI), TASK-022, TASK-026, TASK-029,
    TASK-039
  - Done when: todos os comandos §19 funcionam; apresentação completa e
    resumida disponível (§17.2); busca textual e filtros usam o mesmo
    serviço do MCP; `index rebuild` é manual; nenhuma operação exige daemon
    ou LLM; estruturas internas de índice não aparecem na saída comum;
    revisão de sintaxe pelo DEV registrada; testes E2E de CLI (§21)
    passam.

- [ ] [S][HIGH] (SHARED) TASK-045 — Fase 8: Implementar servidor MCP,
  tools e identificação de harness
  - Split: DEV aprova contratos das tools; AGENT implementa + testes de
    integração MCP.
  - Depends on: TASK-043 (decisão de schemas), TASK-022, TASK-026,
    TASK-039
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
    AI, claim exclusivo, recuperação de lease expirado, busca textual,
    filtros determinísticos e consulta combinada nas duas interfaces,
    reconstrução manual de índice derivado); compatibilidade com OpenCode
    e Codex validada com evidência documentada; nenhuma regra §23 quebrada.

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
    traduzem; FC-03 projeto-alvo explícito), §13.5 (hierarquia histórica
    original: Operation = intenção de alto nível; Action = trabalho
    limitado; Runtime ≠ OperationScheduler; Protocol só em fronteira real;
    contracts near consumers, exceto Core),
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
  - Superseção documental (2026-12-11): a decisão nova inverte a hierarquia
    conceitual — Operation = primitiva baixa; Action = caso de uso alto que
    compõe Operations — e rejeita TypeVar genérico para `project_target`
    quando `domain.models.Project` já existe. O código criado em 2026-12-08
    reflete a semântica anterior e está registrado como divergência nas
    specs; NENHUM arquivo foi alterado nesta revisão documental.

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

- [ ] [H][BLOCKED][ADIADO] (DEV) TASK-041 — Fase 6: Aprovar política de
  ranking textual (campos ausentes, ordenação e calibração de score)
  - Priority: MEDIUM
  - Contexto: decisão permanece com o DEV e depende da evidência de
    TASK-040. Escopo reduzido em 2026-12-11: não existe método de fusão
    híbrida, pesos vetoriais ou agregação semântica a aprovar.
  - Depends on: TASK-040 (experimentos textuais entregues)
  - Done when: política textual de campos ausentes, ordenação e calibração
    é aprovada pelo DEV com base na evidência; nenhum algoritmo é escolhido
    implicitamente por esta decisão de apresentação/ranking.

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

---

## Closed / Out of scope

> **Decisão do DEV (2026-12-11):** toda a direção de embeddings, Qdrant,
> vetores, busca semântica/híbrida e model-input adapters foi retirada do
> escopo. Os registros abaixo preservam IDs e estado real; `CANCELLED`
> significa fechamento administrativo, **não** implementação concluída.
> As antigas Fases 5 e 7 não têm trabalho ativo e seus números não são
> reutilizados.

- [x] [S][HIGH] (CANCELLED — OUT OF SCOPE) TASK-033 — Provider de
  embeddings Sentence Transformers
  - Estado real: não iniciada; nenhum provider de produto implementado.
  - Encerramento: dependia de TASK-031/TASK-009; modelo, configuração de
    embeddings e named vectors deixaram de ser requisitos. Não retomar sem
    nova decisão explícita do DEV.

- [x] [S][HIGH] (CANCELLED — OUT OF SCOPE) TASK-034 — Integração Qdrant
  (named vectors e filtros)
  - Estado real: não iniciada; nenhuma integração Qdrant implementada.
  - Encerramento: dependia de TASK-031/TASK-032/TASK-033/TASK-028. C4,
    OD-06 e Q3 estão fechados; não existe modo Qdrant a escolher.

- [x] [S][HIGH] (CANCELLED — OUT OF SCOPE) TASK-035 — Pipeline de ingestão
  vetorial com validação
  - Estado real: não iniciada; nenhum pipeline vetorial implementado.
  - Encerramento: dependia de TASK-034/TASK-017/TASK-016. A validação de
    documentos e a atualização de índices derivados textuais/metadata
    permanecem em TASK-016/017/028/029, sem vetores.

- [x] [S][MEDIUM] (CANCELLED — OUT OF SCOPE) TASK-036 — Núcleo de busca
  vetorial (scores por campo + filtros)
  - Estado real: não iniciada; nenhuma busca vetorial implementada.
  - Encerramento: dependia de TASK-034. Busca textual e filtros continuam
    em TASK-037/038/039; pesos 50/30/20 e apresentação de scores vetoriais
    foram removidos do escopo.

- [x] [S][HIGH] (CANCELLED — OUT OF SCOPE) TASK-042 — Agregação
  léxica+semântica e roteamento adaptativo
  - Estado real: não iniciada; nenhuma fusão híbrida implementada.
  - Encerramento: dependia de TASK-041/TASK-036/TASK-039. Não há segunda
    modalidade a combinar nem RRF híbrido a aprovar. O único port público
    de busca permanece, agora somente textual + filtros; CLI/MCP passaram a
    depender de TASK-039.

- [x] [H] (DEV) (DECISION) TASK-058 — Decidir se a iniciativa de adapter
  de entrada de modelo existe no Moka
  - Decisão registrada em 2026-12-11: **NÃO seguir com a iniciativa**.
    Model-input adapters, projectors e injeção vetorial foram rejeitados e
    removidos do escopo pelo DEV.
  - Resultado: OD-25 e Q18 fechadas; nenhum backend, modelo, contrato
    source/target, transporte, fallback ou metodologia de custo precisa ser
    decidido para essa iniciativa. TASK-057 e seu relatório permanecem
    apenas como pesquisa histórica encerrada.

---

## Completed

- [x] [H] (DEV) (DECISION) TASK-061 — Remover os resíduos de código da
  infraestrutura vetorial
  - Decisão: **remoção completa** autorizada pelo DEV em 2026-12-16,
    estendendo o encerramento de escopo de 2026-12-11 ao nível de código.
  - Escopo executado: deletado `src/moka/infra/embeddings/EmbeddingService.py`
    (protótipo Sentence Transformers, sem consumidores) e
    `tests/TestEmblading.py`; removida a dependência
    `sentence-transformers>=6.3.0` do `pyproject.toml`; `uv.lock`
    regenerado (76 pacotes transitivos removidos, incluindo torch e
    transformers); `.venv` sincronizado com `uv sync`.
  - Validação: `python -m unittest discover -s tests` (descoberta padrão)
    → 31 testes, OK — antes falhava com 1 import error por
    `TestEmblading.py`. Busca no repositório por `sentence_transformers`,
    `qdrant`, `infra/embeddings` e `TestEmblading` → zero ocorrências em
    código/configuração ativos.
  - Fora do escopo (não tocados): demais arquivos de `src/`, demais
    testes, specs, `README.md`, `doc/`. Reintroduzir qualquer artefato
    vetorial exige nova decisão explícita do DEV.
  - Rastreabilidade: `.agents/specs/moka-architecture.md` §16 (rev. 6) e
    `.agents/specs/GENERAL_SPECIFICATION.md` §13/§25 (v1.3, Revision 6).

- [x] [H] (DEV) TASK-054 — Decisão Q11: Action executável e Operation
  como Structural Protocol
  - Decisão 2026-12-08: Action usa contrato executável; Operation usa
    Structural Protocol, podendo ter implementações imutáveis (`frozen
    dataclass`) sem herança obrigatória.
  - O tipo de `project_target` era genérico na decisão original para não
    resolver Q7; nenhum modelo de active-project foi introduzido.
  - Superseção delimitada (2026-12-11): a hierarquia passa a ser Operation
    primitiva baixa (Read/Write/Update/Delete) e Action caso de uso alto
    que compõe Operations. Como `domain.models.Project` já existe,
    `project_target` deve usar esse contrato em vez de um TypeVar genérico
    por conveniência. Action executável e Operation Structural Protocol /
    imutabilidade opcional permanecem aprovados; Q11 não é reaberta.
    Composição não garante atomicidade nem elimina races; Q12–Q15 seguem.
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
  - Encerramento de escopo (2026-12-11): decisão histórica superseded; OD-07
    está fechada e nenhum modelo de embedding orienta o Moka atual.
  - Desbloqueava TASK-033, agora CANCELLED — OUT OF SCOPE.

- [x] [H] (DEV) TASK-032 — Fase 5: Modo de execução Qdrant (OD-06)
  - Decisão: **servidor local** (CLI e MCP conectam ao mesmo servidor).
    Registrado 2026-12-02.
  - Encerramento de escopo (2026-12-11): decisão histórica superseded; C4,
    OD-06 e Q3 estão fechados e não existe modo Qdrant a implementar.
  - Desbloqueava TASK-034, agora CANCELLED — OUT OF SCOPE.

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
  - Encerramento de escopo (2026-12-11): decisão histórica sobre um smoke
    test; não estabelece requisito atual de embeddings nem de busca.

---

## Notas de contexto

- **Decisão fora do escopo do Moka:** "Git tracking policy for `.moka/`"
  (§24) é externa ao Moka — escolha do dono fora do sistema; sem task.
- **Sem tasks de prazo:** roadmap sem datas; ordem dada por dependências.
- **Regra crítica:** persistência núcleo (Fase 2: TASK-016/017) antecede
  busca textual (Fase 6). As antigas Fases 5 e 7 foram removidas do escopo.
- **Paralelismo inicial seguro:** TASK-001, TASK-002, TASK-003, TASK-004,
  TASK-005, TASK-006, TASK-018, TASK-025, TASK-027, TASK-037 e TASK-043
  não têm dependências e podem iniciar em paralelo (escopos distintos).
- **Bloco workspace/uv (histórico):** TASK-047 → TASK-048 → TASK-049
  concluídas; TASK-050 concluída (ONNX incompatível com a resolução atual);
  TASK-051 revisada pelo DEV para backend torch; TASK-052 concluída. Essas
  tasks de embeddings foram encerradas como histórico em 2026-12-11 e não
  representam trabalho ativo. TASK-006 DECIDIDA (mover agora) → TASK-007
  liberada, ainda aguardando plano arquivo-a-arquivo e execução cuidadosa
  sem stagear alterações existentes.
- **OUT-OF-SCOPE FINDING (encerrado em 2026-12-16):** nome
  `tests/TestEmblading.py` não seguia o padrão `test_*.py` do discovery
  configurado no `.vscode/settings.json` (e continha código de módulo
  executável). O arquivo foi removido junto com a infraestrutura vetorial
  (TASK-061), encerrando o finding; a descoberta padrão do unittest roda
  os 31 testes sem erros.
- **Idempotência:** ao reexecutar o scheduler, atualizar esta task list
  existente - nunca duplicar IDs.
- **DECISÃO DO DEV (2026-12-10) — centralização de specs:** `.agents/specs/`
  é o local central e autoritativo das especificações do Moka
  (`GENERAL_SPECIFICATION.md` = spec de produto; `moka-architecture.md` =
  contrato de arquitetura). `doc/` mantém apenas o que não é especificação
  (auditorias, relatórios, pesquisa). `.agents/TODO.md` continua sendo
  planejamento operacional; `.agents/state.json`, estado operacional.
  Motivo: eliminar a fragmentação entre `doc/` e `.agents/` (TASK-059).
- **DECISÃO DO DEV (2026-12-11) — remoção do escopo vetorial:** embeddings,
  Sentence Transformers, Qdrant/VectorStore, named vectors, ingestão
  vetorial, adapters/projectors, busca semântica e fusão híbrida foram
  removidos integralmente do escopo ativo. A distinção conceitual registrada
  em 2026-12-10 (retrieval × model-input embedding) e as tasks TASK-057 /
  TASK-060 permanecem somente como histórico; TASK-058 decidiu não seguir
  com adapters. Não há OD-25/Q18 aberta nem implementação futura pendente.
  O relatório `doc/research/moka-model-input-adapter-research.md` está
  marcado como pesquisa encerrada e não é dependência da arquitetura.
- **DECISÃO DO DEV (2026-12-16) — remoção dos artefatos de código
  vetoriais (TASK-061):** completando a decisão de 2026-12-11, o DEV
  autorizou e foi executada a remoção de
  `src/moka/infra/embeddings/EmbeddingService.py`,
  `tests/TestEmblading.py` e da dependência `sentence-transformers`
  (`pyproject.toml` + `uv.lock`). O escopo vetorial agora está encerrado
  em todos os níveis: requisitos, contratos, roadmap, decisões, código e
  dependências. Nenhum outro arquivo de código foi alterado.
- **Escopo de busca preservado:** busca textual e filtros determinísticos
  sem IA, atrás de um único port público. Algoritmo e formato continuam nas
  decisões abertas existentes (OD-03/04/05/18; Q2/Q6). BM25 é candidato,
  não aprovado; SQL/FTS5 continua proibido apenas para full-text search.
- **Operation/Action (2026-12-11):** Operation = primitiva baixa
  (Read/Write/Update/Delete) com `project_target` explícito baseado no
  contrato `domain.models.Project`; Action = caso de uso alto executável
  que compõe Operations. TASK-054 continua válida quanto a Action
  executável e Operation Structural Protocol. Composição não garante
  atomicidade nem ausência de races; lost updates, locking, claims,
  expected_revision e CLI+MCP continuam nas decisões abertas existentes.
  Nenhum OperationHandler foi aprovado.
- **Proveniência de artefatos históricos:** `.agents/protocol/docs/
  codebase-explorer.json`, `.agents/protocol/tasks/temp/moka-arch-reorg.json`
  e `.agents/reviews/config-refactor-audit.json` citam
  `doc/GENERAL_SPECIFICATION.md` com números de linha. São snapshot
  histórico e NÃO serão reescritos (trocar o caminho sem reajustar as
  linhas produziria evidência falsa); regenerar via `codebase-explorer`
  quando necessário.
