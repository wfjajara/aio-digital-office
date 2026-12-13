[NSD-ID]       NS-D 1.0
[NSD-VERSAO]   v1.0
[NSD-ESTADO]   vigente
[NSD-ORIGEM]   Genspark Super Agent | 2026-11-07T18:11:15-04:00 | 4bffe9a0
[NSD-ESCOPO]   Dropbox

---

# NS-D 1.0 — Contrato de Estrutura dos Drives

**Versão:** v1.0 · **Data:** 2026-11-07 · **Autor:** Genspark Super Agent
**Escopo:** Google Drive · Dropbox · Box
**Relação com o NS-1.3:** paralelo, não derivado. O NS-1.3 governa o Notion; este governa os drives. Regras diferentes porque os objetos são diferentes.

---

## Por que um contrato separado

O Notion não tem hierarquia navegável — por isso 14 containers **planos** na raiz e a busca como navegação.
Um drive **já é** uma árvore. Copiar a raiz plana para um drive importaria a solução de um problema que ali não existe.

O que os dois compartilham é o essencial: **prefixo único, nome com versão, identidade, retenção e registro de quem passou.**

---

## Regra 1 — A raiz é pequena e numerada

Toda pasta de topo começa com **dois dígitos e um travessão**, e cada número é **único no drive**. Dois `00` é violação, não estilo.

```
00 — ÍNDICE E GOVERNANÇA
01 — PROJETOS ATIVOS
02 — CENTRAL DE PROJETOS
03 — AIO Money — Projeto Oficial
04 — HUMANOVA — Projeto Oficial
05 — AIO — Operação & Sistemas
06 — SISTEMAS COMPARTILHADOS
07 — ECOSYSTEM MASTER REPOSITORY
08 — INTEGRAÇÕES ENTRE PROJETOS
98 — QUARENTENA
99 — ARQUIVO GLOBAL & HISTÓRICO
```

Faixas: `00–09` áreas vivas · `90–97` reservado · `98` quarentena · `99` arquivo permanente.

## Regra 2 — Nada mora na raiz

**Nenhum arquivo solto na raiz.** Arquivo novo nasce dentro de uma pasta numerada.
Na raiz só existem pastas numeradas e, no máximo, este contrato e o índice.

Um arquivo na raiz é violação detectável: é o primeiro item que a auditoria acusa.

## Regra 3 — Nome de arquivo com versão

`AAAA-MM-DD — Tema — vX.Y.ext` para documentos novos.

Quando o documento já tem padrão próprio e consolidado (`AIO-…`, `MAP-DOC-…`), ele é **legado aceito** e não é renomeado. Mesma decisão do NS-1.3: renomear em massa quebra referências e o ganho é cosmético.

## Regra 4 — Quarentena antes de exclusão

Nada é apagado. Item duvidoso vai para `98 — QUARENTENA`, em subpasta datada:

```
98 — QUARENTENA/01 — TRIAGEM 2026-11-07/
```

Prazo: **90 dias**. Depois disso, é candidato a exclusão — mas exclusão exige pedido explícito do responsável. Quarentena é reversível; exclusão não é.

`99 — ARQUIVO` é permanente e não tem prazo.

## Regra 5 — Toda movimentação deixa rastro

`00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md`, append-only, uma linha por operação:

```
2026-11-07T18:xx-04:00 | Genspark Super Agent | RENOMEOU | 00 — CENTRAL DE PROJETOS -> 02 — CENTRAL DE PROJETOS
2026-11-07T18:xx-04:00 | Genspark Super Agent | MOVEU   | <arquivo> -> 98 — QUARENTENA/01 — TRIAGEM 2026-11-07/
```

Ações permitidas: `CRIOU`, `MOVEU`, `RENOMEOU`, `ARQUIVOU`, `EDITOU`.

Sem o log, em três semanas ninguém sabe por que uma pasta mudou de nome — e a próxima LLM "corrige" o que já estava certo.

## Regra 6 — Identidade em documento de índice

Todo documento de governança do drive abre com:

```
[NSD-ID]       NS-D 1.0
[NSD-VERSAO]   v1.0
[NSD-ESTADO]   vigente | superado
[NSD-ORIGEM]   <LLM ou ferramenta> | <timestamp ISO> | <sha8 do conteúdo>
[NSD-ESCOPO]   Drive | Dropbox | Box
```

## Regra 7 — O que cada conector permite (e isso limita o contrato)

Medido em 2026-11-07:

| Drive | mover | criar pasta | O contrato pode... |
|---|---|---|---|
| **Dropbox** | sim | sim | ser **executado** |
| **Google Drive** | **não** | **não** | ser **publicado e auditado**, não aplicado |
| **Box** | **não** | **não** | ser **publicado e auditado**, não aplicado |

O contrato é o mesmo nos três. A **capacidade de aplicá-lo** não é. Quem escreve aqui precisa saber disso antes de prometer reorganização no Drive ou no Box.

## Regra 8 — Conformidade verificável

Um drive está conforme quando:

1. toda pasta de topo tem prefixo único de dois dígitos
2. não há arquivo solto na raiz
3. quarentena tem subpasta datada quando há item em triagem
4. o log existe e a última linha é coerente com o estado

Violação não é catástrofe — é item de relatório. O que não se admite é violação sem registro.

---

## Instrução para qualquer LLM

```
Você vai operar os drives do meu workspace (Google Drive, Dropbox, Box).

1. A raiz só tem pastas numeradas (00-09, 98, 99). NUNCA crie arquivo na raiz.
2. Cada número de prefixo é ÚNICO. Antes de criar pasta, verifique se o prefixo existe.
3. Nome de arquivo novo: AAAA-MM-DD — Tema — vX.Y.ext
4. NUNCA apague. Item duvidoso -> 98 — QUARENTENA/<NN — TRIAGEM AAAA-MM-DD>/
5. NUNCA renomeie pasta existente sem autorização explícita.
6. Toda movimentação: registre uma linha em 00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md
   timestamp | seu-nome | ACAO | origem -> destino
7. Se o conector não permitir mover (Google Drive e Box), NÃO improvise:
   relate o que deveria ser movido e onde, e deixe a execução para o responsável.
8. Ao terminar, informe os caminhos completos que tocou.
```

## O que este contrato não faz

- **Não impede** escrita por API. Detecta e atribui.
- **Não reorganiza** o Google Drive nem o Box — os conectores não expõem `move`.
- **Não renomeia** o acervo antigo em massa.
- **Não garante** obediência de outra LLM. Instrução é pedido; permissão de sistema é trava. Isso aqui é o pedido, bem colocado, no lugar onde a próxima LLM vai olhar.
