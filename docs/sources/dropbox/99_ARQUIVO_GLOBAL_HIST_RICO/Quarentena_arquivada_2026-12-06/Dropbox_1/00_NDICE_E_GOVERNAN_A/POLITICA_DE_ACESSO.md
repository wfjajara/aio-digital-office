# POLÍTICA DE ACESSO — decisão registrada

[NSD-ID] POLITICA-ACESSO · [NSD-VERSAO] 1.0 · [NSD-ESTADO] vigente

## Decisão do dono (WFJA), 2026-11-07

**Não será criada credencial ou autenticação separada para agentes.**
O acesso ao Dropbox continua único. A proteção da estrutura é feita por **detecção e restauração**,
não por bloqueio.

## O que isso significa na prática

| Se um agente... | O que acontece |
|---|---|
| organizar arquivo conforme o `INDICE` | correto — é o fluxo normal |
| criar arquivo na raiz ou mexer em pasta sem autorização | **possível** — fica registrado no log e o selo acusa na próxima verificação |
| alterar contrato, manifesto ou selo | **possível** — `verificar_governanca.py` aponta o arquivo e o hash esperado |
| apagar `00` inteira | **possível** — `restaurar_governanca.py` + pacote no AI Drive reconstroem |

## O que pedir a qualquer LLM que for operar este drive

Copie e cole a instrução do §8 do `NS-D 1.3`. Ela está escrita em linguagem que agente lê:
permissões explícitas, proibições explícitas, e o caminho do log.

## Por que não há bloqueio

Bloqueio exigiria uma segunda credencial com escopo restrito. O dono decidiu que o custo de
manutenção e a complexidade não compensam para o uso atual. A decisão pode ser revista a qualquer
momento — o roteiro completo está arquivado em
`99 — ARQUIVO GLOBAL & HISTÓRICO/02 — OPCIONAIS NÃO ADOTADOS/`.
