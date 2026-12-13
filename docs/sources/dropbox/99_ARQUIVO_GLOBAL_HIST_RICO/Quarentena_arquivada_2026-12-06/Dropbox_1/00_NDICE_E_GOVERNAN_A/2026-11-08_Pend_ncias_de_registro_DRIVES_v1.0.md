[NSD-ID]       PEND-DRIVES
[NSD-VERSAO]   v1.0
[NSD-ESTADO]   vigente
[NSD-ORIGEM]   Claude | 2026-11-08 | lista de pendências (NÃO é log; o log continua sendo o NS-LOG-DRIVES.md)
[NSD-ESCOPO]   Dropbox | Box

# Pendências de registro e conformidade — 2026-11-08

Este documento lista o que ainda falta para o estado de conformidade. Não substitui o `NS-LOG-DRIVES.md`, que continua sendo o único log append-only.

## 1. Linhas a acrescentar ao final do NS-LOG-DRIVES.md (ação do dono)

```
2026-11-08T17:05:13-04:00 | Claude | CRIOU | (novo) -> 00 — ÍNDICE E GOVERNANÇA/2026-11-08 — Inventário Dropbox — v1.0.md
2026-11-08T17:09:49-04:00 | Claude | CRIOU | (novo) -> 00 — ÍNDICE E GOVERNANÇA/2026-11-08 — Inventário Dropbox — v1.1.md
```

Estado: pendente. O critério 4 da auditoria (NS-D §10) não fecha sem a primeira linha.

## 2. Inventário v1.0 com estado "vigente" (ação do dono)

`2026-11-08 — Inventário Dropbox — v1.0.md` ainda declara `[NSD-ESTADO] vigente`. A v1.1 o substitui. Para ficar um único vigente, trocar o estado da v1.0 para `superado` (edição manual) e movê-la para `99`.

## 3. CSV do inventário (ação do dono)

`2026-11-08 — Inventário Dropbox — v1.0.csv` (cerca de 300 KB) não está no Dropbox. A v1.1 remete a ele. Precisa ser enviado manualmente para `00`.

## 4. Selo de governança (ação do dono)

Rodar `verificar_governanca.py` localmente e registrar o resultado.

## 5. Edições sem autorização citada (ação do dono)

Alterações em `SELO_GOVERNANCA.json` e `padrao_raiz_manifest.json` sem "decisão do dono" citada no log. Para autorizar prospectivamente, o NS-D §8 aceita uma linha `APROVOU` no log, com a ação descrita.

## 6. Acesso às pastas 98 e 99 (ação do dono)

Ambas são mounts (pastas compartilhadas). Conferir no Dropbox web quem pode escrever.

## 7. Box: raiz fora do padrão (decisão do dono)

- Prefixos repetidos: `00` (duas pastas) e `02` (duas pastas).
- Raízes ausentes: `03`, `04`, `05`, `07`, `08` e `00 — ÍNDICE E GOVERNANÇA`.
- Arquivos soltos na raiz: 40 arquivos, incluindo `NS-D 1.0` e `_PADRAO_ESTRUTURA_v1.md`.
- Criar, renomear ou mover pastas de topo exige autorização escrita do dono (NS-D §8).

## 8. Arquivos com caractere proibido (decisão do dono)

25 arquivos listados no relatório. Os de `98` são triagem prevista. Os de `02 — OPCIONAIS` precisam de decisão.

## Limites

- Este documento não é log e não registra operações.
- Não foi verificado: hash de conteúdo, selo e a estrutura interna das pastas.
