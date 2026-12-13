[NSD-ID]       NS-D 1.2
[NSD-VERSAO]   v1.2
[NSD-ESTADO]   vigente
[NSD-ORIGEM]   Genspark Super Agent | 2026-11-07T19:27:00-04:00 | b005bb8d
[NSD-ESCOPO]   Dropbox
[NSD-SUPERSEDE] NS-D 1.1 (incorpora §1–§13)

---

# NS-D 1.2 — Contrato de Pastas dos Drives

**Versão:** v1.2 · **Data:** 2026-11-07 · **Autoridade única:** WFJA
**Base:** NS-D 1.0 (§1–§8) + 1.1 (§9–§13). Nenhuma regra revogada.

## §12 — RESOLVIDO (decisão do dono, 2026-11-07 19:25 -04:00)

> **Aprovado por WFJA:** o NS-D é a **autoridade única sobre a raiz do drive**.
> O `PADRÃO DE ESTRUTURA DAS RAÍZES` foi reclassificado para **v1.1**, vigente apenas como
> árvore interna de projeto (escopo: subpastas dentro de `05` / `06`), com estado declarado
> `SUPERADO no escopo "raiz do drive"` no próprio cabeçalho do documento.

Obrigações que decorrem da decisão:

| Objeto | Estado após a decisão |
|---|---|
| Raiz do Dropbox | regida **somente** por este contrato: 10 pastas numeradas, prefixos únicos, zero arquivos soltos |
| `_PADRAO_ESTRUTURA v1.0` (estava na raiz) | arquivada em `99 — ARQUIVO GLOBAL & HISTÓRICO/` como superada |
| `_PADRAO_ESTRUTURA v1.1` | em `00 — ÍNDICE E GOVERNANÇA/`, escopo reclassificado, texto original preservado |
| Numeração repetida (`01` duas vezes) | aceita **apenas** na árvore interna de projeto; **proibida na raiz** |
| Manifesto | `padrao_raiz_manifest.json` atualizado; `arquivos_permitidos` na raiz = **nenhum** |

Efeito prático: uma LLM que leia qualquer um dos dois documentos chega à **mesma** conclusão
sobre a raiz. Não há mais dois padrões apontando para árvores diferentes.

## §14 — Estado da conformidade (2026-11-07 19:27)

| Critério (Regra 8) | Situação |
|---|---|
| 1. prefixo único de dois dígitos | CONFORME |
| 2. nenhum arquivo solto na raiz | CONFORME (raiz sem arquivos) |
| 3. quarentena com subpasta datada | CONFORME |
| 4. log existe e última linha coerente | CONFORME |
| 5. raízes canônicas 00-09/98/99 presentes | pendente: `08 — INTEGRAÇÕES ENTRE PROJETOS` aguarda criação autorizada |

## §15 — Pendências declaradas (não executáveis sem o dono)

1. Criar `08 — INTEGRAÇÕES ENTRE PROJETOS` (fecha 5/5).
2. Definir o lado oficial de cada projeto duplicado (AIO Money, AIO Operação, HUMANOVA).
3. Lote 3 — 176 grupos de duplicata exata (66,2 MB) para quarentena.
