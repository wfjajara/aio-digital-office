# AIO-MKT — Registro Controlado de Decisões CEO D01–D06 — v0.1.paper

**Source:** Dropbox Paper  
**Dropbox ID:** `id:R0dSpLSZfuUAAAAAAAADpQ`  
**Source path:** `/01 — PROJETOS ATIVOS/AIO Digital Office/01 — AIO DIGITAL OFFICE (Repositório Mestre)/AIO-MKT — Registro Controlado de Decisões CEO D01–D06 — v0.1.paper`  
**Source modified:** 2026-11-18T05:49:31Z  
**Observed:** 2026-12-06  
**Source status:** Decision register; preserve each decision's status and evidence  
**Original URL:** https://www.dropbox.com/scl/fi/c1w3w2duzancp2256or0b  
**Authority:** Original Dropbox Paper remains unchanged and preserved.

---

# AIO-MKT — Registro Controlado de Decisões CEO D01–D06 — v0.1
**Identificação:** AIO-MKT-DEC-CEO-001 | **Versão:** 0.1 | **Data de consolidação:** 05/11/2026 | **Estado:** REGISTRO DOCUMENTAL — TRANSCRIÇÃO CONTROLADA
**Finalidade:** consolidar em fonte documental única as decisões D01–D06 explicitamente aprovadas pelo CEO nesta conversa, para rastreabilidade da matriz QA. Este registro não amplia o escopo das aprovações nem substitui as mensagens de aprovação originais.
**Proveniência e limite de evidência:** conteúdo transcrito da autorização e das decisões expressas pelo CEO no contexto da conversa do projeto. Não foi possível verificar uma ata/recibo Paper anterior que contenha integralmente D01–D06. Portanto, a aprovação é registrada como proveniente da conversa; a publicação deste documento não constitui nova aprovação nem prova de leitura/aceite pelo CEO deste texto consolidado.
## D01 — Autoridade por estado e transição
- Seller pode preparar, corrigir e solicitar retirada, sujeito à verificação aplicável.
- Ações administrativas discricionárias permanecem UNASSIGNED.
- Aprovação e publicação permanecem reservadas ao CEO enquanto não houver delegação expressa e delimitada.
- Bloqueios preventivos só podem operar segundo critérios de política autorizados; não conferem autoridade para decidir mérito.
- Liberação de bloqueio exige autoridade distinta do solicitante e evidência de resolução/revalidação.
- Dúvida sobre autoridade ou evidência implica HOLD; não executar ação discricionária.
## D02 — RACI e responsabilidade
- Cada processo deve ter exatamente um A (Accountable) efetivo.
- Accountability de governança do CEO deve ser separada da accountability operacional.
- A/R operacional permanece UNASSIGNED até designação formal.
- RACI conceitual ou papel descrito não equivale a nomeação, acesso ou delegação.
## D03 — Catálogo de bloqueios e precedência
**Bloqueios aprovados:** BL-01 perda de elegibilidade do seller; BL-02 URL quebrada/destino alterado; BL-03 reclamação grave; BL-04 alteração material; BL-05 disclosure ausente/inadequado; BL-06 oferta expirada; BL-07 segurança/integridade; BL-08 autoridade ou evidência não verificável.
**Precedência:** (1) segurança/integridade; (2) autoridade não verificável; (3) elegibilidade do seller/reclamação grave; (4) URL/destino; (5) alteração material; (6) disclosure; (7) expiração.
- Bloqueio mais restritivo não é removido por evento menos restritivo; eventos duplicados devem ser idempotentes; eventos concorrentes preservam o estado mais restritivo.
- Cessação do alerta não libera bloqueio. Reativação exige autorização humana válida e revalidação.
- Este catálogo é baseline documental; não autoriza ativar bloqueios ou automações.
## D04 — Incidentes, recursos, conflitos e auditoria
- Registrar incidente, origem, objeto/versão, timestamps/fuso, ator/sistema, autoridade, motivo, evidências, estado anterior/novo, encaminhamento e decisão.
- Preservar evidência original e histórico; registrar tentativas negadas, correções e reprocessamentos.
- Recursos não reativam automaticamente oferta, seller ou encaminhamento; análise deve ser feita por pessoa distinta e sem conflito sempre que viável.
- Conflito de interesse exige declaração, impedimento/recusa e encaminhamento a autoridade não conflitada.
- Nenhum incidente é encerrado sem evidência mínima e decisão/autoridade rastreáveis.
## D05 — Dependências jurídicas, técnicas e de privacidade
- Jurisdição, mercado comprador/vendedor e operador permanecem não definidos.
- Questões jurídicas, tributárias, privacidade/dados, segurança e requisitos técnicos permanecem dependências abertas; não emitir conclusão de conformidade sem fonte e análise competentes.
- A consolidação documental pode avançar sem escolher jurisdição, mas não substitui análise específica quando a jurisdição for decidida.
- Nenhuma contratação externa, despesa ou parecer externo foi autorizado por esta consolidação.
## D06 — Cenários, evidência e gates QA
- Inventário documental consolidado: T01–T30 vinculados ao ciclo AC-02; T31–T40 como decomposição proposta dos bloqueios D03; G01–G15 como cenários de governança/controle AC-09. Total: 55 IDs.
- Todos os 55 cenários permanecem NOT_RUN; a existência do inventário não é execução nem aprovação de resultado.
- QA exige baseline documental, autoridade/RACI, revisão de segurança e privacidade, ambiente isolado, dados sintéticos, rollback e autorização específica antes de executar.
- Evidência deve registrar caso, requisito/fonte/versão, ambiente, dados, executor/autoridade, timestamp/fuso, passos, esperado/observado, artefatos, resultado, defeito e reteste.
- Ausência de evidência nunca equivale a PASS. Sem autoridade, ambiente ou dependência resolvida: BLOCKED/HOLD.
## Matriz de proveniência e estado
| Decisão | Estado da aprovação | Localização canônica neste registro | Limite atual |
\| --- | --- | --- | --- |
| D01 | Aprovada expressamente na conversa do projeto | Seção D01 | Não é delegação operacional |
| D02 | Aprovada expressamente na conversa do projeto | Seção D02 | Papéis operacionais não nomeados |
| D03 | Aprovada expressamente na conversa do projeto | Seção D03 | Bloqueios não ativados |
| D04 | Aprovada expressamente na conversa do projeto | Seção D04 | Fluxo não operacionalizado |
| D05 | Aprovada expressamente na conversa do projeto | Seção D05 | Dependências continuam abertas |
| D06 | Aprovada expressamente na conversa do projeto | Seção D06 | 55 cenários NOT_RUN; QA não autorizado |
## Controle de mudanças e próximos passos
- Este documento é append-only: preservar versão anterior e registrar correções em nova revisão, com motivo e readback.
- A matriz TRACE-QA deve referenciar este documento e distinguir fonte aprovada, proposta e derivação.
- AC-04 v0.1 e AC-09 v0.1 permanecem PROPOSTAS, salvo decisão expressa posterior do CEO.
- Estado de execução/produção: NÃO AUTORIZADO. Revisão independente: PENDENTE. Gate CEO: HOLD.

---

## Snapshot integrity note

This is an additive snapshot. It does not alter the original, change approval status, or imply implementation, testing, independent verification or complete synchronization.
