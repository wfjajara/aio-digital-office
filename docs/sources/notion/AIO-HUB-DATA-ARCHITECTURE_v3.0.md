# AIO_HUB_DATA_ARCHITECTURE_v3.0

**Source:** Notion  
**Source ID:** `409fd84ad77781a89d13dca46eadc410`  
**Source URL:** https://app.notion.com/p/409fd84ad77781a89d13dca46eadc410  
**Observed:** 2026-12-06  
**Authority:** Original Notion page remains canonical. This is an additive snapshot for engineering reference.

---

**Identificador:** AIO-HUB-DATA-ARCH-003
**Versão:** 3.0 \| **Estado:** arquitetura lógica proposta; schema físico bloqueado

## Decisão principal

Adotar uma camada lógica de dados federada. AIO Hub apresenta e correlaciona dados autorizados; cada projeto conserva suas fontes oficiais e políticas. Não presumir banco único nem migrar dados por inferência.

## Domínios

Identity & Access; Organization & Roles; Agent & Capability; Projects; Requests & Commands; Tasks & Workflows; Approvals & Decisions; Policies & Risks; Evidence & Knowledge; Execution Events & Trace; Cost & Value; Integrations & Destinations; Observability & Quality; Audit & Version History.

## Entidades lógicas

- Project: project\_id, owner, source\_ref, status.
- Artifact: artifact\_id, project\_id, version, canonical\_ref, authority, verification\_state.
- Decision: decision\_id, approver, scope, limits, source\_ref.
- Request/Task/Workflow: IDs, solicitante, objetivo, projeto, owner, dependências, estado, gates e aceite.
- Agent/Capability: identidade, versão, escopos, ações permitidas/negadas, entradas, saídas, testes.
- Approval/Policy/Risk: categoria, aprovador, validade, limites, regra, owner, controles e evidências.
- Evidence: source\_ref, claim, captured\_at, validity, confidence, limitations.
- ExecutionEvent: event\_id, trace\_id, task\_id, actor, event\_type, occurred\_at, result e evidence\_refs.
- CostEntry/ValueEntry: agente, tarefa, projeto, provedor/modelo, período, moeda, método, fonte e confiança.
- Integration/AuditEvent: destino/operação, permissão, estado, readback e trilha de mudança.

## IDs e proveniência

IDs nativos existentes são preservados; chaves de consolidação não substituem IDs originais. Eventos carregam trace\_id, event\_id, parent\_event\_id e sequence. Operações potencialmente externas exigem operation\_id, dispatch\_id, attempt\_id, cycle\_id, idempotency\_key e fencing\_token conforme contrato ratificado. Escopo de unicidade e retenção ainda precisam ser fechados em AUD9-03.

Cada dado derivado inclui source\_system, source\_record\_id, captured\_at, autoridade, estado de verificação, confidence, validade/freshness, método/versão de cálculo e limitações.

Estados de evidência: NOT\_VERIFIED, PARTIAL, SUFFICIENT, FAILED, STALE e CONFLICT. Ausência = N/D/NOT\_MEASURED, não zero.

## Execution Trace e IO Coach

Evento de trace inclui ator, ação, recurso, escopo, decisão de permissão, versão de política, referências de entrada/saída/evidência, IDs de operação/dispatch/attempt/cycle, estado e erro. JSONL append-only é formato proposto; não prova imutabilidade sem armazenamento protegido, controle de acesso e auditoria.

Separar custo observado (fatura/medição), estimado (rate card aplicado a unidades observadas), imputado (rateio) e proxy. ROI só quando custo, valor, período e método forem comparáveis e evidenciados. Sem telemetria confiável: NOT\_MEASURED.

## Segurança e migração

Segredos fora de documentos/logs; minimização de dados; acesso por papel/projeto/ação; retenção aprovada; backup e restauração testada. Migração exige inventário, mapeamento, teste isolado, comparação de IDs/contagens/hashes, aprovação específica e readback.

## Gate

Não criar schema físico nem congelar contrato até ADR-001, AUD9-01/02, AUD9-03 e DestinationContracts serem resolvidos/ratificados.

## Aditivo arquitetural — Universal Tool Freedom — 2026-10-30

**Decisão aprovada pelo CEO:** nenhuma ferramenta, plataforma, fornecedor, modelo de IA ou ambiente tecnológico é obrigatório ou exclusivo por decisão arquitetural. As ferramentas atuais são opções de teste, não limites permanentes.

A arquitetura deve permitir escolha, combinação, substituição e experimentação de ferramentas existentes ou futuras; interoperabilidade por contratos e adaptadores; portabilidade de dados e configurações; operação SaaS, local, self-hosted, open source, comercial, gratuita, própria, online ou offline; e neutralidade nas recomendações dos agentes.

O Tool & Integration Management Center é um requisito lógico para catálogo, conectores, adaptadores, compatibilidade, permissões, estado, custo e evidências. Sua inclusão documental não significa que esteja implementado.

A liberdade de escolha não autoriza automaticamente acesso a dados, credenciais, despesas, contratação, migração, publicação, ações externas ou conexão de produção. Permanecem válidos os controles de segurança, privacidade, autorização e aprovação executiva.

