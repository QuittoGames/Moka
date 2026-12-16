# Moka — Vetores como entrada de modelo: viabilidade, limites e integração

| | |
|---|---|
| **Tipo** | Relatório de pesquisa técnica (research-only) |
| **Projeto** | Moka |
| **Data** | 2026-12-10 |
| **Task** | TASK-057 (`.agents/TODO.md`) |
| **Origem** | Discussão técnica de 2026-12-10 sobre embeddings, MCP e OpenCode |
| **Status** | **PESQUISA ENCERRADA / FORA DO ESCOPO (2026-12-11).** Relatório histórico parcial; itens não verificados permanecem marcados como UNKNOWN com o motivo. |
| **Autoridade** | Documento histórico, não requisito nem dependência da arquitetura atual. Em TASK-058 o DEV decidiu **não** seguir com model-input adapters; toda a infraestrutura vetorial foi removida do escopo ativo. |

> **Nota de encerramento (2026-12-11).** O conteúdo abaixo é preservado como evidência da investigação original. Não deve ser usado para orientar implementação, planejamento ou contratos atuais do Moka. As especificações autoritativas em `.agents/specs/` registram a remoção de embeddings, Qdrant, recuperação vetorial e adapters por decisão do DEV.
>
> **Nota de atualização (2026-12-16).** Os artefatos locais citados na lista de locais da §12 — `pyproject.toml` com `sentence-transformers>=6.3.0` e `src/moka/infra/embeddings/EmbeddingService.py` — foram **removidos do repositório** por decisão do DEV (`.agents/TODO.md` TASK-061). A lista permanece como registro do que existia na data desta pesquisa; nenhum deles é mais um insumo do projeto.

## 0. Como ler este relatório

Cada afirmação recebe um rótulo e um **status de verificação**:

- **[FACT]** — sustentado por fonte primária lida nesta passagem, ou por artefato local inspecionado.
- **[FACT — herdado]** — sustentado por fonte citada no levantamento anterior e **não reverificado** nesta passagem. A citação está registrada; a confiança é menor.
- **[INFERENCE]** — conclusão derivada de fatos, não afirmada diretamente pela fonte.
- **[PROPOSAL]** — desenho proposto, não implementado nem aprovado.
- **[UNKNOWN]** — não verificado. O motivo está sempre explícito.

---

## 1. Sumário executivo

**FACT.** Entrada de vetores contínuos em modelos generativos **existe hoje** em pelo menos dois motores de inferência: vLLM (`prompt_embeds` + `--enable-prompt-embeds`) e SGLang (`input_embeds`). Não é especulação acadêmica.

**FACT — herdado.** O OpenCode não tem caminho de primeira classe para isso: o contrato `LanguageModelV3` aceita partes textuais, de arquivo, de raciocínio e de tool; não existe parte de embedding.

**INFERENCE (a conclusão mais consequente).** O formato aceito é `(num_tokens, hidden_size)` — vetores **por posição de sequência**, na dimensão oculta do modelo. Isso significa que um vetor de task não substitui um documento por compressão: para representar o conteúdo de N tokens, você continua precisando de N vetores. A hipótese original — "enviar a task como vetor gasta menos tokens" — **não se sustenta** como consequência do transporte vetorial.

**PROPOSAL (recomendação prática).** Para o Moka: **não** injetar embeddings de recuperação no modelo generativo. O ganho de contexto deve vir de **recuperação seletiva** (buscar menos tasks, devolver texto enxuto). Injeção vetorial nativa fica como experimento separado, condicionado a um projector treinado por par (embedding de origem ↔ modelo alvo ↔ backend) e a um backend que aceite a entrada — o que conflita com "Moka não é motor de inferência" e "funciona sem IA generativa".

---

## 2. Distinção conceitual

| Noção | O que é | Quem produz | Serve para |
|---|---|---|---|
| **Token** | Unidade simbólica do vocabulário do modelo | Tokenizer | Entrada/saída textual e faturamento |
| **Token ID** | Índice inteiro do token no vocabulário | Tokenizer | Lookup na matriz de embedding do modelo |
| **Embedding de recuperação** (`retrieval embedding`) | Vetor de um texto em um espaço semântico próprio | Modelo de embeddings (Sentence Transformers) | Busca, similaridade, ranking, índice vetorial |
| **Embedding de entrada de modelo** (`model-input embedding`) | Vetor compatível com a camada de entrada de um modelo generativo específico | Modelo generativo, ou projector treinado | Ocupar posições na sequência de entrada |

