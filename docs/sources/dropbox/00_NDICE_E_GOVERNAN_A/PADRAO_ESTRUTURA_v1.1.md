# PADRÃO DE ESTRUTURA DAS RAÍZES — Dropbox · Google Drive · Box

[NSD-ID]       PADRÃO DE ESTRUTURA DAS RAÍZES
[NSD-VERSAO]   v1.1
[NSD-ESTADO]   vigente APENAS como árvore interna de projeto — SUPERADO no escopo "raiz do drive"
[NSD-ORIGEM]   Genspark Super Agent | 2026-11-07T19:26:00-04:00 | 39ccfc15
[NSD-ESCOPO]   árvore de trabalho DENTRO de um projeto (05 / 06), não a raiz do Dropbox
[NSD-SUPERADO-POR] NS-D 1.2 §1 §12 — a raiz do drive é regida pelo NS-D

> **MUDANÇA DE ESCOPO (v1.1 · 2026-11-07 · aprovada por WFJA)**
> A seção 2 original descrevia a **raiz do Dropbox** e foi substituída nesse papel pelo
> `NS-D 1.x` (numeração única 00-09/98/99). O que esta v1.1 mantém vigente é o **padrão de
> árvore interna de um projeto** — as subpastas `00`–`07`, `90`, `99` que vivem *dentro* de
> `05 — AIO — Operação & Sistemas` e `06 — SISTEMAS COMPARTILHADOS`.
> **A raiz do drive NÃO segue a seção 2.** Ela segue o NS-D, em `00 — ÍNDICE E GOVERNANÇA/`.
> Nada foi renomeado nem apagado: a v1.0 está arquivada em
> `99 — ARQUIVO GLOBAL & HISTÓRICO/` para consulta.
# PADRÃO DE ESTRUTURA DAS RAÍZES — Dropbox · Google Drive · Box

**Versão:** 1.0.0 · **Data:** 2026-11-07 · **Dono e única autoridade:** WFJA
**Manifesto legível por máquina:** `padrao_raiz_manifest.json` (mesma pasta deste arquivo)

> ⛔ **REGRA DE ACESSO — LEIA ANTES DE QUALQUER AÇÃO**
> Nenhuma IA/LLM/agente (GPT, Claude, Gemini, Grok, Genspark ou outro) tem autorização para
> **criar, renomear, mover ou apagar pastas** destas raízes, nem para alterar este padrão.
> Agentes apenas **segem** este documento: leem a árvore, roteiam arquivos novos conforme a
> seção 4 e sincronizam conforme a seção 5. Mudança de estrutura só por decisão escrita do dono,
> gerando versão nova deste arquivo (2.0.0, 2.1.0…).

## 1. Princípios

1. **Fonte da verdade: Dropbox.** Toda criação/edição de conteúdo nasce no Dropbox.
2. **Google Drive e Box são espelhos** da árvore do Dropbox — mesmas pastas, mesmos nomes, mesmos arquivos.
3. **Imutabilidade estrutural:** a árvore da seção 2 é fechada. Proibido criar pasta fora dela.
4. **Nada solto na raiz:** todo arquivo vive dentro de uma pasta da seção 2. Única exceção: o próprio `_PADRAO_ESTRUTURA_v1.md`.
5. **Nomes são contratos:** arquivo nunca é renomeado para "corrigir"; versão nova segue a seção 3.
6. **Conflito:** vence sempre a versão do Dropbox (mais recente manda; espelho se atualiza).

## 2. Árvore interna de projeto (escopo v1.1)

> ⚠️ **Esta árvore NÃO é a raiz do Dropbox.** Ela descreve o workspace *dentro* de um projeto
> (`05`/`06`). Para a raiz do drive, vale o NS-D. A numeração repetida (`01 — AIO Money` e
> `01 — AIO — Operação`) é aceita **apenas neste escopo interno**, nunca na raiz.
## 2. Árvore canônica (fechada)

```
RAIZ
├── 01 — AIO Money — Projeto Oficial — PT-BR
│   └── 99 — Arquivo & Histórico
├── 01 — AIO — Operação & Sistemas
│   ├── 01 — AIO Prop Intelligence
│   ├── 02 — Control Plane & Infraestrutura
│   ├── 03 — Decision Intelligence & Benchmarks
│   ├── 04 — Jarvis & Agentes
│   ├── 05 — Governança Operacional
│   ├── 06 — AIO Second Brain — Segundo Cérebro
│   ├── 90 — Staging & Temporários
│   └── 99 — Arquivo Histórico Operacional
├── 02 — HUMANOVA — Projeto Oficial
│   ├── 00 — Documentação Mestre — AIO Money
│   ├── 01 — Mapas Mentais — AIO Money
│   ├── 02 — Pesquisa & Benchmarking
│   ├── 03 — Construção — Fase 1
│   ├── 04 — Testes & Validação
│   ├── 05 — Entregáveis & Exportações
│   ├── 06 — Gestão & Governança
│   └── 99 — Arquivo & Histórico
└── 03 — HUMANOVA — v3.6.0
    ├── 01 — Mapas Mentais Individuais — Documentos 00-15
    ├── 01 — Jarvis — Futuro Produto
    │   ├── 01 — Jarvis v2.0 — Staging S1 — 2026-09-06
    │   └── 02 — Painel de Execução — Versões
    ├── 01 — Base Oficial & Evidências
    ├── 02 — Pesquisa & Benchmarking
    ├── 03 — Prop Web — Atual
    │   └── 01 — Prop Web — Snapshots
    ├── 04 — Painel de Execução — Atual
    ├── 05 — Workspace Legado — Central & Protótipo
    │   └── 01 — Protótipo Web
    │       └── 99 — Histórico
    ├── 06 — Base de URLs
    ├── 07 — Fast Read Cache
    ├── 00 — Revisão de Proveniência
    └── 01 — Jurisdiction & Primary Authority Map
```

