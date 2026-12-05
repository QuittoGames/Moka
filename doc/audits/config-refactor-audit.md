# Auditoria Independente — Refactor de Configuração da Moka

| Campo | Valor |
|---|---|
| Repositório | `QuittoGames/Moka` |
| PR | [#1](https://github.com/QuittoGames/Moka/pull/1) |
| Branch alvo | `feat/config-service-contract` @ `d5bc354` |
| Base na auditoria | `main` @ `6ea20e3` |
| Branch de merge | `dev` |
| Commit de merge | `548bcb1` |
| Auditor | `chat` (agente principal) — auditoria independente |
| Data | 2026-12-05 |
| Ambiente | Windows, Python 3.14.3 (`.venv`), `uv 0.12.8` |

> **Fonte canônica para agentes:** `.agents/reviews/config-refactor-audit.json`
> (mesmos dados em JSON estruturado). Este Markdown é a leitura humana.

---

## A. Veredito executivo

**APPROVED WITH MINOR ISSUES**

O refactor implementa a arquitetura-alvo registrada em
`.agents/specs/moka-architecture.md` §5.3: `GlobalConfig` tipado, configuração
local do projeto lida via `Project.config_path`, sem `ProjectConfig`,
`ConfigService` como fronteira de carregamento/persistência, `ConfigResolver`
puro e `ResolvedConfig` com precedência
`Defaults → Global → Projeto local → CLI`.

Nenhum achado quebra funcionalidade ou viola a arquitetura aprovada. Os pontos
restantes são robustez de baixa severidade e dívida de documentação.

---

## B. Achados (resumo acionável)

| ID | Sev. | Arquivo | Problema | Correção sugerida |
|---|---|---|---|---|
| F-1 | LOW | `src/moka/infra/persistence/RegisteryService.py` | Cleanup só pega `OSError`; `UnicodeEncodeError` deixa `.tmp` órfão | Capturar `BaseException` (unlink + re-raise) ou `try/finally` com flag |
| F-2 | LOW | `GlobalConfig.py`, `ResolvedConfig.py` | `frozen` é raso: `cfg.data[...]` ainda muta | Documentar ou `MappingProxyType`/cópia defensiva |
| F-3 | LOW | `RegisteryService.write` | Modo texto gera CRLF no Windows; bytes não determinísticos | `newline="\n"`/bytes, ou hash sobre serialização canônica |
| F-4 | LOW | `ConfigService.py` | `save_global` honra `global_path`; `load_global` não aceita path | Parâmetro opcional `path` em `load_global` |
| F-5 | LOW | `RegisteryService.write` | `os.replace` não preserva modo do alvo (POSIX 0644→0600) | `os.chmod` do temp antes do replace, se necessário |
| F-6 | LOW | `.agents/specs/moka-architecture.md` | §4.3/§6 ainda descrevem `ProjectConfig`/`ConfigScope`; working tree tinha edição stale | Re-baselinar §6/§4.3 para `d5bc354` ou banner "superseded" |
| F-7 | LOW | `tests/test_config.py`, `tests/test_registry_service.py` | Sem round-trip real save→load, sem teste de cleanup, sem teste de não-mutação | Teste de integração com `TemporaryDirectory` + cleanup |
| F-8 | NIT | `GlobalConfig.py`, `ConfigService.py`, `MokaAplication.py` | `snake_case` vs `camelCase` misturados | Escolher um estilo quando o runtime for tocado |

**Nenhum achado bloqueante.**

---

## C. Notas arquiteturais

- **C-1 `Config` como ABC:** adequado. Importa só `abc`/`typing`, sem
  acoplamento domínio↔infra. `Protocol` não traria ganho concreto.
  `to_dict()` retornando cópia é o contrato mínimo suficiente e evita mutação
  pelo mapping retornado.
- **C-2 `ConfigService` (load + resolve):** aceitável manter junto. A
  precedência vive no `ConfigResolver` puro (sem I/O); o service é a fronteira
  de aplicação. Não dividir sem razão concreta.
- **C-3 Convenção de Service:** não havia Service anterior no repo. `ConfigService`
  é o primeiro; classe stateless com `@staticmethod` é uma convenção inicial
  razoável.
- **C-4 Service → infra concreta:** `ConfigService` importa `RegisteryService`
  diretamente. Sob Clean Architecture estrita seria acoplamento, mas o brief
  exige essa delegação e não há camada de portas. Aceitável nesta fase.
- **C-5 `MokaAplication`:** tipado como `GlobalConfig` e sem `projectConfig`;
  coerente com o composition root. Singleton não refatorado além do necessário.
- **C-6 Merge raso:** suficiente. Schema ainda indefinido (TASK-005 bloqueada)
  e valores atuais são planos. Não adicionar deep merge agora.
- **C-7 Imutabilidade rasa:** `frozen` bloqueia reatribuição, não mutação do
  dict aninhado. Comum em value objects; documentar.

## D. Notas funcionais

- **D-1** `load_global`/`load_project` agora **preservam valores** (antes o
  load parseava e descartava). Verificado com round-trip real.
- **D-2** Arquivo ausente → `{}`/`GlobalConfig` vazio; startup não falha.
- **D-3** JSON inválido → `ValueError` com escopo/path; top-level não-objeto
  (array, string, número, `null`, `true`) → `ValueError`; diretório →
  `NotAFileError` explícito.
- **D-4** `Project` sem I/O; `config_path = .moka/config.json`; `ProjectConfig`
  removido sem substituto (dados do projeto são `dict`).
- **D-5** `save_*` serializam os valores reais recebidos.
- **D-6** Precedência das quatro camadas correta; inputs não mutados; resolver
  sem I/O.
- **D-7** Escrita atômica: temp no mesmo diretório, UTF-8, `flush`+`fsync`,
  `close` antes do `os.replace`. Alinhado a TASK-018 (sem lockfile) e AC-04.
- **D-8** `Main` carrega via `ConfigService.load_global`; sem `projectConfig`;
  sem imports stale.
- **D-9** `src/` e `tests/` sem `ProjectConfig`/`ConfigScope`/`projectConfig`/
  `GlobalConfig.load` (exceto assert negativo intencional).

---

## E. Testes executados (resultados reais)

| # | Comando | Resultado |
|---|---|---|
| E-1 | `.venv\Scripts\python.exe -m compileall -q src tests` | exit 0 |
| E-2 | `.venv\Scripts\python.exe -m unittest discover -s tests -v` | **26/26 OK**, exit 0 |
| E-3 | `.venv\Scripts\python.exe -c "import moka.Main; m.main()"` | `main-ok`, exit 0 |
| E-4 | `.venv\Scripts\moka.exe` | exit 0 |
| E-5 | `uv build --offline --out-dir <temp>` | `.tar.gz` + `.whl` gerados |
| E-6 | inspeção do wheel | novos módulos empacotados corretamente |
| E-7 | round-trip real em temp dirs | save/load OK; `null` → `ValueError`; leak em `UnicodeEncodeError` |
| E-8 | probe path/fallback/Linux | `%APPDATA%\moka`, fallback `~\AppData\Roaming\moka`, Linux `~/.config/moka` |
| E-9 | probe de mutação | inputs do `resolve` inalterados |
| E-10 | `ruff`, `ty`, `pyright`, `pytest` | **não disponíveis** (não instalados/configurados) |

**Pós-merge na `dev` (árvore mesclada):** `compileall` exit 0, **26/26 testes
OK**, `uv build --offline` success.

> A suíte passando não prova arquitetura correta — por isso a auditoria leu o
> código e testou comportamentos além dos testes existentes.

---

## F. Merge executado

- `dev` divergiu de `feat` por 1 commit (`ed28bf3` — EmbeddingService +
  VSCode), com merge-base `fc1de50`.
- `git merge-tree --write-tree origin/dev feat/...` → **uma única tree, sem
  conflitos**.
- Merge com `--no-ff` → commit **`548bcb1`**.
- `EmbeddingService` importa `domain.interfaces.Config`, que permanece; o stub
  usa `config.model`, que não faz parte do contrato `Config`, mas é código
  pré-existente da `dev` e não foi introduzido por este PR.
- **`gh` não está no PATH do Windows**; existe na distro WSL `archlinux`
  (v2.106.0), mas **sem autenticação** (`gh auth status` → not logged in) e sem
  `GITHUB_TOKEN`/`GH_TOKEN`. O PR #1 (`feat→main`) **não foi retargetado via
  API**. O merge em `dev` foi feito via git e publicado em `origin/dev`. Para
  retargetar o PR: `wsl -d archlinux gh auth login` e depois
  `wsl -d archlinux gh pr edit 1 -R QuittoGames/Moka --base dev`.

---

## G. Confiança

**Verificado diretamente:** branch/diff, conteúdo dos módulos e testes, suíte
26/26, compilação, entrypoints, build/wheel, round-trips reais, precedência,
rejeição de JSON não-objeto, atomic replace, cleanup em `OSError`, leak em
não-`OSError`, paths Windows/Linux (lógica), não-mutação, grep de referências
stale, e a árvore mesclada em `dev`.

**Não verificado:** execução real em Linux/macOS; concorrência/durabilidade a
crash (sem `fsync` de diretório); type checking/lint (`ty`, `pyright`, `ruff`
ausentes); `pytest` (projeto usa `unittest`); a intenção do DEV sobre a edição
não commitada da spec.

---

## H. Recomendação

**Merge seguro.** A branch está pronta para `dev`. Recomenda-se, como cortesia
não bloqueante:

1. Aplicar a correção de uma linha do **F-1** (cleanup em qualquer falha).
2. Resolver o estado da spec do **F-6** antes de commitar a edição da working
   tree.