**[FACT]** O fluxo textual é: texto → tokenizer → IDs → *embedding layer* → vetores internos → Transformer. O texto é uma **modalidade de entrada**; a representação interna é vetorial.

**[FACT]** vLLM declara explicitamente que "the model is not limited to processing only the embeddings corresponding to its token vocabulary" — ou seja, a restrição a texto é da interface, não do Transformer.

**[INFERENCE]** Portanto, "retrieval embedding" e "model-input embedding" são coisas diferentes mesmo quando a dimensão coincide. Um vetor de 384 dimensões do `paraphrase-multilingual-MiniLM-L12-v2` não é um vetor de 384 dimensões do espaço oculto de um modelo generativo. **Dimensão igual não implica compatibilidade semântica.**

---

## 3. Matriz de compatibilidade

| Backend | Aceita entrada contínua | Formato / restrições | Evidência | Verificação | Confidence |
|---|---|---|---|---|---|
| **vLLM** | Sim | `prompt_embeds` em base64, shape `(num_tokens, hidden_size)`, exige `--enable-prompt-embeds`. Offline via `EmbedsPrompt`. Completions: **não** aplica chat template (quem chama tem de embutir o prompt já templatizado). Chat Completions: aplica o template **ao redor** das partes `prompt_embeds` (embutir a conversa completa duplica o template). Permite parte `prompt_embeds` como `reasoning`. Pode derrubar o engine com shape incorreto — "only enable this flag for trusted users". Memória: embeddings ficam em host memory pinned (sem UVA são copiados para a GPU e **não** entram no cálculo do KV cache — risco de OOM). | `docs.vllm.ai/en/latest/features/prompt_embeds/` (acesso 2026-12-10) | **Verificado nesta passagem** | HIGH |
| **SGLang** | Sim | `/generate` aceita `input_embeds` (`List[List[float]]`), alternativo a `text`/`input_ids`. Restrições de `generate` com embeddings não detalhadas. | `docs.sglang.io/docs/basic_usage/sampling_params`; `io_struct.py::GenerateReqInput` | Herdado (não reverificado) | MEDIUM |
| **llama.cpp** | Parcial | Nível C aceita embeddings (`llama_batch.embd`, `llama_batch_ext.set_token_embd()`). Server HTTP (`llama-server`): **não verificado**. | `src/llama-batch.h` | Herdado | MEDIUM (C) / **UNKNOWN** (HTTP) |
| **HF transformers** | Sim | `inputs_embeds` em `generate`. Evidência indireta: vLLM documenta receber "prompt embeddings from Hugging Face Transformers models". | Doc vLLM + API de `GenerationMixin` | Herdado (indireto) | MEDIUM |
| **TGI** | **UNKNOWN** | Não pesquisado. | — | — | — |
| **Providers hospedados** | **UNKNOWN** | OpenAI/Anthropic/Google não pesquisados nesta passagem. Nada indica suporte a entrada vetorial arbitrária; a ausência **não** foi comprovada. | — | — | — |

**Restrição transversal [INFERENCE]:** como o formato é sempre `(num_tokens, hidden_size)`, o número de posições consumidas é proporcional ao conteúdo representado — não ao tamanho do arquivo vetorial. Injetar N vetores ocupa N posições, exatamente como N tokens.

---

## 4. OpenCode: o que o contrato real permite

**[FACT — local]** `C:\Users\Quitto\.config\opencode\package-lock.json` fixa `@ai-sdk/provider@3.0.8` e **`@opencode-ai/plugin@1.18.3`**; **não existe `node_modules`** nesse diretório (nenhum typings instalado localmente).

**[FACT]** Em `@opencode/plugin@2.5.1`, o arquivo `dist/promise/aisdk.d.ts` declara:

