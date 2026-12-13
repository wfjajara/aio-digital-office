# DECISÕES DE GOVERNANÇA — 2026-12-10

[NSD-ID] DECISOES-GOVERNANCA
[NSD-VERSAO] v1.0
[NSD-ESTADO] vigente
[NSD-ORIGEM] OpenBot — Dropbox Steward (AG-02) | 2026-12-10T15:09:00-04:00
[NSD-ESCOPO] Dropbox — decisões técnicas aprovadas pelo dono em 2026-12-10

Autorização: mensagem do dono em 2026-12-10 — "decisão técnica é com você, autorizado, aprovado resolver agora".
Base: relatórios de 2026-12-10 (GOVERNANCA, DUPLICATAS, HIGIENE, AUDITORIA-INTEGRIDADE) na pasta de relatórios de 99.
Nada foi apagado. Nenhuma permissão ou compartilhamento foi alterado.

## D1 — Re-selo v3.5 da pasta 00
- Motivo: drift de conteúdo apenas no `padrao_raiz_manifest.json` (selado com 7.166 B / `cb349a…`; real 7.094 B desde 2026-12-07T01:57:41Z).
- Verificação: os outros 28 arquivos selados conferiam byte a byte; o conteúdo do manifesto foi lido e é coerente com a raiz e com as notas de 2026-12-06.
- Decisão: re-selar como **v3.5**, com hashes reais dos 29 arquivos após as correções de âncora (D5).
- Reversão: baixar a versão anterior de `SELO_GOVERNANCA.json` e `padrao_raiz_manifest.json` no histórico do Dropbox.

## D2 — G1: padrão de estrutura de projeto
- **Vigente: `_PADRAO_ESTRUTURA_v1.1.md`** (citado no LLM-ENTRY §1 item 9 e na decisão de 2026-11-07).
- `_PADRAO_ESTRUTURA_v1.md` permanece no lugar como **histórico**, sem renomear nem mover: evita quebrar referências e preserva o conteúdo.
- Consequência prática: projetos usam a árvore interna da v1.1 (`00` a `04`, `90`, `99`).

## D3 — G2: Papers de preservação r1 e r2 (AIO Digital Office)
- **Manter os dois.** `_r2` é a revisão posterior (23:17 vs 22:40 de 2026-11-23) e ambos estão na pasta de histórico do projeto.
- Nenhum movimento: a pasta é de preservação, não de trabalho corrente.

## D4 — G3: espelho 04 vs 05/01
- **`/04 — AIO — Operação & Sistemas` é a casa canônica** (pasta permitida na raiz pelo manifesto).
- `/05 — SISTEMAS COMPARTILHADOS/01 — AIO — Operação & Sistemas` tem as mesmas 8 subpastas e fica como **espelho de integração, somente leitura**.
- Regra prática: gravações vão para 04; o espelho não recebe arquivo novo. Consolidação (mover ou remover espelho) só com pedido nomeado do dono.

## D5 — Âncoras corrigidas
- `LLM-ENTRY.md`: auditorias de 2026-11-18 apontam para 99; `04 — AIO — Operação & Sistemas`; exceção PONTE-PROBE encerrada; `audit_dropbox.py` removido; `nivel4/` → `NÍVEL 4 — LEITURA READ-ONLY`; selo v3.5.
- `INDICE — ONDE SALVO ISSO.md`: NS-D 1.4 como norma; 05 e 06 com números corretos; `90 — Staging`; 98 sem triagem datada; backups em `99/Backups governança`; raiz com 16 pastas.

## D6 — O que continua exigindo o dono
- Revogar ou converter os 222 links públicos sem expiração (mexe em compartilhamento).
- Consolidar o espelho 05/01 (move pasta).
- Arquivar relatórios de 00 com mais de 60 dias (vencem a partir de 2027-01-07).

## D7 — Registro
- Uma linha no `ns-log-drives.md` (append-only) registra esta execução.
