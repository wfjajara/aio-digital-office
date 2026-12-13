# RELATORIO-NSD-NOMES-2026-12-12

**Rotina:** Checagem leve de nomes NS-D (itens novos/modificados nas últimas 24h)
**Data/hora (America/Caracas):** 2026-12-12T09:00:00-04:00 (janela: desde 2026-12-11T13:01:17Z, relatório anterior)
**Escopo:** busca Dropbox `last_modified_after=2026-12-11T13:00:00Z` / `last_modified_before=2026-12-12T13:00:00Z`, query `a` (15 matches, has_more=false) e `2026` (14 matches, subconjunto); conferência direta de `/00 — ÍNDICE E GOVERNANÇA/`, da raiz (vs `RELATORIO-INV-RAIZ-2026-12-12.md`) e de `/99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/2026-12-12/`. Comparado com `RELATORIO-NSD-NOMES-2026-12-11.md`.
**Ação:** somente leitura + este relatório. **Nenhum renome/movimento/exclusão/alteração de permissão.** NS-LOG não escrito (regra desta rotina + concorrência).

## Resumo
- Itens checados: **20** (14 arquivos via busca na janela + 1 arquivo na raiz já incluído na busca + 5 cópias de backup de governança; pasta `2026-12-12/` conferida). Áreas: `/00`, raiz, `/99/.../Relatórios de saúde e auditorias — Dropbox/` e `/99/.../Backups governança/2026-12-12/`. Nenhum item novo fora dessas áreas.
- Violações bloqueantes claras: **0**. Sem espaços duplos, sem caracteres problemáticos (`? * : " < > | \` ou trailing), extensões `.md`/`.json` coerentes.
- Alertas/sugestões (baixo impacto, só sugestão): **3 tipos** abaixo.

## Alertas (só sugestão, não aplicar)

| Item | Tipo | Problema | Correção sugerida (NÃO aplicar sem aprovação) |
|---|---|---|---|
| `/ROTEAMENTO-A-ROTEAR-2026-12-12.md` (id:R0dSpLSZfuUAAAAAAAAPlw, mod. 2026-12-12T12:33:50Z) | arquivo na raiz | Prefixo difere do padrão `RELATORIO-<tipo>-AAAA-MM-DD.md` dos demais relatórios (alerta registrado em 2026-12-10/11; persiste) e está solto na raiz, fora de `99/Relatórios...` (raiz tinha 0 arquivos soltos no `RELATORIO-INV-RAIZ-2026-12-12.md` das 05:15-04:00) | `RELATORIO-ROTEAMENTO-A-ROTEAR-2026-12-12.md` em `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/`, somente se a rotina correspondente for unificada; mover/renomear exige aprovação explícita |
| `/99 — ARQUIVO GLOBAL & HISTÓRICO/Relatórios de saúde e auditorias — Dropbox/RELATORIO-SAÚDE-2026-12-11.md` (mod. 2026-12-11T16:31:15Z) | arquivo | Acento `Ú` fora do padrão ASCII maiúsculo dos demais tipos (`CORRECOES`, `PRESENCA` sem acento); pode atrapalhar busca/filtros por texto exato (alerta de 2026-12-11 persiste; item modificado nesta janela) | Em execuções futuras usar `RELATORIO-SAUDE-AAAA-MM-DD.md`; não renomear o existente sem aprovação |
| `/00 — ÍNDICE E GOVERNANÇA/scope-fechar-os-807-compartilhados.md` (id:R0dSpLSZfuUAAAAAAAAPjQ, mod. 2026-12-12T04:26:39Z) | arquivo | Nome novo em minúsculas com hífens, sem data ISO e sem padrão dos nomes-âncora/tipos de `/00` (`DECISOES-GOVERNANCA-AAAA-MM-DD.md`, `NS-D ...`, âncoras fixas); incoerente com títulos repetitivos em maiúsculas da pasta | Para novos itens do mesmo tipo, sugerido `SCOPE-FECHAR-OS-807-COMPARTILHADOS-2026-12-12.md`; só sugestão, não renomear sem aprovação |

## Demais itens checados: OK (sem violação)

- Relatórios de 2026-12-12 em `.../Relatórios de saúde e auditorias — Dropbox/`: `RELATORIO-CORRECOES-SEGURAS-2026-12-12.md`, `RELATORIO-LINKS-2026-12-12.md`, `RELATORIO-INV-RAIZ-2026-12-12.md` — padrão `RELATORIO-<TIPO>-2026-12-12.md` consistente.
- Relatórios de 2026-12-11 modificados nesta janela na mesma pasta: `RELATORIO-SMOKE-CANONICOS-2026-12-11.md` (2026-12-12T02:32:34Z), `RELATORIO-HIGIENE-2026-12-11.md` (2026-12-12T02:30:36Z), `RELATORIO-AUDITORIA-INTEGRIDADE-2026-12-11.md`, `RELATORIO-PRESENCA-CRUZADA-2026-12-11.md`, `RELATORIO-FECHAMENTO-DIARIO-2026-12-11.md`, `RELATORIO-NSLOG-PATHS-2026-12-11.md`, `RELATORIO-NSLOG-2026-12-11.md`, `RELATORIO-NSD-NOMES-2026-12-11.md` — padrão consistente; data no nome coerente com a execução referida.
- Backups governança: pasta `2026-12-12/` (data ISO, OK) com 5 cópias modificadas em 2026-12-12T08:47-08:48Z — `LLM-ENTRY.md`, `INDICE — ONDE SALVO ISSO.md`, `SELO_GOVERNANCA.json`, `padrao_raiz_manifest.json`, `ns-log-drives.md` — nomes espelham os originais de `/00`, OK.
- Raiz vs `RELATORIO-INV-RAIZ-2026-12-12.md`: 16/16 pastas canônicas com mesmos IDs/timestamps; único item novo na raiz nesta janela é o alerta `ROTEAMENTO-A-ROTEAR-2026-12-12.md` acima.

## Verificação de padrões aplicada
- Prefixo por pasta canônica: relatórios em `99/Relatórios...` seguem `RELATORIO-*` exceto os alertas; governança em `/00` mantém nomes-âncora.
- Caracteres problemáticos / espaços duplos / trailing: nenhum nos itens checados.
- Extensões: `.md` (relatórios/âncoras) e `.json` (selo/manifesto) coerentes; pastas sem extensão.
- Maiúsculas/minúsculas e acentos: consistentes exceto `RELATORIO-SAÚDE-*` e `scope-fechar-os-807-compartilhados.md` (alertas) e os nomes-âncora em minúsculas já estabelecidos.

## Top sugestão (não executar)
1. **Unificar o destino/prefixo dos relatórios de rotina** (incluindo o roteamento, hoje na raiz) e padronizar tipos sem acento (`SAUDE`) e, em `/00`, novos documentos com maiúsculas + data ISO. Não renomear agora; requer confirmação explícita e ajuste da rotina/skill correspondente.

## Limites / notas
- Nenhum item renomeado, movido ou apagado. Nenhuma permissão/compartilhamento alterado.
- NS-LOG-DRIVES.md não foi alterado (regra desta rotina + concorrência de escritor único).
- Conteúdo dos arquivos não foi lido além dos relatórios de referência; checagem de nomes/metadados/estrutura.
- Método: busca por modificação nas últimas 24h; itens sem letra `a` no nome/conteúdo e sem `2026` no nome não seriam capturados — mitigado pela conferência direta de raiz, `/00` e pasta de backup do dia; nenhum item novo fora de `/00`, raiz e `/99` foi indicado.