```ts
export interface AISDKHooks {
  sdk: { readonly model: Model.Info; readonly package: string; readonly options: Record<string, any>; sdk?: any }
  language: { readonly model: Model.Info; readonly sdk: any; readonly options: Record<string, any>; language?: LanguageModelV3 }
}
export interface AISDKDomain { readonly hook: ModelHooks<AISDKHooks> }
```

**[FACT]** `dist/promise/registration.d.ts` define `ModelHooks` como `(name, callback, options?) => Promise<Registration>`, com `ModelHookOptions.providerID` opcional para restringir o hook a um provider.

**[INFERENCE]** Portanto existe um ponto real de substituição do modelo de linguagem: um hook `language` pode receber/prover um `LanguageModelV3`. Esse é o gancho que um shim TypeScript usaria.

**[FACT — herdado]** `LanguageModelV3Prompt` é uma lista de `LanguageModelV3Message`, cujas partes são `TextPart | FilePart | ReasoningPart | ToolCallPart | ToolResultPart | ToolApprovalResponsePart`, mais `providerOptions?: SharedV3ProviderOptions`. **Não existe parte de embedding.**

**[INFERENCE]** Consequência: um vetor só pode atravessar o runtime (a) dentro de `providerOptions` (metadado opaco para o provider) ou (b) reescrevendo o corpo HTTP nativo via *raw HTTP body overlay*. Em ambos os casos, quem precisa **entender** o vetor é o backend de inferência — o OpenCode apenas o transporta. Um hook de plugin não cria suporte a entrada vetorial num provider que não a implementa.

**[UNKNOWN] Divergência de pacote/versão.** O pacote pinado localmente é `@opencode-ai/plugin@1.18.3` (nome distinto), e o caminho `dist/promise/aisdk.d.ts` **não existe** nessa versão (404 no CDN). Não foi possível determinar, sem instalar nada, **qual** pacote/versão o runtime instalado resolve para plugins, nem se o hook `language` existe nele. Qualquer integração depende de fixar versão/commit e ler o contrato efetivo do runtime alvo.

**[UNKNOWN]** Os membros de `AISDKDomain` não aparecem na documentação pública; a evidência é o `.d.ts` do pacote, não um contrato documentado.

---

## 5. Transporte Python ↔ TypeScript

**[PROPOSAL]** O caminho de menor atrito é o Moka expor um endpoint local **compatível com o protocolo OpenAI** (o próprio vLLM já é), e o shim TypeScript apenas encaminhar a requisição com `prompt_embeds`. As alternativas são JSON-RPC e stdio/IPC.

| Opção | Vantagens | Custos |
|---|---|---|
| HTTP local (OpenAI-compatible) | Contrato conhecido; o mesmo endpoint serve CLI/MCP/testes; fácil de medir | Exige processo escutando (daemon de fato) |
| JSON-RPC | Contrato explícito; menor superfície | Protocolo próprio para manter |
| stdio / IPC | Sem porta de rede | Ciclo de vida acoplado ao harness; ruim para múltiplos clientes |

**[INFERENCE]** Todos os caminhos exigem um processo vivo do lado Python — o que colide com a restrição "sem daemon obrigatório". Sob a restrição atual, o transporte só pode existir como **modo opcional**, nunca como requisito do Moka.

**[INFERENCE]** Nenhuma dessas opções elimina a serialização do **resultado** de uma tool MCP: o que o agente lê continua sendo texto no prompt. Elas servem apenas ao caminho experimental de inferência.

---

## 6. Custo, tokens e faturamento

**[FACT]** São grandezas distintas e não intercambiáveis:

| Grandeza | O que mede |
|---|---|
| Tokens de prompt | Unidades textuais inseridas na requisição |
| Tokens faturados | O que o provider cobra (regra própria) |
| Comprimento de sequência | Posições efetivamente processadas |
| Tamanho do payload vetorial | Bytes trafegados |
| Consumo de contexto | Janela ocupada |
| Memória/compute | CPU/GPU/RAM no backend |
| Latência | Tempo total |

**[INFERENCE]** Um vetor não é "texto grátis": ele ocupa posições, memória e compute. Menos tokens faturados não implica inferência mais barata.

