# ÍNDICE — onde salvo isso?

[NSD-ID] INDICE · [NSD-ESTADO] vigente · escopo: Dropbox deste workspace

Leia esta página antes de criar qualquer coisa. Ela responde a pergunta em 30 segundos.
A norma completa é o `NS-D 1.2 — Contrato de Pastas dos Drives.md`, nesta mesma pasta.

## Onde vai cada arquivo

| O que é | Vai para |
|---|---|
| Documento de projeto (decisão, ata, especificação, release) | a pasta do projeto: `03`, `04`, `05` ou `07` |
| Trabalho de projeto em andamento | a subpasta `00`–`07` do projeto, conforme o tema |
| Projeto novo do portfólio | `01 — PROJETOS ATIVOS` |
| Material que cruza dois ou mais projetos | `08 — INTEGRAÇÕES ENTRE PROJETOS` |
| Base/infra que todos os projetos usam | `06 — SISTEMAS COMPARTILHADOS` |
| Índice, catálogo, governança | `02 — CENTRAL DE PROJETOS` |
| Não sei onde vai | `90 — Staging & Temporários` (do domínio) **e avise o dono** |
| Versão antiga substituída | `99` do domínio — **nunca apague** |
| Item duvidoso, duplicado ou obsoleto | `98 — QUARENTENA DE RECONCILIAÇÃO/01 — TRIAGEM AAAA-MM-DD/` |
| Backup de inventário | `99 — ARQUIVO GLOBAL & HISTÓRICO/00 — BACKUPS DE INVENTÁRIO/<data>/` |
| Ponteiro `.paper` | onde o documento pertence; não é binário, é link para o Paper |

## Três regras que não têm exceção

1. **Nada mora na raiz.** A raiz tem só pastas numeradas `00`–`09`, `98`, `99`.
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
