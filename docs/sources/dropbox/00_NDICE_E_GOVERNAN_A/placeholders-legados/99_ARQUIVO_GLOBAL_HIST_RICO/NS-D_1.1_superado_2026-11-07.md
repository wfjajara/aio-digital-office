[NSD-ID]       NS-D 1.1
[NSD-VERSAO]   v1.1
[NSD-ESTADO]   proposta — aguardando confirmação do dono
[NSD-ORIGEM]   Genspark Super Agent | 2026-11-07T19:20:00-04:00 | 1d2cd6e5
[NSD-ESCOPO]   Dropbox
[NSD-SUPERSEDE] preserva §1–§8 do NS-D 1.0; acrescenta §9–§13

---

# NS-D 1.1 — Contrato de Pastas dos Drives (adendo de trava estrutural)

**Versão:** v1.1 · **Data:** 2026-11-07 · **Autor:** Genspark Super Agent
**Dono e autoridade única:** WFJA
**Relação com v1.0:** aditivo. Nenhuma regra de §1 a §8 foi revogada.

---

## §9 — Regra de acesso (trava de estrutura)

> ⛔ **NENHUMA LLM, AGENTE OU FERRAMENTA TEM AUTORIZAÇÃO PARA CRIAR, RENOMEAR, MOVER OU APAGAR
> PASTAS DESTA RAIZ, NEM PARA ALTERAR ESTE CONTRATO — SEM CONFIRMAÇÃO EXPLÍCITA DO DONO (WFJA),
> REGISTRADA NO LOG.**
>
> Agente pode, sem perguntar: **ler** a árvore, **inventariar**, **auditar**, **relatar** e
> **rotear arquivo novo** para a pasta que §4 já define.
>
> Agente NÃO pode, em nenhuma hipótese, sem confirmação escrita do dono: criar pasta de topo,
> apagar pasta, renomear pasta existente, mover pasta entre raízes, criar arquivo na raiz,
> alterar ou substituir este contrato, ou "corrigir" a numeração por conta própria.

### Matriz de permissão

| Ação | Agente sem confirmação | Agente com confirmação | Dono |
|---|---|---|---|
| Ler / inventariar / auditar | permitido | permitido | permitido |
| Criar arquivo novo em pasta existente | permitido | permitido | permitido |
| Mover arquivo para a pasta que §4 define | permitido (com log) | permitido | permitido |
| Mover arquivo para `98 — QUARENTENA/<data>/` | permitido (com log) | permitido | permitido |
| Criar pasta de topo | **proibido** | permitido (com log) | permitido |
| Renomear / mover / apagar pasta | **proibido** | permitido (com log) | permitido |
| Criar ou alterar arquivo na raiz | **proibido** | permitido (com log) | permitido |
| Alterar este contrato | **proibido** | — (só o dono) | exclusivo |

Confirmação tem forma: mensagem escrita do dono citando a ação, ou entrada prévia no log com
`APROVOU`. "Parece razoável" não é confirmação.

## §10 — O documento não é a trava (escada de enforcement)

Instrução é pedido; permissão de sistema é trava. Declarado honestamente:

| Nível | Mecanismo | O que garante | O que NÃO garante |
|---|---|---|---|
| 0 | Este contrato em `00 — ÍNDICE E GOVERNANÇA/` | que a próxima LLM **veja** a regra | que ela obedeça |
| 1 | `NS-LOG-DRIVES.md` append-only | rastro de tudo que foi feito | impedir a ação |
| 2 | `padrao_raiz_manifest.json` + selo de estrutura | **detectar** qualquer drift na raiz em segundos | impedir a ação |
| 3 | Credencial de leitura para agentes; escrita só com credencial do dono | **impedir** de fato | — |

**Consequência prática:** enquanto um agente tiver credencial com escrita, ele **pode** violar §9.
O que o nível 2 garante é que a violação aparece no relatório seguinte, com caminho e horário.
Para travar de verdade, o agente precisa receber credencial **read-only** e a escrita ficar com
o dono — é o único nível que não depende de boa vontade.

