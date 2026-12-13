# ADENDO — CREDENCIAL_LEITURA v2.3 publicada (nível 4 declarado ativo)

[NSD-ID] REG-NIVEL4-2026-12-01-AD3 · [NSD-DATA] 2026-12-01 · [NSD-AUTORIDADE] WFJA

## Ações (readback conferido)

| Ação | Caminho | file_id | bytes |
|---|---|---|---|
| Publicado (v2.3) | `.../CREDENCIAL_LEITURA — v2.3 — 2026-12-01.md` | `id:R0dSpLSZfuUAAAAAAAAPOQ` | 11.569 |
| v2.2 renomeada para superada | `.../CREDENCIAL_LEITURA — v2.2 — superado 2026-12-01.md` | `id:R0dSpLSZfuUAAAAAAAAPNw` | 11.074 |

Nada apagado. Normalização de formatação antes de publicar, sem alterar texto: CRLF → LF,
remoção do recuo de 4 espaços na linha 1 do título e de linhas finais em branco.

## Mudança em relação à v2.2

- Cabeçalho: `[NSD-VERSAO] 2.3` e `[NSD-ESTADO] nível 4 CONFIRMADO — TRAVA ATIVA (2026-12-01)`.
- Nova linha em **Decisões registradas**: Passo 7 executado, `TRAVA ATIVA (exit 0)`, com
  `missing_scope` nas duas provas de escrita, leitura da raiz OK, "Nada criado, movido ou apagado".

## Verificações deste agente (somente leitura)

1. **App key ainda não preenchida.** A v2.3 traz `App key: [PREENCHER — é público, pode ser colado
   aqui]`. Sem ela a linha de prova fica incompleta para auditoria externa.
2. **Contagem da raiz diverge.** A v2.3 declara "leitura da raiz OK (12 entradas)". Medição deste
   agente hoje, pelo conector de escrita e em somente leitura: **17 entradas** — 16 pastas
   canônicas + `PONTE-PROBE-93593.md`. O app read-only é Full Dropbox, então deveria ver as mesmas
   17. O número "12" não se reproduz; provável transcrição parcial. Recomendo anexar a saída bruta
   do `dropbox_ro.py test` para fechar a evidência.
3. **A trava não foi verificada por este agente.** Não há token nem conector do app
   `governanca-readonly-wfja` disponível aqui. A prova é declaração do dono, não reprodução
   independente.

## Conflito de vigência (permanece, agora mais visível)

A v2.3 declara o nível 4 **vigente a partir de 2026-12-01** e mantém que todo agente LLM recebe
somente leitura. O caminho usado por este agente continua sendo o conector Dropbox do MCP,
**read-write** — foi por ele que esta própria v2.3 foi publicada às 21:20 UTC do mesmo dia.
Portanto a trava vale para o app novo, não para o acesso dos agentes.

Até decisão do dono: a rotina diária segue podendo gravar no Dropbox, e isso precisa ser
explicitado como exceção (regra 4) ou substituído por um destino fora do Dropbox.