**Papel das pastas-chave** (roteamento da seção 4 usa estes códigos):

| Código | Papel |
|---|---|
| `00` | Documentação mestre, provência, mapas de autoridade — referência estável |
| `01`–`07` | Trabalho corrente do domínio (construção, pesquisa, produtos) |
| `90` | **Staging** — entradas provisórias sem destino claro; vida máxima de 30 dias |
| `99` | **Arquivo & Histórico** — versões antigas e material fora de uso; jamais apagar |

> Nota: a numeração da raiz mantém os dois "01 —" do histórico (AIO Money e AIO Operação).
> É intencional e imutável — novos domínios de raiz recebem o próximo número livre (04, 05…).

## 3. Convenção de nomes

- **Pastas:** `NN — Nome` (dois dígitos, espaço, travessão longo `—`, espaço). Sem `.` no fim, sem `/`.
- **Arquivos:** `Tema — Tipo vX.Y — contexto — AAAA-MM-DD.ext`
  - Exemplo real: `HISTÓRICO — RMD v1.24 PT-BR — pré-GOV-ATU-INC-029-Closure-v1.html`
  - Versão sempre `v` + `maior.menor`; data ISO `AAAA-MM-DD`; separador ` — `.
- **Nova versão de arquivo** = arquivo novo com versão incrementada + o anterior movido para a pasta `99` do seu domínio (nunca sobrescrever).

## 4. Roteamento de arquivos novos (para qualquer LLM/agente)

| Conteúdo do arquivo | Destino |
|---|---|
| Decisão, governança, ata, registro oficial AIO Money | `01 — AIO Money — Projeto Oficial — PT-BR` |
| Operação, agentes, infra, second brain | subpasta correspondente em `01 — AIO — Operação & Sistemas` |
| Documentação mestre / mapas mentais HUMANOVA | `02 — HUMANOVA — Projeto Oficial/00–01` |
| Entregável final (export, release) | `02 — HUMANOVA — Projeto Oficial/05 — Entregáveis & Exportações` |
| Protótipo, web, painéis, cache, URLs | subpasta correspondente em `03 — HUMANOVA — v3.6.0` |
| Sem destino claro | `90 — Staging & Temporários` (+ relatório ao dono) |
| Versão antiga substituída | pasta `99` do domínio |
| `.paper` (Dropbox Paper) | **permanece só no Dropbox** — não copiar para Drive/Box |

Se a pasta de destino exata não existir → parar, usar `90 — Staging & Temporários` e reportar.
**Proibido** criar pasta nova para "resolver" o roteamento.

## 5. Sincronização (como as 3 raízes ficam iguais)

1. **Dropbox → Drive e Dropbox → Box via Mirror Sync** (MultCloud, tarefa mão-única modo *Mirror*):
   destino fica idêntico ao Dropbox — cria pastas espelho automaticamente, copia, atualiza e remove sobras.
2. **Execução:** após qualquer lote de mudanças no Dropbox, rodar as duas tarefas (*Sync Now*); sem agendamento no plano grátis.
3. **Conectores Genspark** (fallback técnico): podem **acrescentar/atualizar arquivos** nos espelhos, seguindo a seção 4; não reorganizam nada.
4. **`.paper`:** fora do espelho por design (formato nativo Paper, sem exportação fiel).
5. **Limpeza de duplicatas:** só pelo dono, com lista assinada (CSV de auditoria); agentes não apagam.

## 6. SOP do agente diário (a ser ativado em comando futuro)

1. Ler este arquivo e o manifesto JSON (fonte das regras).
2. Listar mudanças no Dropbox desde a última sync (arquivos novos/alterados).
3. Rodar/verificar as duas Mirror Sync (Drive, Box); conferir contagem por pasta.
4. Roteirizar pendências conforme seção 4 (staging se dúvida).
5. Emitir relatório de auditoria: totais por nuvem, divergências, violações de nome, duplicatas.
6. **Nunca** alterar estrutura, apagar, renomear ou "otimizar" por conta própria.

## 7. Auditoria

Checklist objetivo: (a) árvore = seção 2, sem pastas extras; (b) contagem de arquivos Dropbox = Drive = Box (exceto `.paper`); (c) nomes conforme seção 3; (d) zero arquivos soltos na raiz; (e) sem duplicatas de mesmo nome na mesma pasta. Qualquer desvio → relatório ao dono; correção estrutural só com autorização.

## 8. Mudanças neste padrão

Escritas, versionadas e autorizadas pelo dono. Estrutura nova ⇒ atualizar seções 2–4, o manifesto JSON e as cópias deste arquivo nas 3 raízes, na mesma data.

## 9. Autoridade sobre a raiz (adendo v1.1)

| Escopo | Norma que vale |
|---|---|
| Raiz do Dropbox / Drive / Box | **NS-D 1.2** (`00 — ÍNDICE E GOVERNANÇA/`) |
| Árvore interna de um projeto | este documento, seções 2–4 |
| Rastro de movimentação | `NS-LOG-DRIVES.md` (append-only) |
| Selo verificável | `padrao_raiz_manifest.json` |

Conflito entre este documento e o NS-D, **no escopo raiz**, resolve-se pelo NS-D. Nenhuma
estrutura muda sem decisão escrita do dono.
