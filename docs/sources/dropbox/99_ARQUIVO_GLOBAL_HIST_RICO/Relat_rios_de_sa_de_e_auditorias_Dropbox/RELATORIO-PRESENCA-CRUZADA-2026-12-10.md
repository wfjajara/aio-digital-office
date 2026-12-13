# RELATORIO-PRESENCA-CRUZADA-2026-12-10

**Data/hora (America/Caracas):** atualizada em 2026-12-10 após respostas do Box Steward e do Google Drive Steward
**Rotina:** Dropbox — presença Box/Drive dry-run (diário)
**Modo:** somente leitura no Dropbox + publicação deste relatório e do snapshot do Box. Nenhum movimento, renome, exclusão ou alteração de permissão. Box e Google Drive não foram alterados.

## Fontes consultadas
- **Dropbox (WFJA, MCP dropbox):** listagem da raiz em 2026-12-10 — 16 entradas, todas pastas. Evidência direta.
- **Box:** snapshot de raiz de 2026-12-10 gerado pelo Box Steward (solicitado hoje por mensagem direta), publicado em 99 como `RELATORIO-PRESENCA-BOX-2026-12-10.md`. 11 pastas, 0 arquivos soltos.
- **Google Drive:** snapshot de raiz de 2026-12-10 do Google Drive Steward (30 pastas no topo, wfja.jara@gmail.com), publicado em 99 como `RELATORIO-PRESENCA-GOOGLE-DRIVE-2026-12-10.md`, comparado pelo Dropbox Steward contra as 16 canônicas.

## Matriz de presença (16 pastas da raiz, incluindo 00)
| Caminho canônico (Dropbox) | Dropbox | Box | Google Drive | Observação |
|---|---|---|---|---|
| /00 — ÍNDICE E GOVERNANÇA | Presente | Presente (id 435614423397) | Presente |  |
| /01 — PROJETOS ATIVOS | Presente | Presente (id 435453014296) | Presente |  |
| /02 — AIO Money — Official Project — EN | Presente | Presente (sem prefixo) | Divergente (sem prefixo) | Nome legado no Box |
| /03 — AIO Money — Projeto Oficial — PT-BR | Presente | Presente (sem prefixo) | Divergente (prefixo/nome) | Nome legado no Box |
| /04 — AIO — Operação & Sistemas | Presente | Presente (sem prefixo) | Divergente (01/05/sem prefixo) | Nome legado no Box |
| /05 — SISTEMAS COMPARTILHADOS | Presente | Presente como `06 — SISTEMAS COMPARTILHADOS` | Divergente (02/06) | Prefixo divergente: 05 no Dropbox, 06 no Box |
| /06 — CENTRAL DE PROJETOS | Presente | Ausente | Divergente (00/02) |  |
| /07 — ECOSYSTEM MASTER REPOSITORY | Presente | Presente (id 436543640480) | Presente |  |
| /08 — INTEGRAÇÕES ENTRE PROJETOS | Presente | Presente (id 435614720485) | Presente |  |
| /09 — TESTE OPERACIONAL ChatGPT 2026-11-17 | Presente | Ausente | Ausente |  |
| /10 — ChatGPT Library Archive — 2026-11-13 | Presente | Presente (sem prefixo) | Ausente | Nome legado no Box |
| /11 — Documentos do Paper | Presente | Ausente | Divergente (sem prefixo) |  |
| /12 — Google AI Studio | Presente | Ausente | Divergente (sem prefixo, x2) |  |
| /13 — Memoria LLM | Presente | Ausente | Ausente |  |
| /98 — QUARENTENA DE RECONCILIAÇÃO | Presente | Presente (id 435453458367) | Presente |  |
| /99 — ARQUIVO GLOBAL & HISTÓRICO | Presente | Presente (id 435454996564) | Presente |  |

## Resumo por fonte
- **Dropbox:** 16/16 pastas canônicas presentes; 0 itens soltos na raiz.
- **Box:** **11/16 presentes** (69%); 5 ausentes (`06`, `09`, `11`, `12`, `13`).
- **Google Drive:** **6/16 presentes exatos, 7 divergentes (tema presente, prefixo/nome diferente ou duplicado) e 3 ausentes no topo** (`09`, `10`, `13`).

## Divergências principais
1. **Prefixo trocado:** `SISTEMAS COMPARTILHADOS` é `05` no Dropbox e `06` no Box. Não é ausência, é divergência de numeração; a NS-D 1.4 vale para o Dropbox.
2. **5 pastas canônicas ausentes no Box:** `06 — CENTRAL DE PROJETOS`, `09 — TESTE OPERACIONAL`, `11 — Documentos do Paper`, `12 — Google AI Studio`, `13 — Memoria LLM`.
3. **4 pastas legadas no Box sem prefixo numérico** (AIO Money EN/PT-BR, AIO Operação, ChatGPT Library Archive). A NS-D 1.4 §3 as admite como legadas.

4. **Google Drive com prefixos múltiplos:** os mesmos temas aparecem em 00/02, 01/05 e sem prefixo; 6 exatos, 7 divergentes, 3 ausentes no topo. Detalhe em `RELATORIO-PRESENCA-GOOGLE-DRIVE-2026-12-10.md`.

## Pendências
1. Decidir o prefixo canônico de SISTEMAS COMPARTILHADOS: 05 no Dropbox, 06 no Box e no Drive (há também `02 —` no Drive). Nenhuma renomeação foi feita.
2. Decidir se as ausências são intencionais: 5 no Box (`06`, `09`, `11`, `12`, `13`) e 3 no topo do Drive (`09`, `10`, `13`). Nada será replicado sem pedido do dono.
3. Drive tem duplicatas por tema no topo (CENTRAL 00/02, AIO Operação 01/05/sem prefixo, Google AI Studio sem prefixo x2); conteúdo não comparado.

## Limites
- Comparação por nome de pasta no nível raiz, não item a item; sem hash nem conteúdo.
- Ausência no topo de uma fonte não prova ausência de conteúdo em subpastas dessa fonte.
- NS-LOG não foi escrito por esta atualização.
