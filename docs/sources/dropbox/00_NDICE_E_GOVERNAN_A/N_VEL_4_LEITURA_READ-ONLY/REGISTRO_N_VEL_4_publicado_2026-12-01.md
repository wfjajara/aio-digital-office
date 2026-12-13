# REGISTRO — NÍVEL 4 (credencial somente leitura) publicado no Dropbox

[NSD-ID] REG-NIVEL4-2026-12-01 · [NSD-DATA] 2026-12-01 · [NSD-AUTORIDADE] WFJA

## Autorização

Aprovação do dono WFJA em 2026-12-01, em resposta ao plano apresentado pelo Dropbox Steward:
publicar o kit de leitura read-only junto com a CREDENCIAL_LEITURA v2.1 em `00 — ÍNDICE E
GOVERNANÇA`, retirar o documento da quarentena e registrar. Nenhuma exclusão foi autorizada.

## Ações executadas (readback conferido)

| Ação | Caminho | file_id | bytes |
|---|---|---|---|
| Pasta criada | `/00 — ÍNDICE E GOVERNANÇA/NÍVEL 4 — LEITURA READ-ONLY` | `id:R0dSpLSZfuUAAAAAAAAPMQ` | — |
| Documento publicado (v2.1) | `.../CREDENCIAL_LEITURA — v2.1 — 2026-12-01.md` | `id:R0dSpLSZfuUAAAAAAAAPMg` | 10.703 |
| Kit de leitura | `.../dropbox_ro.py` | `id:R0dSpLSZfuUAAAAAAAAPMw` | 7.696 |
| v2.0 retirada da quarentena (movida) | `.../CREDENCIAL_LEITURA — v2.0 — superado 2026-12-01.md` | `id:R0dSpLSZfuUAAAAAAAAJ8w` | 7.688 |

- Origem da movimentação: `/98 — QUARENTENA DE RECONCILIAÇÃO/Dropbox/99 — ARQUIVO GLOBAL &
  HISTÓRICO/02 — OPCIONAIS NÃO ADOTADOS/CREDENCIAL_LEITURA.md` (mesmo file_id antes e depois).
- Nada foi apagado, renomeado de terceiros, sobrescrito, compartilhado ou teve permissão alterada.
- A v2.1 entrou byte-exata (10.703 bytes, igual ao arquivo de origem do dono). O `get_file_content`
  devolve um `\n` extra na leitura; a comparação byte a byte do arquivo mostra igualdade.

## Kit `dropbox_ro.py` — correções aplicadas antes da publicação

1. **Download binário**: `call()` devolvia texto UTF-8 decodificado; agora devolve bytes e só o JSON
   é decodificado, para que `.xlsx`, `.zip` e `.pdf` não sejam corrompidos.
2. **`list` paginado**: passou a seguir `has_more` com `list_folder/continue`; antes parava em 100.
3. **Saída UTF-8 no console do Windows**, para não quebrar em nomes com acento.

Classificador da trava testado offline: `missing_scope` → BLOQUEADO (correto); `from_lookup/not_found`
e `path/not_found` → PERMITIU (trava ausente); HTTP 500 → INCONCLUSIVO; sem `DBX_RO_TOKEN` → exit 3.

## Impacto no selo / tripwire

- `SELO_GOVERNANCA.json` v2.4 **não foi alterado**: re-selagem exige decisão específica do dono.
- `verificar_governanca.py` lista apenas **arquivos** da **raiz** de `00` (não recursivo). Conteúdo
  dentro de subpastas não entra no tripwire — por isso a publicação foi feita em subpasta e o
  selo continua verificável 32/32.
- **Achado de atenção:** há 6 arquivos na raiz de `00` que não estão no selo e fariam o tripwire
  acusar VIOLADO: `2026-11-22 — Relatório de Saúde…`, `2026-11-28 — Relatório de Saúde…`,
  `2026-11-29 — Relatório de Saúde…`, `AUDITORIA DROPBOX — 2026-11-22.md`,
  `AUDITORIA SEMANAL — DROPBOX — 2026-11-22.md`, `AUDITORIA SEMANAL — DROPBOX — 2026-11-29.md`.
  Nenhum foi movido: exige decisão humana (incluir no selo ou mover para subpasta de relatórios).

## Pendências

1. **(b) Dono** — criar o app `governanca-readonly-wfja` (Scoped, Full Dropbox, apenas
   `files.metadata.read` + `files.content.read`) e provar `list_folder` OK + `create_folder_v2`
   com `missing_scope`. Sem isso o Passo 7 não fecha e o Dropbox segue no nível 3.
2. **(b) Dono** — decidir destino dos 6 arquivos não selados da raiz de `00` (selo vs subpasta).
3. **(c) Técnico** — append ao `NS-LOG-DRIVES.md` preservando `file_id`: o MCP atual não tem
   operação de append/overwrite que conserve o ID. Este registro fica como trilha até haver meio seguro.
4. **(b) Dono** — pendências anteriores seguem: hash vigente no `padrao_raiz_manifest.json`,
   cópia oficial do par de `.xlsx` duplicado, retenção da quarentena 98 (vencimento ≈ 2027-02-05).

## Segurança

Nenhum segredo foi criado, lido ou registrado: App secret e refresh token permanecem fora do
Dropbox, conforme a regra 1 da CREDENCIAL_LEITURA v2.1.
