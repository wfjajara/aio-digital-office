# ⛔ NÃO ALTERE ESTA PASTA SEM AUTORIZAÇÃO ESCRITA DE WFJA

[NSD-ID] LEIA-ME · [NSD-VERSAO] 2.0 · [NSD-ESTADO] vigente · Dropbox · pasta 00

Esta pasta guarda o **contrato estrutural do Dropbox**. Não é documentação de apoio:
é a norma que define o que pode existir na raiz do drive.

## Regra para qualquer LLM, agente ou ferramenta

| Ação nesta pasta | Permitido? |
|---|---|
| Ler, auditar, verificar o selo | **sim** |
| Criar, editar, renomear, mover ou apagar arquivo aqui | **não sem autorização escrita do dono** |

## O que é cada arquivo

| Arquivo | Papel |
|---|---|
| `NS-D 1.4 — Contrato de Pastas dos Drives (Mapa Harmonia GPT) — 2026-11-17.md` | **norma prevalecente (substitui a 1.3)** |
| `NS-D 1.3 — Contrato de Pastas dos Drives.md` | superada em 2026-11-18 (P2) — histórico; não apagar |
| `INDICE — ONDE SALVO ISSO.md` | roteamento: onde cada arquivo vai |
| `POLITICA_DE_ACESSO.md` | o que agentes podem e não podem |
| `padrao_raiz_manifest.json` | manifesto: 9 pastas permitidas + selo |
| `SELO_GOVERNANCA.json` | hash de cada arquivo desta pasta |
| `verificar_governanca.py` | tripwire: prova alteração em segundos |
| `restaurar_governanca.py` | restaura esta pasta do pacote externo |
| `conector.py` | resolução do conector usada pelos scripts |
| `NS-LOG-DRIVES.md` | rastro append-only de toda movimentação |
| `_PADRAO_ESTRUTURA_v1.1.md` | árvore interna de projeto (não é a raiz) |

## Provar que alguém alterou algo

```bash
python3 verificar_governanca.py     # esperado: VERIFICADO — nada foi alterado
```

Qualquer outro resultado traz o arquivo, o hash esperado e o atual.
Não há bloqueio de escrita: a garantia é **detecção + restauração** (ver `POLITICA_DE_ACESSO.md`).