**[INFERENCE]** No caso do Moka, o ganho real de contexto vem de **selecionar menos tasks**, não de codificar as mesmas tasks em vetores.

**[UNKNOWN]** Como providers hospedados faturam entradas não textuais — não pesquisado. Nenhum percentual de economia pode ser afirmado sem medição reprodutível (tokens de entrada, custo reportado, latência, memória, qualidade).

---

## 7. Versionamento e validação de adapters

**[PROPOSAL]** Um adapter é identificado pela tupla:

```text
(source_embedding_model + revision + dim + normalization + schema,
 projector + version + training provenance,
 target_model + revision + family,
 backend + tensor format + sequence semantics)
```

Trocar qualquer elemento pode invalidar o adapter. Níveis de validação sugeridos:

1. **Estrutural** — shape, dtype, finitude, dimensão esperada.
2. **Semântica** — o adapter produz saída interpretável? (avaliação em tarefas de referência)
3. **Comportamental** — o modelo executa corretamente com entrada mista (texto + embeddings)?
4. **Econômica** — custo/latência/qualidade medidos contra o baseline textual.

**[INFERENCE]** Não existe atalho: "mesma dimensão" não passa nem do nível 1 com garantia semântica.

---

## 8. Riscos e fallback

| Risco | Evidência | Mitigação |
|---|---|---|
| Shape incorreto derruba o engine | Aviso explícito na doc do vLLM | Validar shape antes de enviar; nunca expor a flag a usuários não confiáveis |
| Double-template no Chat Completions | Doc do vLLM | Embutir só o conteúdo, nunca a conversa templatizada |
| OOM por embeddings fora do cálculo de KV | Doc do vLLM (host memory pinned; sem UVA) | Limitar concorrência/tamanho; `--gpu-memory-utilization` |
| Acoplamento a um backend específico | Proposta depende de `--enable-prompt-embeds` | Tratar como capacidade opcional, nunca requisito |
| Contrato instável do harness | Divergência de pacote/versão (§4) | Fixar versão; verificar antes de implementar |
| Qualidade degradada sem evidência | Nenhuma medição feita | Comparar 3 condições (§9) antes de qualquer adoção |
| Migração de responsabilidade para JS | Stack Python | Manter cálculo e domínio em Python |
| Daemon obrigatório | Transporte exige processo vivo | Modo opcional; fallback textual sempre disponível |

**Cascata de fallback [PROPOSAL]:** backend sem suporte → adapter não validado → **retrieval seletivo com texto enxuto** (caminho padrão, sempre disponível).

---

## 9. As dez perguntas

| # | Pergunta | Resposta | Classificação |
|---|---|---|---|
| 1 | LLMs recebem vetores contínuos? | Sim, em motores que expõem essa entrada (vLLM, SGLang; llama.cpp no nível C). | **FACT** |
| 2 | Providers hospedados expõem equivalente? | Não verificado. | **UNKNOWN** |
| 3 | Embeddings de Sentence Transformers podem ser alinhados ao espaço de entrada de um LLM? | Tecnicamente sim, com projector treinado; nada indica que funcione sem treino. | **INFERENCE** |
| 4 | Que treinamento seria necessário? | Projeção/connector treinado por par (source ↔ target); literatura específica não pesquisada. | **UNKNOWN** (parcial) |
| 5 | O OpenCode expõe hooks que permitem payload não textual? | Existe hook `language` que substitui o `LanguageModelV3` (`@opencode/plugin@2.5.1`); o runtime instalado usa outro pacote/versão — não confirmado. | **FACT** (typings) / **UNKNOWN** (runtime) |
| 6 | `LanguageModelV3` aceita payload sem conversão textual? | Não como cidadão de primeira classe: não há parte de embedding; só `providerOptions` ou overlay do corpo HTTP. | **FACT — herdado** |
| 7 | Transporte Python ↔ TS? | HTTP local (OpenAI-compatible) é o menor atrito; JSON-RPC e stdio são alternativas. Todos exigem processo vivo. | **PROPOSAL** |
| 8 | Como providers faturam entrada não textual? | Não pesquisado. | **UNKNOWN** |
| 9 | Como versionar/validar adapters? | Tupla `(source, projector, target, backend)` + 4 níveis de validação. | **PROPOSAL** |
| 10 | Fallback quando não há suporte? | Retrieval seletivo com contexto textual enxuto. | **PROPOSAL** |

