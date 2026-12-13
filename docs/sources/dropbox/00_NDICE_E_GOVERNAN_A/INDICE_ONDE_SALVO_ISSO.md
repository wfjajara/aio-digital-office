# ÍNDICE — onde salvo isso?

[NSD-ID] INDICE · [NSD-ESTADO] vigente · escopo: Dropbox deste workspace

Leia esta página antes de criar qualquer coisa. Ela responde a pergunta em 30 segundos.
A norma completa é a `NS-D 1.4 — Contrato de Pastas dos Drives (Mapa Harmonia GPT) — 2026-11-17.md`, nesta mesma pasta (a `NS-D 1.3` segue como histórico).

## Onde vai cada arquivo

| O que é | Vai para |
|---|---|
| Documento de projeto (decisão, ata, especificação, release) | a pasta do projeto: `03`, `04`, `05` ou `07` |
| Trabalho de projeto em andamento | a subpasta `00`–`07` do projeto, conforme o tema |
| Projeto novo do portfólio | `01 — PROJETOS ATIVOS` |
| Material que cruza dois ou mais projetos | `08 — INTEGRAÇÕES ENTRE PROJETOS` |
| Base/infra que todos os projetos usam | `05 — SISTEMAS COMPARTILHADOS` |
| Índice, catálogo, governança | `06 — CENTRAL DE PROJETOS` |
| Não sei onde vai | `90 — Staging` do domínio **e avise o dono** |
| Versão antiga substituída | `99` do domínio — **nunca apague** |
| Item duvidoso, duplicado ou obsoleto | `98 — QUARENTENA DE RECONCILIAÇÃO/` (raiz da quarentena; não há triagem datada em uso) |
| Backup de inventário | `99 — ARQUIVO GLOBAL & HISTÓRICO/Backups governança/<data>/` |
| Ponteiro `.paper` | onde o documento pertence; não é binário, é link para o Paper |

## Três regras que não têm exceção

1. **Nada mora na raiz.** A raiz tem só as 16 pastas numeradas `00`–`13`, `98` e `99`.
2. **Numeração é única.** Antes de criar pasta numerada, verifique se o número já existe.
3. **Nunca apague.** Item indesejado vai para `98`, não para a lixeira.

## Antes de mudar estrutura

Criar, renomear, mover ou apagar **pasta** exige autorização escrita do dono (WFJA).
Ler, inventariar, auditar e mover **arquivo** para a pasta que a tabela acima indica: liberado.

## Verificar se alguém mexeu na governança

```bash
python3 verificar_governanca.py     # esperado: VERIFICADO — nada foi alterado
```

## Nome de arquivo novo

`AAAA-MM-DD — Tema — vX.Y.ext`

Documento com padrão próprio consolidado (`AIO-…`, `MAP-DOC-…`) é **legado aceito**: não renomeie.