**Estado atual medido (2026-11-07):** a credencial em uso tem escrita (moveu 48 itens). Portanto
hoje o Dropbox está no **nível 2**: detectável, não impedido.

## §11 — Selo de estrutura

`padrao_raiz_manifest.json` (nesta mesma pasta) é a versão legível por máquina deste contrato:

- lista fechada das pastas de topo permitidas
- arquivos permitidos na raiz (só `_PADRAO_ESTRUTURA_v1.md`)
- faixas de numeração e prefixos reservados
- **selo**: contagem de nós, arquivos, bytes e SHA-256 da listagem da raiz

Verificação: `scripts/audit_dropbox.py` compara o estado real com o manifesto. Divergência no
selo = relatório imediato, mesmo que ninguém tenha pedido auditoria.

> Nota: `_PADRAO_ESTRUTURA_v1.md` já citava um `padrao_raiz_manifest.json`, mas o arquivo
> **não existia** no Drive até 2026-11-07. Este adendo o materializa.

## §12 — Conflito entre os dois padrões (decisão pendente do dono)

Existem hoje dois documentos normativos com árvores de raiz **incompatíveis**:

| Fonte | Raízes que declara | Numeração |
|---|---|---|
| `_PADRAO_ESTRUTURA_v1.md` §2 | `01 — AIO Money — PT-BR`, `01 — AIO — Operação & Sistemas`, `02 — HUMANOVA`, `03 — HUMANOVA — v3.6.0` | **dois `01`**, "intencional e imutável" |
| `NS-D 1.0` §1 | `00`–`09`, `98`, `99` | "Dois `00` é violação, não estilo" |
| Real (2026-11-07) | 10 pastas: `00`,`01`,`02`,`03`,`04`,`05`,`06`,`07`,`98`,`99` | única, conforme NS-D |

Enquanto os dois estiverem vigentes, uma LLM que leia `_PADRAO_ESTRUTURA_v1.md` vai concluir que
a raiz está errada e tentar "consertar" — que é exatamente o que §9 proíbe.

**Recomendação:** declarar NS-D como autoridade única sobre a **raiz do drive**, e reclassificar
`_PADRAO_ESTRUTURA_v1.md` §2 como **árvore interna de um projeto** (o padrão de workspace dentro
de `05`/`06`), marcando-o `[NSD-ESTADO] superado` apenas no escopo "raiz". Nada é apagado e nada
é renomeado; muda só o escopo declarado.

**Ação requer confirmação do dono.** Sem ela, os dois seguem vigentes e o conflito permanece.

## §13 — Instrução para qualquer LLM (copiar e colar)

```
Você vai operar o Dropbox deste workspace. O contrato é 00 — ÍNDICE E GOVERNANÇA/NS-D 1.1.

1. Você PODE: ler, inventariar, auditar, relatar, criar arquivo em pasta existente e mover
   arquivo para a pasta que o contrato define.
2. Você NÃO PODE, sem confirmação escrita do dono: criar pasta de topo, renomear, mover ou
   apagar pasta, criar arquivo na raiz, ou alterar o contrato.
3. A raiz só tem pastas numeradas (00-09, 98, 99). A numeração é única. NUNCA crie pasta na raiz.
4. NUNCA apague. Item duvidoso -> 98 — QUARENTENA DE RECONCILIAÇÃO/<NN — TRIAGEM AAAA-MM-DD>/
5. Toda movimentação deixa uma linha em 00 — ÍNDICE E GOVERNANÇA/NS-LOG-DRIVES.md
   timestamp | seu-nome | AÇÃO | origem -> destino
6. Antes de propor qualquer mudança de estrutura, leia padrao_raiz_manifest.json e verifique o selo.
7. Se o conector não permitir mover, NÃO improvise: relate o que deveria ser movido e onde.
8. Ao terminar, informe os caminhos completos que tocou.
```

---

## O que este adendo não faz

- Não impede escrita por API — **detecta** (§11) e **atribui** (§12 do NS-D 1.0).
- Não resolve o conflito de §12 — ele depende de decisão do dono.
- Não renomeia acervo legado.
- Não substitui credencial read-only: enquanto houver escrita, §9 é pedido, não trava.