---

## 10. Consequências arquiteturais para o Moka

1. **Manter o Moka em Python.** Cálculo vetorial, domínio, persistência e busca permanecem no núcleo. O TypeScript, se existir, é shim.
2. **Não confundir as duas camadas.** Embedding de recuperação nunca é injetado como entrada neural sem adapter validado para aquele modelo/revisão/backend.
3. **Não prometer economia de tokens.** A evidência aponta o contrário: posições proporcionais ao conteúdo.
4. **Preservar AC-22.** Embeddings brutos não aparecem em respostas MCP comuns.
5. **Manter a independência.** Sem OpenCode obrigatório, sem provider obrigatório, sem daemon obrigatório, sem treinamento automático.
6. **Continuar a Fase 5–7 como planejado.** Busca semântica e ranking não dependem deste experimento.

---

## 11. Lacunas (o que este relatório não fecha)

- Providers hospedados: nenhuma verificação.
- Literatura de alinhamento (projector estilo LLaVA, prompt tuning): não pesquisada.
- Billing de entrada não textual: não pesquisado.
- TGI e `llama-server` HTTP: não verificados.
- Contrato efetivo do runtime OpenCode instalado: divergência de pacote/versão não resolvida.
- Qualquer medição de custo, latência ou qualidade: **nenhuma foi executada**.

---

## 12. Referências

Externas (acesso em 2026-12-10):

1. vLLM — Prompt Embedding Inputs: `https://docs.vllm.ai/en/latest/features/prompt_embeds/`
2. `@opencode/plugin@2.5.1` — `dist/promise/aisdk.d.ts`: `https://cdn.jsdelivr.net/npm/@opencode/plugin@2.5.1/dist/promise/aisdk.d.ts`
3. `@opencode/plugin@2.5.1` — `dist/promise/registration.d.ts`: `https://cdn.jsdelivr.net/npm/@opencode/plugin@2.5.1/dist/promise/registration.d.ts`
4. SGLang — sampling params (`input_embeds`): `https://docs.sglang.io/docs/basic_usage/sampling_params`
5. llama.cpp — `src/llama-batch.h` (`llama_batch.embd`)
6. Model Context Protocol — especificação: `https://modelcontextprotocol.io/specification`
7. Vercel AI SDK — provider management: `https://ai-sdk.dev/docs/ai-sdk-core/provider-management`
8. OpenCode — documentação de plugins: `https://opencode.ai/docs/plugins/`

Locais:

1. `pyproject.toml` — `requires-python >=3.14`; `sentence-transformers>=6.3.0`.
2. `src/moka/infra/embeddings/EmbeddingService.py` — protótipo incompleto.
3. `.agents/specs/moka-architecture.md` — contrato de arquitetura.
4. `.agents/specs/GENERAL_SPECIFICATION.md` — spec de produto (§11, §13, §21, §22).
5. `C:\Users\Quitto\.config\opencode\package-lock.json` — `@opencode-ai/plugin@1.18.3`, `@ai-sdk/provider@3.0.8`; sem `node_modules`.

---

## 13. Proveniência e honestidade sobre a verificação

Este relatório foi consolidado pelo agente principal a partir de um levantamento delegado (research-agent) que **esgotou seu orçamento de passos antes de gravar** e **não tinha permissão de escrita** para criar o arquivo. O levantamento anterior produziu as §§3 (SGLang, llama.cpp, HF), 4 (tipos de `LanguageModelV3Prompt`) e 8.

O agente principal verificou diretamente nesta passagem: a página do vLLM (§3, HIGH), os dois `.d.ts` de `@opencode/plugin@2.5.1` (§4) e o lock local do OpenCode (§4). Tudo o que não passou por verificação está marcado como **[FACT — herdado]**, **[INFERENCE]** ou **[UNKNOWN]** — nunca como fato estabelecido.

Nenhum código foi executado, nenhuma dependência foi instalada, nenhum modelo foi baixado, nenhum servidor de inferência foi iniciado e nenhuma medição de custo foi realizada.
