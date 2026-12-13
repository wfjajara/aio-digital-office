[NSD-ID] NS-D 1.4 · [NSD-ESTADO] vigente · [NSD-DATA] 2026-11-17 · [NSD-AUTORIDADE] WFJA
[NSD-SUBSTITUI] NS-D 1.3 (2026-11-07) — mantido no pacote de restauração como histórico

# CONTRATO DE PASTAS DOS DRIVES — MAPA HARMONIA GPT (NS-1.6)

## 1. Decisão do dono (2026-11-17, 10:18 — registrada no LEDGER do Notion)

O GPT/ChatGPT é o LLM principal do fluxo de trabalho e só enxerga Dropbox e Box via MCP.
O mapa de soberania passa a otimizar essa realidade:

| Nuvem | Papel a partir de 2026-11-17 |
|---|---|
| **Dropbox** | **REPOSITÓRIO PRINCIPAL** — janela de arquivos do GPT; trabalho ativo |
| **Box** | **COMPLEMENTAR** — estrutura, gestão documental, backup |
| **Notion** | REGISTRO DE GOVERNANÇA — LEDGER, PENDÊNCIAS, decisões (container 09) |
| **Google Drive** | ARQUIVO sob a guarda do agente Genspark (invisível ao GPT; Genspark faz a ponte) |

## 2. Estado medido em 2026-11-17 (inventários INV-PROV-1.0, coleta ao vivo)

| Nuvem | Arquivos | Pastas | Volume | Cota |
|---|---|---|---|---|
| Dropbox | 1.853 | 312 | 929 MB | 2 GB (GARGALO — papel de principal vale para o conjunto de trabalho ATIVO) |
| Box | 992 | 185 | 823 MB | folga ampla |
| Drive | 2.524 | 356 | 25,5 GB | 93% é espelho de backup do celular (`Backups do Android`, parado desde 15/11) |

Conjunto de trabalho real do Drive: ~1,8 GB. O acervo de 23,7 GB é backup do Redmi 2311DRK48I
(zip MIUI de 21,98 GB de 01/09/2025) — plano separado de migrar para conta Google dedicada.

## 3. Raiz do Dropbox — pastas canônicas

Raiz fica só com pastas (arquivo solto na raiz = violação → funil). Pastas permitidas
(segundo `padrao_raiz_manifest.json` v4 + containers vivos):

- `00 — ÍNDICE E GOVERNANÇA` (protegida — ver §5)
- `01 — PROJETOS ATIVOS`
- `02 — SISTEMAS COMPARTILHADOS` / `05 — SISTEMAS COMPARTILHADOS` / `06 — SISTEMAS COMPARTILHADOS`
- `07 — ECOSYSTEM MASTER REPOSITORY`
- `08 — INTEGRAÇÕES ENTRE PROJETOS`
- `AIO — Operação & Sistemas` · `AIO Money — Projeto Oficial — PT-BR` · `AIO Money — Official Project — EN`
- `ChatGPT Library Archive — 2026-11-13`
- `98 — QUARENTENA DE RECONCILIAÇÃO` (nada é apagado; violações esperam decisão)
- `99 — ARQUIVO GLOBAL & HISTÓRICO`

## 4. Regras operacionais (NS-1.4, vigentes)

1. **Busca antes de criar**: nome normalizado + inventário datado antes de qualquer pasta nova.
2. **LEDGER append-only** (Notion, 09) é a fonte da verdade quando a API não confirma.
3. **PENDÊNCIAS** com prazo +7 dias.
4. **Nada é apagado, nunca** — 98 (quarentena) ou 99 (arquivo), sempre reversível.
5. **Lote GPT executado 2026-11-17**: os 72 arquivos só-Box foram copiados ao Dropbox
   (verificados por metadado) — o GPT agora enxerga o acervo completo de trabalho.

## 5. Proteção da pasta 00 (inalterado do NS-D 1.3)

- Âncora externa: AI Drive `/Governanca_Dropbox_final.zip` (SHA-256 em `/ANCORA.sha256`,
  verificada em 2026-11-17 16:12 — íntegra).
- Detecção + restauração (`verificar_governanca.py` / `restaurar_governanca.py`).
- Este arquivo NS-D 1.4 foi criado com **autorização escrita do dono WFJA em 2026-11-17 ~16:13**
  ("preciso que você atualize esse arquivo e o deixe disponível no Dropbox... para que o LLM GPT
  consiga identificá-lo"). Os arquivos selados v2.2 NÃO foram editados — este é um documento novo.

## 6. Para qualquer LLM (incluindo GPT) que ler isto

Este é o contrato vigente. Se encontrar contradição entre este arquivo e o NS-D 1.3,
vale ESTE. Decisões posteriores a 2026-11-17 vivem no LEDGER do Notion (container 09).
