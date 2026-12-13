# LLM-ENTRY — Ponto de entrada para qualquer LLM, agente ou ferramenta

[NSD-ID]       LLM-ENTRY
[NSD-VERSAO]   v1.0
[NSD-ESTADO]   vigente
[NSD-ORIGEM]   OpenBot — agente dropbox | 2026-11-18
[NSD-ESCOPO]   Dropbox — leitura obrigatória antes de qualquer ação neste drive

---

> **Este arquivo é um índice de leitura, não uma norma.** A autoridade sobre a raiz é a
> `NS-D 1.4 — Contrato de Pastas dos Drives (Mapa Harmonia GPT) — 2026-11-17.md`. Em caso de conflito, vale a NS-D 1.4.
> A NS-D 1.3 permanece como histórico (decisão P2, 2026-11-18). Nada aqui cria, substitui ou altera regra existente.

## 1. Ordem de leitura (faça nesta ordem)

1. Este arquivo — regras duras e mapa vigente.
2. `NS-D 1.4 — Contrato de Pastas dos Drives (Mapa Harmonia GPT) — 2026-11-17.md` — norma prevalecente da raiz; substitui a 1.3.
3. `LEIA-ME — GOVERNANÇA PROTEGIDA (NÃO ALTERAR).md` — o que não mexer em `00`.
4. `INDICE — ONDE SALVO ISSO.md` — roteamento de arquivos.
5. `POLITICA_DE_ACESSO.md` — por que a proteção é detecção + restauração, não bloqueio.
6. `ÍNDICE MESTRE — Dropbox — 2026-11-18.md` — inventário (3.070 objetos na origem).
7. `AUDITORIA DROPBOX — 2026-11-18.md` e `AUDITORIA DROPBOX — Duplicatas — 2026-11-18.md` — estado das mudanças (arquivadas em `99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/` desde 2026-12-06).
8. `METADADOS — * — 2026-11-18.md` — inventário por área.
9. `_PADRAO_ESTRUTURA_v1.1.md` — **somente** para árvore interna de projeto; não é a raiz.

## 2. Regras duras (NS-D 1.4 §4; NS-D 1.3 §8 complementa onde não há conflito)

| Ação | Sem perguntar? |
|---|---|
| Ler, inventariar, auditar, relatar | sim |
| Criar arquivo em pasta existente | sim |
| Mover arquivo para a pasta que o `INDICE` define | sim |
| Mover item duvidoso para `98` | sim |
| Criar pasta de topo | **não** — autorização escrita de WFJA |
| Renomear, mover ou apagar pasta | **não** — autorização escrita de WFJA |
| Criar ou alterar arquivo na raiz | **não** |
| Alterar NS-D, `padrao_raiz_manifest.json` ou `SELO_GOVERNANCA.json` | **não** |
| Apagar qualquer coisa | **nunca**, sem pedido escrito do dono (NS-D §4) |

"Autorização escrita" = mensagem do dono citando a ação, ou linha `APROVOU` prévia no `NS-LOG-DRIVES.md`.

## 3. Mapa vigente da raiz (observado em 2026-11-18)

| Pasta | Papel |
|---|---|
| `00 — ÍNDICE E GOVERNANÇA` | contrato, índices, auditorias, metadados — **protegida** |
| `01 — PROJETOS ATIVOS` | 7 projetos, cada um com `00`–`04`, `90`, `99` |
| `04 — AIO — Operação & Sistemas` | área operacional (legado aceito) |
| `05 — SISTEMAS COMPARTILHADOS` | bases e infra compartilhadas |
| `06 — CENTRAL DE PROJETOS` | central de projetos |
| `07 — ECOSYSTEM MASTER REPOSITORY` | **espelho institucional** — manter intacto; restam só `06 — ECOSSISTEMA E GOVERNANÇA` e `07 — DROPBOX E SINCRONIZAÇÃO` |
| `08 — INTEGRAÇÕES ENTRE PROJETOS` | material que cruza projetos |
| `98 — QUARENTENA DE RECONCILIAÇÃO` | itens duvidosos/duplicados, prazo de 90 dias |
| `99 — ARQUIVO GLOBAL & HISTÓRICO` | arquivo permanente, sem prazo |

