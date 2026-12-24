# Fase 9 — Riscos, limitações e próximos passos

- **Data:** 2026-12-07 · **Versão oficial de referência:** `SynkraAI/aiox-core` v5.4.1 · **Instalada:** espelhos gerados, sem pin
- **Evidências:** documentos `01`–`07` desta pasta e o índice de evidências em `00-index.md`
- **Limitações:** auditoria somente-leitura e documental; nenhum workflow foi executado, nenhum modelo foi chamado para teste, nenhum serviço externo foi contratado/anexado. Paperclip não instalado; OpenBot pausado por desenho.

Legenda: **[FATO]** observado · **[HIPÓTESE]** inferência · **[RECOMENDAÇÃO]** ação proposta.

## Limitações e riscos

| # | Risco / limitação | Tipo | Impacto se ignorado |
|---|---|---|---|
| R1 | **Proveniência incerta:** sem checkout pinado, não se sabe qual commit do core gerou os espelhos | [FATO] | Drift silencioso entre Claude/OpenCode; “funciona aqui” não reproduzível |
| R2 | **Tasks/templates ausentes:** dependências dos agentes apontam para `.aiox-core/development/**` inexistente localmente | [FATO] | Gates formais (SDC 10pt, QA 7 checks) viram convenção de prompt, não verificação |
| R3 | **Enforcement desigual por host:** hook de push-authority existe no Claude; no OpenCode a exclusividade do Gage é instrucional | [FATO] | Push fora do fluxo pode ocorrer sem bloqueio técnico |
| R4 | **Licença ambígua no metadato:** texto MIT-style, GitHub `NOASSERTION`, trademarks BMAD excluídas | [FATO] | Risco jurídico ao redistribuir derivados/squads ou embarcar em produto |
| R5 | **Custos multiagente sem tetos:** SDC + QA Loop (×5) + Spec Pipeline multiplicam chamadas de modelo | [FATO/HIPÓTESE de magnitude] | Estouro de orçamento por tarefa sem política de roteamento/limites |
| R6 | **MCP não comprovado:** desenho Docker MCP documentado, mas ativação/segredos não verificados (bug de secrets registrado na regra) | [FATO] | Ferramentas “declaradas” podem não responder; risco de supply-chain/prompt-injection se ativadas sem governança |
| R7 | **Duplicação de control plane:** Orca (sessões) + AIOX master (orquestração) + futuro Paperclip (operação) disputam “quem manda” | [HIPÓTESE estrutural] | Duas filas de prioridade, duas trilhas de auditoria, decisões conflitantes |
| R8 | **OpenBot pausado:** formato de spec e caminho de escrita de volta ao repo não confirmados | [FATO] | Bridge vira beco sem saída se ativado prematuramente |
| R9 | **Paperclip sem equivalência de governança:** grants aditivos sem deny, advisories a reconciliar, telemetria padrão (REL-001) | [FATO documental] | Vazamento entre empresas/escopos e quebra do fail-closed do AIO se adotado como autoridade |
| R10 | **Conhecimento fragmentado:** KB do master restrita a `*kb`; Synapse sem engine local; memória AIOX Pro não auditada | [FATO] | Contexto inconsistente entre sessões/hosts; custo de contexto repetido |

## Plano de próximos passos (priorizado, sem executar nesta missão)

| Prioridade | Ação | Dono sugerido | Critério de saída |
|---|---|---|---|
| **P0** | Decidir e registrar: host primário (OpenCode vs. Claude Code), versão do core a pinar, revisão jurídica da licença, e destino de OpenBot (manter pausado) / Paperclip (só referência vs. piloto futuro) | CEO (+ Aria p/ o ADR) | ADR de adoção registrado no `aio-digital-office` com data, versão/commit e escopo |
| **P1** | Piloto isolado: instalar core+CLI `aiox` num repo de estudo (não neste), `aiox doctor`, diff espelhos × core publicado, smoke test de **uma** story SDC com orçamento de modelo limitado | Gage + Aria | Relatório de piloto com custo/tempo/qualidade e lista de gaps |
| **P2** | Higiene de fonte única: eleger o core pinado como fonte das personas; **gerar** Claude/OpenCode a partir dela em CI (com hash), aposentar cópias manuais | Gage + Orion (governança do framework) | Um comando regenera todos os espelhos; CI falha em drift |
| **P3** | Gates operacionais: instalar/avaliar CodeRabbit; decidir ativação MCP (via Gage, segredos corrigidos); decidir Synapse (só faz sentido completo no Claude) | Gage | Gate de review automatizado ativo **ou** exceção documentada |
| **P4** | Piloto Paperclip **somente se P0 autorizar**: ambiente isolado, sem credenciais AIO reais, tag fixada, advisories reconciliados, telemetria desligada, budgets com hard-stop; adapter para um único runtime | Aria + Quinn + Gage | Parecer de go/no-go contra a matriz da REL-001 apresentado ao CEO |
| **P5** | Escala: padronizar `.aiox-core` nos repos sob fronteiras L1–L4, `docs/stories/` e gates G0–G5 por repo, com métricas (ciclo, iterações de QA, custo/story) | PM/PO/SM + Gage | Primeiro release de processo medido; revisão desta auditoria em data marcada |

## Checklist de aprovação solicitado ao CEO

- [ ] Host primário e alternativo definidos (OpenCode / Claude Code).
- [ ] Versão do AIOX Core a pinar aprovada (sugerido: latest estável consultada, `v5.4.1`, ou commit específico justificado).
- [ ] Revisão jurídica da licença (MIT-style + trademarks + `NOASSERTION`) concluída para o uso pretendido.
- [ ] OpenBot: manter pausado até validação de formato/acesso — **sim/não**.
- [ ] Paperclip: apenas referência documental por ora — **sim/não** (piloto só via P4).
- [ ] Autorização (ou não) para o piloto P1 em repo isolado, com teto de custo de modelo explícito.

**Encerramento [FATO]:** esta entrega contém apenas os relatórios de auditoria em branch isolada (`docs/aiox-core-audit-2026-12-07`), sem merge, sem publicação na `main`, sem PR, sem deploy e sem alteração de documentos institucionais preexistentes, configurações ou credenciais.
