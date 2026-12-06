# Entregáveis REC-03, REC-07 e REC-08 — 2026-11-22

> **Estado:** DOCUMENTADO — entregáveis de REC-03, REC-07 e REC-08, aprovados pelo CEO em 2026-11-22. Não implementado, não testado, não ratificado como baseline técnica.
**Escopo:** documental. Nenhum schema, código, teste ou integração.

## 1. REC-03 — Crosswalk entre estados técnicos e OPS

**Regras fixas:** "concluído" no OPS exige verificação ou readback. Sucesso do worker não basta. UNKNOWN nunca vira falso, zero ou sucesso.

**Lacunas a preencher antes de ratificar:** Cycle, Attempt, Effect e Verification não têm estados especificados em fonte ratificada. Ficam UNKNOWN, e não são inferidos.

## 2. REC-07 — Tabela formal de estados

**Conjunto único de nomes (decisão de 2026-11-22):**

- STARTING: passo da saga de início. Não autoriza efeito.
- RESERVED: reserva adquirida com fence novo.
- DISPATCHABLE: pronto para despacho. Substitui READY_TO_DISPATCH, que vira alias.
**Estados de Operation (AUD9-05):** DRAFT, VALIDATED, AWAITING_APPROVAL, APPROVED, RESERVED, DISPATCHABLE (alias READY_TO_DISPATCH), DISPATCHING, OUTCOME_UNKNOWN, RECONCILIATION_REQUIRED, CONFIRMED_COMMITTED, CONFIRMED_NO_EFFECT, PARTIAL_EFFECT, CONFLICTING_EVIDENCE, COMPENSATION_REQUIRED, COMPENSATING, COMPENSATED, MANUAL_INTERVENTION_REQUIRED, BLOCKED, CANCELLED, CLOSED.

**Transições guardadas:**

**Invariantes:** STARTING e RESERVED não autorizam efeito. Sem aprovação, contrato, permissão ou fence não há dispatch. Fence obsoleto é rejeitado no destino. Incerteza falha fechado. Transições são eventos append-only. Escrita obsoleta é barrada por CAS e state_version.

**Critério de aceite (para a fase de teste, ainda não autorizada):** testes model-based, transições ilegais rejeitadas, replay determinístico, concorrência e state_version atômica.

## 3. REC-08 — Lista consolidada de critérios de validação

**Formato de cada critério:** pré-condição, estímulo, estado esperado, evidência observável e veredito PASS, FAIL ou INCONCLUSIVE. Execução somente no sandbox local, sem destinos reais.

**AC-01 a AC-22:** referenciados como harness da branch experimental do GitHub. Não foram lidos nesta rodada. Consolidá-los exige acesso a essa fonte, e este entregável ainda não os inclui.

## 4. Limites

Nenhum critério foi executado. Nenhum PASS é declarado. AUD9-01 e AUD9-02 permanecem como estão, conforme o registro de 2026-11-22.