Abrangência: AIO Hub, Orquestrador, agentes, departamentos, IO Coach Intelligent, projetos atuais e futuros. Decisão de referência: [AIO-ARCH-DEC-TOOL-FREEDOM-001 — Universal Tool Freedom v1.0](https://app.notion.com/p/409fd84ad7778198920dcea07d47a999).

**Estado:** aditivo documental registrado; implementação, integração e testes de substituição/interoperabilidade não declarados.

## Adendo de precedência — camada lógica federada e fontes de autoridade — 2026-11-23

Esta arquitetura de dados v3.0 permanece proposta lógica, com schema físico bloqueado. A frase histórica “AIO Hub apresenta e correlaciona dados autorizados” deve ser entendida como capacidade institucional de visão/correlação e coordenação, não como declaração de que o AIO Hub seja o banco, o SoR universal, a interface de usuário ou o runtime de execução.

A arquitetura integrada vigente mantém:

- AIO Hub: capacidade transversal institucional de inteligência, comando, controle e coordenação.
- Ecosystem Portal: apresentação, navegação e experiência de entrada.
- M01: Catálogo Funcional e Coordenação de Módulos por mandato aprovado, sem ownership universal de dados.
- Hub Platform Runtime: fronteira lógica técnica de execução, policy/enforcement e traces; instância e SoRs concretos ainda UNKNOWN.
- M02: AIO Second Brain interno para conhecimento/proveniência do ecossistema AIO; ORB é projeto global independente.
- Domínios/projetos: conservam seus próprios SoRs e políticas. Camada lógica federada não significa banco único, migração ou cópia autoritativa.

As entidades, IDs e JSONL desta arquitetura permanecem propostas lógicas; não são schemas congelados, ledger imutável ou implementação. AUD9-01/02/03, DestinationContracts, SoRs, owner/custody e gates P0.31 continuam conforme seus estados.

**Fonte de precedência:** [ARQ-001 — Arquitetura Consolidada do AIO Digital Office — v1.0](https://app.notion.com/p/408fd84ad77781cf8a33ed861dddfe98); [AIO-IF-RECON-001 — Global Interface Contract Reconciliation — v0.1 Draft](https://app.notion.com/p/410fd84ad777817da401e2059021e793).

**Estados:** DOCUMENTED — adendo; VERIFIED — readback pendente; IMPLEMENTED — somente documentação; TESTED — não executado; SYNCED — não realizado.

## Precedência confirmada — revisão sistemática M01–M14 — 2026-11-24

A arquitetura lógica de dados federada e o bloqueio de schema físico permanecem. AIO Hub é capacidade transversal institucional, não banco universal, SoR, UI ou runtime. M01 é Catálogo Funcional e Coordenação de Módulos; M02 é AIO Second Brain interno; ORB é projeto global independente; domínios/projetos conservam seus SoRs. Entidades, IDs e JSONL permanecem propostas lógicas; nenhuma migração, schema físico ou ledger foi implementado. Fonte: ARQ-001 ADENDO 031 e decisões CEO referenciadas.

### Readback pós-gravação — precedência M01–M14 — 2026-11-24

Fetch posterior confirmou a presença da nota de precedência desta revisão. VERIFIED: presença textual confirmada; não comprova ratificação técnica, implementação, teste ou sincronização.

## Atualização documental — análise individual de provedores backend e dados — 2026-11-24

A avaliação individual dos candidatos PostgreSQL, Supabase, Appwrite, Directus, Airbyte e Dagster foi registrada no AIO-TOOL-CATALOG-001, seção 25.

### Implicações para a arquitetura de dados

- PostgreSQL permanece candidato de referência para SoR relacional, mas não há provedor, topologia, versão patch ou schema físico ratificados.
- PostgreSQL 19 foi lançado em 19/11/2026 e substitui a referência “versão major atual 18” do perfil histórico do Tool Catalog. A adoção de v19 não é automática; dependências, extensões, drivers e suporte devem ser fixados antes de baseline.
- Supabase e Appwrite são BaaS alternativos com sobreposição relevante; não selecionar ambos como padrão sem requisitos distintos.
- Directus pode operar como Data Studio/API sobre banco existente, sem substituir o SoR.
- Airbyte cobre ingestão/replicação; Dagster cobre orquestração de pipelines/assets. São funções complementares.
- Airbyte ELv2 restringe oferecer o software como managed service que exponha substancialmente suas funcionalidades; cada conector deve ter licença verificada.
- Supabase Cloud Free e Appwrite Cloud Free têm quotas e pausa por inatividade; não são garantias de produção ou continuidade. Self-hosting transfere operação, segurança, backup, HA e recuperação ao operador.
- Directus MSCL/Open Innovation Grant depende de elegibilidade e termos; elegibilidade AIO não verificada.
- Dagster OSS Apache 2.0 é distinto de Dagster+ pago.

### Gate preservado

Nenhum schema físico será criado ou congelado e nenhum DestinationContract será ratificado por esta análise. Permanecem os gates existentes ADR-001, AUD9-01/02, AUD9-03 e DestinationContracts. O adendo de liberdade de ferramentas continua válido: nenhum fornecedor é obrigatório ou exclusivo.

### Estado

DOCUMENTADO: perfis individuais e mapeamento de capabilities registrados no Tool Catalog.
IMPLEMENTADO: somente atualização documental.
TESTADO: não realizado.
VERIFICADO: readback desta atualização pendente.
SINCRONIZADO: não realizado.

---

## Snapshot integrity note

This is a dated export of the retrieved Notion page. It preserves the source's own decision and maturity statements and does not imply implementation, testing, independent verification or complete synchronization.
