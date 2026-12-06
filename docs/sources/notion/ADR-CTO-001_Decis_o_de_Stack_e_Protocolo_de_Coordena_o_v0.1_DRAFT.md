# ADR-CTO-001 — Decisão de Stack e Protocolo de Coordenação v0.1 — DRAFT

Identificador: ADR-CTO-001
Projeto: AIO-TECH-CONTRACT-001
Versão: 0.1 — DRAFT PARA DECISÃO TÉCNICA
Data: 2026-10-30
Owner proposto: CTO
Revisão necessária: Engenharia Sênior/Full Stack, OPS, Orquestrador e Segurança/Risk.
Estado: DECISÃO NÃO TOMADA — NÃO RATIFICADO — NÃO AUTORIZA IMPLEMENTAÇÃO.

# 1. Pergunta arquitetural

Qual mecanismo concreto será a autoridade durável para reservar uma Task/Cycle, atribuir ownership, emitir fencing tokens monotônicos e autorizar dispatch sem permitir que workers obsoletos produzam efeitos?

# 2. Evidência documental disponível

ARQ-001 define arquitetura lógica e governança, mas declara que não comprova runtime ou integração.
AIO-LCM-DATA-001 determina leitura primeiro, fonte oficial por domínio, proveniência e escrita somente após autorização específica.
AIO-CTO-DEC-001 autoriza auditoria, reconciliação, especificação, desenho e planejamento, mas não presume implementação nem infraestrutura paga.
AIO-TECH-CONTRACT-001 v0.2.9 exige autoridade persistente, exclusão atômica, lease, fencing e validação no ponto de dispatch.
AUDIT-009 mantém AUD9-01 como bloqueador.

Resultado da inspeção: os documentos consultados não identificam uma stack de produção canônica para o coordenador de execução, nem comprovam um banco, fila, engine, isolamento, constraints, deployment ou destino que implemente fencing. A disponibilidade de ferramentas/conectores no workspace não é evidência de que estejam implantados no AIO Digital Office.

# 3. Decisões que o CTO precisa registrar

# 4. Alternativas a avaliar — não selecionadas

A. Banco relacional transacional como autoridade de reserva, com constraints e compare-and-set/locks, outbox transacional e workers. Só é aceitável se o mecanismo real suportar as garantias exigidas e o fencing chegar ao ponto de efeito.

B. Coordenador de consenso/serviço de locks dedicado, com fencing monotônico e persistência própria. Só é aceitável se operação, disponibilidade, failover, restore e custo forem compatíveis e o destino validar fencing.

C. Modelo híbrido: banco transacional para estado de negócio e coordenador dedicado para lease/fencing. Exige prova de consistência entre autoridades e tratamento de falhas parciais; não presumir superioridade.

D. Execução manual controlada para destinos sem fencing/deduplicação verificável. É o perfil conservador, não uma solução de automação.

Não escolher tecnologia por familiaridade ou disponibilidade de integração. Comparar stack já existente, maturidade, consistência, durabilidade, operação, custo, lock-in, segurança, observabilidade e capacidade de prova.

# 5. Regras invariantes propostas

- Uma única autoridade persistente define o owner e a reserva vigente.
- Token de fencing é monotônico e não pode ser reutilizado após restore/failover.
- Worker sem ownership atual não pode liberar dispatch.
- Fencing precisa ser validado no recurso que aceita o efeito; validação apenas local não impede worker antigo.
- Perda de quorum/autoridade, token incerto ou estado ambíguo implica fail-closed.
- STARTING não libera dispatch.
- OUTCOME_UNKNOWN não permite retry automático.
- Outbox reduz perda entre commit local e publicação, mas não torna atômico o efeito remoto.
- Exactly-once não pode ser prometido sem cooperação e deduplicação contratual do destino.
# 6. Inventário técnico obrigatório antes da escolha

O CTO/Engenharia deve anexar evidências, não apenas declarações:

- repositório e commit/branch relevantes;
- ambiente e deployment efetivamente usados;
- banco/engine/versão e configuração de transação;
- fila/outbox/worker existentes, se houver;
- modelo de autenticação e identidade de serviço;
- destinos e operações que precisam de dispatch;
- limites de custo e serviços pagos já autorizados;
- backup/restore, retenção e recuperação atuais.
Se o inventário não existir ou não puder ser verificado, declarar explicitamente “não identificado” e apresentar decisão de arquitetura greenfield separada da arquitetura em produção.

# 7. Critérios para aprovar o ADR

- Escolha justificada contra alternativas.
- Autoridade única e invariantes definidos.
- Diagrama de sequência com commits e fronteira de dispatch.
- Matriz de crash/failover/partition/restore.
- Fencing validado no ponto efetivo de efeito, ou lista explícita de destinos não elegíveis para automação.
- Plano de teste com oráculos e critérios mensuráveis.
- Parecer OPS/Orquestrador e Segurança/Risk registrado.
- Sem custo, recurso pago, integração, mudança de permissão ou produção sem autorização específica.
# 8. Estado

ADR-CTO-001: DRAFT — DECISÃO NÃO TOMADA.
Stack canônica: NÃO IDENTIFICADA nas fontes examinadas.
AUD9-01: BLOQUEADOR ABERTO.
Testes: NÃO EXECUTADOS.
Runtime/infraestrutura/integração: NÃO ALTERADOS.
Schema freeze: BLOQUEADO.

Próxima ação: CTO/Engenharia preencher inventário real e registrar decisão técnica com evidências. Este documento não escolhe stack e não constitui ratificação.

# 9. Fontes

- ARQ-001: ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0
- AIO-LCM-DATA-001: AIO-LCM-DATA-001 — Contrato de Dados e Integração v1.0
- AIO-CTO-DEC-001: AIO-CTO-DEC-001 — Aprovação das Cinco Frentes de Evolução Tecnológica — 2026-10-30
- v0.2.9-draft: AIO-TECH-CONTRACT-001 — Reconciliação v0.2.9-draft
- AUDIT-009: AIO-TECH-AUDIT-009 — Auditoria Independente da v0.2.9
- REMEDIATION-009: AIO-TECH-REMEDIATION-009 — Plano de Resolução dos Bloqueadores AUD9-01 e AUD9-02
Preservar documentos anteriores; este é um novo registro de decisão, sem alteração dos originais.