**Exceção encerrada em 2026-12-06:** `PONTE-PROBE-93593.md` foi arquivado em `99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/` (14 B; NS-LOG 2026-12-06T17:30:00-04:00). Verificado em 2026-12-10: a raiz não tem arquivo solto.

### Projetos em `01 — PROJETOS ATIVOS`

AIO Digital Office · HUMANOVA · Second Brain · AIO Money · Prop Intelligence · Prop Trade · Venture Builder.

Cada projeto segue a árvore interna `_PADRAO_ESTRUTURA_v1.1.md`:
`00 Governança & Índice` · `01 Fontes Canônicas Aprovadas` · `02 Trabalho em Andamento` ·
`03 Entregáveis & Releases` · `04 Testes & Evidências` · `90 Staging` · `99 Histórico & Arquivo`.

## 4. Roteamento rápido

| O que é | Onde vai |
|---|---|
| Documento de projeto | pasta do projeto |
| Projeto novo | `01 — PROJETOS ATIVOS` |
| Cruza dois ou mais projetos | `08 — INTEGRAÇÕES ENTRE PROJETOS` |
| Base/infra usada por todos | `05 — SISTEMAS COMPARTILHADOS` |
| Não sei onde vai | `90 — Staging` do domínio **e avise o dono** |
| Versão antiga substituída | `99` do domínio — **nunca apague** |
| Duplicado/duvidoso/obsoleto | `98 — QUARENTENA/...` |
| Ponteiro `.paper` | onde o documento pertence |

## 5. Nomes de arquivo

`AAAA-MM-DD — Tema — vX.Y.ext`. Padrões consolidados (`AIO-…`, `MAP-DOC-…`) são legado aceito — não renomear em massa.
Proibido: `< > : " | ? *`, espaço duplo, ponto final, mais de 180 caracteres.

## 6. Rastro e verificação

Toda operação vai para `00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md`, append-only:
`AAAA-MM-DDThh:mm:ss-04:00 | agente | CRIOU|MOVEU|RENOMEOU|ARQUIVOU|EDITOU | origem -> destino`.

Verificação: `python3 verificar_governanca.py` (selo). O antigo `audit_dropbox.py` não existe na conta desde a limpeza de 2026-12-06; a estrutura é conferida pelas rotinas de smoke test e de auditoria de integridade.
A proteção é **detecção + restauração**, não bloqueio (NS-D §9): um agente consegue violar, mas a violação fica provada e reversível.

## 7. Selo vigente (v3.5)

O `SELO_GOVERNANCA.json` foi recalculado para **v3.5 em 2026-12-10** e cobre os **29 arquivos** de `00 — ÍNDICE E GOVERNANÇA`. Cada entrada guarda `content_hash` nativo do Dropbox, bytes, `server_modified` e `file_id`; o `selo_sha256` é o SHA-256 do JSON canônico do dicionário `arquivos` (sort_keys, separadores `,` e `:`, UTF-8). `ns-log-drives.md` (append-only) e o próprio selo são excluídos por design.

O kit nível 4 fica em `00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY/` (10 itens). A pasta `02 — OPCIONAIS NÃO ADOTADOS` existe apenas dentro de `00 — ÍNDICE E GOVERNANÇA/placeholders-legados/99 — ARQUIVO GLOBAL & HISTÓRICO/`, como legado.

O bloco `selo` do `padrao_raiz_manifest.json` aponta para o selo vigente, mas o `selo_sha256` canônico vive somente no `SELO_GOVERNANCA.json` (evita dependência circular entre os dois arquivos).

A norma prevalecente é a NS-D 1.4 (2026-11-17); a NS-D 1.3 segue como histórico. Este arquivo não cria nem altera regra.

---
Ponto de entrada criado por: OpenBot — agente dropbox. Autoridade: WFJA.
Atualizado em 2026-11-18: §7 reescrito após recálculo do selo para v2.4 e reancoragem do pacote.
Atualizado em 2026-12-10: âncoras corrigidas e selo recalculado para v3.5 (autorização do dono em 2026-12-10).
Alinhado em 2026-11-18 (P2): NS-D 1.4 confirmada como norma prevalecente.
