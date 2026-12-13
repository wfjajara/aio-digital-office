[NSD-ID]       NS-D 1.3
[NSD-VERSAO]   v1.3
[NSD-ESTADO]   superado
[NSD-ORIGEM]   Genspark Super Agent | 2026-11-07T19:52:00-04:00 | 20214a33
[NSD-ESCOPO]   Dropbox
[NSD-SUPERSEDE] NS-D 1.0, 1.1 e 1.2 — este documento é autossuficiente
[NSD-PREVALECE] NS-D 1.4 (2026-11-17) — norma prevalecente; este arquivo permanece como histórico (decisão P2, 2026-11-18)

---

# NS-D 1.3 — Contrato de Pastas do Dropbox

**Versão:** v1.3 · **Data:** 2026-11-07 · **Autoridade única:** WFJA (dono)
Documento único e completo. Não é necessário ler nenhuma versão anterior.

---

## §1 Raiz pequena e numerada

Toda pasta de topo começa com **dois dígitos e travessão**, e cada número é **único**.

```
00 — ÍNDICE E GOVERNANÇA
01 — PROJETOS ATIVOS
02 — CENTRAL DE PROJETOS
03 — AIO Money — Projeto Oficial
04 — HUMANOVA — Projeto Oficial
05 — AIO — Operação & Sistemas
06 — SISTEMAS COMPARTILHADOS
07 — ECOSYSTEM MASTER REPOSITORY
08 — INTEGRAÇÕES ENTRE PROJETOS
98 — QUARENTENA DE RECONCILIAÇÃO
99 — ARQUIVO GLOBAL & HISTÓRICO
```

Faixas: `00–09` áreas vivas · `90–97` reservado · `98` quarentena · `99` arquivo permanente.
**Estado: 11 pastas, 0 arquivos na raiz.** Conforme em 2026-11-07.

## §2 Nada mora na raiz

Nenhum arquivo solto. Governança, contrato e índice vivem em `00`.
Violação detectável: é o primeiro item que a auditoria acusa.

## §3 Nomes

Arquivo novo: `AAAA-MM-DD — Tema — vX.Y.ext`.
Documento com padrão consolidado (`AIO-…`, `MAP-DOC-…`) é **legado aceito** — não renomear em massa.
Proibido: caractere `<>:"|?*`, espaço duplo, ponto final, nome acima de 180 caracteres.

## §4 Quarentena antes de exclusão

Nada é apagado. Item duvidoso vai para `98 — QUARENTENA DE RECONCILIAÇÃO/<NN — TRIAGEM AAAA-MM-DD>/`.
Prazo de 90 dias. Exclusão exige pedido escrito do dono. `99` é permanente e sem prazo.

## §5 Rastro obrigatório

`00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md`, append-only, uma linha por operação:

```
AAAA-MM-DDThh:mm:ss-04:00 | agente | CRIOU|MOVEU|RENOMEOU|ARQUIVOU|EDITOU | origem -> destino
```

## §6 Identidade dos documentos de governança

Todo documento normativo abre com `[NSD-ID] [NSD-VERSAO] [NSD-ESTADO] [NSD-ORIGEM] [NSD-ESCOPO]`.
Estado só admite `vigente` ou `superado`. Superado vai para `99`. **Nunca é apagado.**

## §7 Autoridade por escopo

| Escopo | Norma |
|---|---|
| Raiz do Dropbox | **este NS-D** |
| Árvore interna de um projeto | `_PADRAO_ESTRUTURA_v1.1.md` (subpastas dentro de `03`–`08`) |
| Numeração repetida (`01` duas vezes) | aceita só na árvore interna; **proibida na raiz** |
| Google Drive e Box | espelhos do Dropbox (`_PADRAO` §5) — mesmas pastas, mesmos nomes |

Decisão de 2026-11-07: o NS-D é autoridade única sobre a raiz; o padrão de estrutura foi
reclassificado para árvore interna de projeto. Um único sentido de leitura para qualquer agente.

## §8 Regras de acesso (a trava declarada)

> **Agente pode, sem perguntar:** ler, inventariar, auditar, relatar, criar arquivo em pasta
> existente, mover arquivo para a pasta que §7/`INDICE` define, mover item para `98`.
>
> **Agente NÃO pode, sem autorização escrita do dono:** criar pasta de topo, renomear, mover ou
> apagar pasta, criar ou alterar arquivo na raiz, alterar este contrato, alterar o
> `padrao_raiz_manifest.json` ou o `SELO_GOVERNANCA.json`.

"Autorização escrita" = mensagem do dono citando a ação, ou linha `APROVOU` prévia no log.

## §9 O que garante o cumprimento (declarado com precisão)

Nenhum arquivo dentro do Dropbox impede escrita. O que existe, e está ativo:

| Camada | Mecanismo | Garante |
|---|---|---|
| 1 — informa | este contrato, `LEIA-ME`, `INDICE` | que o agente **veja** a regra no caminho |
| 2 — atribui | `NS-LOG-DRIVES.md` append-only | autoria de cada ação |
| 3 — detecta | `SELO_GOVERNANCA.json` + `verificar_governanca.py` | **prova** de alteração, arquivo por arquivo |
| 4 — restaura | pacote selado no AI Drive + `restaurar_governanca.py` | volta ao estado íntegro |

**Decisão do dono (2026-11-07): não será usado segundo acesso/credencial separada.**
A proteção adotada é detecção + restauração, não bloqueio. O roteiro de credencial read-only
foi arquivado em `99 — ARQUIVO GLOBAL & HISTÓRICO/02 — OPCIONAIS NÃO ADOTADOS/` e não é norma.

Consequência honesta: um agente **consegue** violar §8. O que o sistema garante é que a
violação fica provada e reversível — nunca invisível.

## §10 Conformidade verificável

Um drive está conforme quando os cinco critérios são verdadeiros:

1. toda pasta de topo tem prefixo único de dois dígitos
2. não há arquivo solto na raiz
3. a quarentena tem subpasta datada quando há item em triagem
4. o log existe e a última linha é coerente com o estado
5. as 11 raízes canônicas estão presentes

Verificação: `python3 verificar_governanca.py` (selo) e `python3 audit_dropbox.py` (estrutura).

## §11 Estado em 2026-11-07

| Item | Valor |
|---|---|
| Raiz | 11 pastas, 0 arquivos — **5/5 critérios** |
| Arquivos no drive | 780 · 454.411.642 bytes |
| Duplicatas provadas (`content_hash`) | 176 grupos · 66,2 MB (lote 3, aguarda o dono) |
| Log | append-only, ~100 linhas |
| Selo | `SELO_GOVERNANCA.json` · 13 arquivos |
| Âncora | AI Drive `/Governanca_Dropbox_final.zip` + `/ANCORA.sha256` |

## §12 Pendências (só o dono decide)

1. Lote 3 — enviar 176 grupos de duplicata exata à quarentena (66,2 MB).
2. Definir o lado oficial de AIO Money, AIO Operação e HUMANOVA (hoje em dois locais cada).
3. `98` e `99` são pastas compartilhadas (mounts): quem compartilhou pode escrever nelas.
4. Rodar o espelho Drive/Box após qualquer lote de mudanças.
