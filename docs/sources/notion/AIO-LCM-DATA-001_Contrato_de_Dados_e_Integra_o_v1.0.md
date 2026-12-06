# AIO-LCM-DATA-001 — Contrato de Dados e Integração v1.0

**Identificador:** AIO-LCM-DATA-001
**Versão:** 1.0
**Data:** 2026-10-29
**Autoridade:** CEO
**Estado:** Proposta técnica preparada para orientar a implementação; não representa autorização para conectar, gravar ou migrar dados.

## 1. Objetivo

Definir o contrato mínimo de dados entre o AIO Hub — Ciclo de Vida e as fontes oficiais dos projetos. O AIO Hub funciona como camada de consulta, coordenação e visualização. Não cria uma base concorrente nem substitui as fontes oficiais.

## 2. Princípios obrigatórios

- Fonte oficial por domínio/projeto: cada fonte continua autoridade sobre os dados que governa.
- Identidade estável: cada projeto tem um project_id canônico; nomes são rótulos mutáveis.
- Proveniência: todo dado consolidado aponta para fonte, registro, momento de leitura e estado de verificação.
- Separação: lifecycle_stage e asset_classification são dimensões independentes.
- Sem inferência silenciosa: ausência de informação significa desconhecido/não verificado, não valor presumido.
- Leitura primeiro: integração inicial read-only (somente leitura).
- Escrita somente após desenho específico, autorização do CEO, política de permissões, auditoria, testes e plano de reversão.
- Histórico de produção append-only (somente acréscimo), com correções por novos eventos e não por apagamento silencioso.
## 3. Entidades e campos mínimos

### Project

- project_id: identificador canônico e estável.
- canonical_name: nome atual do projeto.
- purpose: finalidade declarada.
- lifecycle_stage: uma das sete etapas ou unknown.
- asset_classification: uma das seis classificações ou unknown.
- official_source_ref: referência da fonte oficial.
- accountable_owner: autoridade responsável.
- operational_owner: responsável operacional, se identificado.
- current_version: versão do artefato/projeto quando aplicável.
- last_source_read_at: data/hora da última leitura da fonte.
- last_verified_at: data/hora da última verificação substantiva.
- verification_status: unverified, partial, verified, conflict, stale ou unavailable.
### Evidence

- evidence_id, project_id, source_ref, evidence_type, observed_at.
- issuer_or_owner: emissor ou responsável, se conhecido.
- integrity_ref: hash ou mecanismo de integridade, quando disponível.
- verification_status e notes: estado da verificação e ressalvas.
### Dependency

- dependency_id, source_project_id, target_project_id.
- dependency_type: técnica, dados, equipe, processo, legal, financeira ou serviço.
- validation_status: proposed, confirmed, rejected ou unknown.
- evidence_refs e last_verified_at.
### GateRecord

- gate_id, project_id, lifecycle_stage e criteria versionados.
- evidence_refs: evidências associadas a cada critério.
- decision: pending, passed, blocked, rejected ou not_applicable.
- approver_required, approver_ref, decided_at, reason e event_ref.
### LifecycleEvent

- event_id, project_id, event_type, previous_value e new_value.
- requested_by, executed_by, approved_by, quando aplicável.
- occurred_at, reason, evidence_refs, source_ref e event_integrity_ref.
## 4. Estados de informação

- unknown: não conhecido.
- pending: aguardando coleta ou decisão.
- partial: há dados, mas faltam campos/evidências.
- verified: conferido contra fonte autorizada.
- conflict: fontes ou registros divergem.
- stale: informação excedeu a validade definida.
- unavailable: fonte indisponível ou sem permissão.
Não converter automaticamente esses estados em aprovação ou prontidão.

## 5. Regras de leitura e reconciliação

1. Resolver identidade do projeto antes de consolidar conteúdo.
1. Ler somente a fonte autorizada para o domínio.
1. Registrar referência e timestamp de leitura.
1. Comparar o dado recebido com o último estado consolidado.
1. Se houver conflito, manter conflito explícito e encaminhar para resolução humana.
1. Não sobrescrever fonte oficial nem alterar dados de origem.
1. Exibir a idade do dado e seu estado de verificação na interface.
1. Não usar cache como prova de estado atual; identificar cache e horário.
## 6. Segurança e autorização

A primeira integração deve operar com permissões mínimas e leitura somente. Credenciais permanecem fora do HTML e do navegador. Não expor tokens, segredos ou dados pessoais no AIO Hub. Qualquer escrita, automação, migração ou alteração de permissão exige desenho de segurança separado, autorização explícita e trilha auditável.

## 7. Critérios de aceite para futura integração

- Mapeamento documentado de cada project_id para sua fonte oficial.
- Leitura de amostra com readback da fonte.
- Correspondência de identidade sem ambiguidade.
- Estados unknown, partial, conflict, stale e unavailable demonstrados.
- Nenhuma escrita ou mutação na fonte durante o piloto read-only.
- Logs de leitura, erros, permissões e proveniência.
- Testes de falha, indisponibilidade, duplicidade e conflito.
- Plano de interrupção e reversão.
- Aprovação técnica e de segurança antes de produção.
## 8. Fora de escopo

Este contrato não cria banco de dados, API, credenciais, autenticação, RBAC/ABAC, sincronização, jobs, conectores, migração ou gravação. Não autoriza movimentação de dados entre sistemas. Não define ainda tecnologias de implementação.

## 9. Relação com a especificação

Complementa AIO-LCM-SPEC-001 — Ciclo de Vida de Projetos e Produtos v1.0. Em caso de conflito, prevalecem as regras de governança e a fonte oficial de cada projeto; a divergência deve ser registrada e submetida ao CEO quando envolver decisão reservada.

