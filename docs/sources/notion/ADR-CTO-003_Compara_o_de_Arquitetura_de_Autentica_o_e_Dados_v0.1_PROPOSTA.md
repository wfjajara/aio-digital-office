# ADR-CTO-003 — Comparação de Arquitetura de Autenticação e Dados v0.1 — PROPOSTA

Identificador: ADR-CTO-003
Projeto: AIO Digital Office / AIO-TECH-CONTRACT-001
Versão: 0.1 — PROPOSTA COMPARATIVA PARA DECISÃO DO CEO
Data: 2026-10-30
Estado: PROPOSTA DOCUMENTAL — NÃO RATIFICADA — NÃO AUTORIZA CONEXÃO, CONTRATAÇÃO OU IMPLEMENTAÇÃO.
Base de decisão: direção A aprovada pelo CEO em ADR-CTO-002, seção 15: remover Neon dos caminhos ativos. Neon permanece proibido e excluído.

# 1. Resumo executivo

Esta proposta compara três padrões para autenticação e dados do AIO Control Plane, sem conectar a qualquer serviço:

- **Opção A — Plataforma integrada:** Supabase Auth + PostgreSQL gerenciado.
- **Opção B — Serviços separados:** Clerk para identidade + PostgreSQL gerenciado independente (por exemplo, Amazon RDS for PostgreSQL).
- **Opção C — Ecossistema AWS:** Amazon Cognito para identidade + Amazon RDS for PostgreSQL para dados.
**Recomendação arquitetural preliminar:** manter identidade e persistência desacopladas por contratos internos, com PostgreSQL transacional como candidato para dados de negócio e coordenação, e um provedor de identidade independente. A opção B é a melhor referência de arquitetura desacoplada; a opção A é a candidata de menor complexidade operacional inicial; a opção C é adequada se houver decisão estratégica de padronizar a operação na AWS e capacidade de engenharia para isso.

**Nenhuma opção está escolhida.** Não há evidência suficiente de volume, requisitos de conformidade, orçamento, residência de dados, SLA, destinos de dispatch ou owners para selecionar fornecedor.

# 2. Separação essencial de problemas

Esta ADR avalia dois domínios que não devem ser confundidos:

1. **Identidade e acesso do produto:** login, MFA, sessão, usuários, organizações/tenants, memberships e autorização por recurso.
1. **Persistência e coordenação operacional:** dados de negócio, transações, reservas concorrentes, leases, fencing tokens, outbox, idempotência e recuperação.
Um provedor de autenticação não resolve coordenação transacional. A presença de PostgreSQL também não prova fencing. AUD9-01 continua aberto até que mecanismo concreto, persistência monotônica, enforcement no ponto de efeito e recuperação de failover/restore sejam demonstrados. AUD9-02 continua aberto até existir DestinationContract real por destino/operação.

# 3. Critérios de comparação

# 4. Opção A — Supabase Auth + PostgreSQL gerenciado

**Arquitetura:** Supabase Auth emite identidade/sessão; PostgreSQL guarda dados e tabelas de domínio. A aplicação Next.js chama o backend por camada server-side; políticas RLS (Row Level Security, segurança em nível de linha) são defesa adicional, não substituto da autorização de negócio.

**Pontos fortes**

- Menor número de fornecedores e menor esforço inicial de integração.
- Auth oferece password, magic link, OTP, OAuth e SSO; JWT integra com RLS do Postgres.
- PostgreSQL gerenciado e Auth no mesmo ecossistema reduzem o trabalho de operação inicial.
- Plano Pro publicado a partir de US$ 25/mês; inclui 100 mil MAU, 8 GB de disco por projeto e 250 GB de egress. Crédito mensal de compute cobre uma instância Micro conforme a página oficial.
**Riscos/limitações**

- Identidade e dados ficam mais acoplados ao mesmo fornecedor e ao modelo de integração Supabase.
- RLS e grants exigem revisão rigorosa; chave de serviço nunca deve chegar ao browser.
- Plano e compute crescem com projetos, armazenamento, tráfego, backups e add-ons; o valor base não é TCO.
- A plataforma não entrega automaticamente fencing no destino nem prova de exactly-once.
**Custo de referência:** a partir de US$ 25/mês no Pro para uma organização/projeto com compute Micro coberto pelo crédito informado; extras de compute, uso, egress, backup/PITR e recursos Team/Enterprise podem elevar o valor. Não inclui impostos, câmbio ou operação.

**Fontes:** Supabase Pricing; Supabase Auth; Billing e compute.

# 5. Opção B — Clerk + PostgreSQL gerenciado independente

**Arquitetura:** Clerk cuida de login, MFA, sessões e recursos de organização; PostgreSQL gerenciado separado guarda usuários internos, tenants, permissões efetivas, dados e transações. Backend valida token/sessão Clerk e traduz subject externo para um user_id interno estável. Toda autorização sensível ocorre server-side.

**Pontos fortes**

- Separa o ciclo de vida da identidade do ciclo de vida dos dados.
- Permite trocar o provedor de identidade sem migrar todo o banco de negócio, desde que o mapeamento de identidade seja desenhado desde o início.
- Clerk documenta organizações, memberships, roles e permissions via Backend API.
- A base PostgreSQL pode ser escolhida e operada separadamente, permitindo portabilidade de dados e controle transacional.
**Riscos/limitações**

- Dois fornecedores, dois conjuntos de credenciais, custos e superfícies operacionais.
- Sincronização por webhooks é assíncrona; não deve ser a única fonte síncrona para uma decisão de autorização crítica. O backend deve validar sessão e consultar/usar autorização consistente no seu próprio domínio.
- É necessário definir o que é autoridade para usuários, memberships e papéis; não duplicar permissões sem regra de reconciliação.
- RDS tem custo variável por região, classe, armazenamento, I/O, backups, tráfego e alta disponibilidade. Multi-AZ pode custar aproximadamente o dobro de Single-AZ conforme AWS.
- Clerk e RDS não implementam fencing entre si.
**Custo de referência:** Clerk Hobby é gratuito até 50 mil MRU por aplicação, mas tem limitações; Pro aparece a US 20/mês com cobrança anual (US 25 mensal na página atual) e inclui 50 mil MRU, MFA e recursos de produção. PostgreSQL é adicional: RDS sob demanda varia por região/tamanho, storage, backups e HA. Orçamento exige AWS Pricing Calculator com região e perfil definidos.

**Fontes:** Clerk Pricing; Clerk Backend API — organizations/memberships/permissions; Clerk Webhooks; Amazon RDS PostgreSQL Pricing; AWS RDS billing e Multi-AZ.

# 6. Opção C — Amazon Cognito + Amazon RDS for PostgreSQL

**Arquitetura:** Cognito User Pools fornece autenticação e tokens; aplicação/backend AWS ou Vercel valida JWT e controla autorização; RDS PostgreSQL guarda dados. Integração de rede, secrets, backups e monitoramento precisa ser desenhada explicitamente.

**Pontos fortes**

- Identidade gerenciada dentro do ecossistema AWS.
- Cognito oferece nível gratuito de até 10 mil MAU para Lite/Essentials, sujeito a condições e recursos escolhidos.
- RDS PostgreSQL oferece controles gerenciados de backup, opções Single-AZ/Multi-AZ e escala configurável.
- Adequada para organização com competência operacional AWS, IAM e observabilidade já estabelecidas.
**Riscos/limitações**

- Mais decisões e configuração operacional: IAM, rede/VPC, security groups, conectividade do runtime Vercel, secrets, logs, backups e recuperação.
- A curva operacional e a necessidade de engenharia especializada são maiores.
- Preço de Cognito depende de tier, MAU, SMS/MFA e federação; RDS depende de região, classe, storage, I/O, backup e HA.
- Forte dependência do ecossistema AWS, embora PostgreSQL preserve portabilidade do dado.
- Cognito + RDS não resolvem fencing/dispatch automaticamente.
**Custo de referência:** Cognito tem free tier de até 10 mil MAU em Lite/Essentials conforme página oficial; acima disso, preço depende do tier e uso. RDS é cobrado por instância, storage, backup e transferência. Multi-AZ custa mais que Single-AZ. Não é possível estimar total confiável sem região, classe, disponibilidade, tráfego e retenção.

**Fontes:** Amazon Cognito Pricing; Cognito FAQs; Amazon RDS PostgreSQL Pricing.

# 7. Matriz comparativa resumida

As classificações são avaliação arquitetural preliminar, não benchmark ou garantia de performance.

# 8. Arquitetura lógica recomendada independentemente do fornecedor

1. **Identity Adapter:** camada server-side única para validar sessão/token, normalizar subject e entregar contexto autenticado. Componentes da aplicação não chamam SDK de fornecedor em toda parte.
1. **Internal Identity Map:** tabela própria com user_id imutável, provider, provider_subject, status e timestamps. E-mail não é chave primária nem vínculo automático suficiente.
1. **Tenant & Authorization Service:** user_tenant_membership, roles, permissions e políticas; validação server-side em cada operação sensível. Tenant vindo do browser é apenas solicitação, nunca prova de acesso.
1. **Data Access Layer:** acesso ao banco exclusivamente pelo backend, com transações, constraints, migrações revisadas e credenciais de privilégio mínimo.
1. **Audit/Trace:** eventos correlacionados com actor_id, tenant_id, request_id, action, decision e outcome; nunca registrar token ou secret.
1. **Provider Boundary:** adaptadores isolam fornecedor de identidade e banco; exportação e migração são requisitos desde o primeiro schema.
1. **Fail-closed:** sem identidade válida, membership confirmado ou autorização, responder bloqueado; não usar permissões em cache sem validade definida.
1. **No direct client persistence:** browser não escreve diretamente em tabelas operacionais críticas; evitar localStorage que reporte gravação como persistida.
# 9. Arquitetura de coordenação — requisito separado

A escolha de auth/data do produto não fecha AUD9-01. Para o AIO Orchestrator, o desenho futuro ainda exige:

- autoridade única para reservation/lease/fencing;
- transação/constraint/CAS atômica;
- fencing token monotônico que sobreviva a failover e restore;
- verificação do token no ponto real que aceita o efeito;
- outbox e recuperação de commit ambíguo;
- DestinationContract por operação;
- destinos sem fencing/deduplicação ficam em execução manual controlada.
PostgreSQL pode ser candidato para autoridade de coordenação, mas só após desenho, implementação e provas específicas. Não afirmar que qualquer opção A/B/C já satisfaz o contrato.

# 10. Recomendação e decisão solicitada

**Recomendação de arquitetura:** adotar o padrão desacoplado da Opção B como referência de longo prazo, sem contratar Clerk nem RDS agora. Manter a Opção A como alternativa pragmática de MVP se o CEO priorizar menor operação e aceitar maior acoplamento de auth/dados. Reservar Opção C para cenário em que a organização decida padronizar AWS e tenha owner técnico experiente.

**Antes de selecionar fornecedor, exigir:**

- inventário de usuários/tenants, tipos de login, MFA, SSO e requisitos de recuperação;
- volume previsto de usuários ativos/retidos, tráfego, dados, região e retenção;
- requisitos de privacidade, residência, auditoria e exportação;
- owner técnico/segurança nomeado;
- estimativa de TCO em USD e BRL com câmbio/impostos explicitados;
- desenho de migração, identidade interna e rollback;
- prova de isolamento tenant e política de autorização server-side.
**Decisão solicitada ao CEO (ainda não tomada):**

1. Escolher direção A, B ou C para detalhamento técnico — não é autorização de contratação.
1. Definir se o orçamento mensal de infraestrutura deve respeitar algum teto já aprovado ou se CFO deve apresentar cenários sem compromisso.
1. Autorizar, em decisão separada, eventual protótipo local/mockado sem rede depois do desenho de segurança.
# 11. Custos — premissas e limites

- Valores consultados em páginas públicas dos fornecedores em 2026-10-30, expressos em USD.
- Não foram calculados impostos, IOF, câmbio, suporte contratado, custos de operação humana, egress real, logs, backups avançados ou custos de migração.
- Supabase Pro: preço inicial publicado de US$ 25/mês, com compute credit descrito na página; projetos/compute adicionais e uso variável podem aumentar a conta.
- Clerk: página de preços exibe Hobby gratuito e Pro a US$ 20/mês em cobrança anual; a cobrança mensal pode ser diferente. Banco é custo adicional.
- Cognito: free tier de até 10 mil MAU em Lite/Essentials; SMS, MFA e recursos/tier podem gerar cobranças. RDS exige cálculo por região e configuração.
- Nenhuma contratação, trial, projeto, conta, conexão, secret ou recurso pago foi criado.
# 12. Registro de autorização e limites

- Preparar esta comparação documental: AUTORIZADO PELO CEO.
- Criar/alterar conta de fornecedor: NÃO AUTORIZADO.
- Conectar a Supabase, Clerk, AWS ou outro provedor: NÃO AUTORIZADO.
- Neon: PROIBIDO E EXCLUÍDO; não conectar, consultar, testar ou reativar.
- Criar banco, projeto, tabela, schema, usuário ou credencial: NÃO AUTORIZADO.
- Ler/escrever dados pessoais ou migrar usuários: NÃO AUTORIZADO.
- Contratar, pagar, habilitar plano ou recurso: NÃO AUTORIZADO.
- Alterar código, GitHub, Vercel, env/secrets, DNS ou workflows: NÃO AUTORIZADO.
- Executar build, teste de integração, endpoint, health ou canary: NÃO AUTORIZADO.
- Seleção final de arquitetura/fornecedor: PENDENTE DE DECISÃO DO CEO.
# 13. Fontes primárias consultadas

- Supabase Pricing: https://supabase.com/pricing
- Supabase Auth: https://supabase.com/docs/guides/auth
- Supabase Billing: https://supabase.com/docs/guides/platform/billing-on-supabase
- Clerk Pricing: https://clerk.com/pricing
- Clerk Backend API: https://clerk.com/docs/reference/backend-api
- Clerk Webhooks: https://clerk.com/docs/guides/development/webhooks/overview
- AWS Cognito Pricing: https://aws.amazon.com/pt/cognito/pricing/
- AWS Cognito FAQs: https://aws.amazon.com/cognito/faqs/
- Amazon RDS PostgreSQL Pricing: https://aws.amazon.com/rds/postgresql/pricing/
- Amazon RDS on-demand/Multi-AZ billing: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_OnDemandDBInstances.html
Documento comparativo novo. Preserva ADR-CTO-001 e ADR-CTO-002; não altera fontes anteriores nem cria integração.

# 14. Adenda de atualização de preços e premissas — 2026-10-30

**Motivo:** revisão documental das referências públicas de preço e das unidades de cobrança. Esta adenda complementa a versão 0.1; não substitui a análise funcional nem escolhe fornecedor.

## 14.1 Supabase — separar assinatura, compute e uso

A documentação oficial de billing consultada nesta atualização explicita que a assinatura da organização e o compute de cada projeto são componentes distintos. Cada projeto possui uma instância PostgreSQL dedicada, e compute é cobrado independentemente do uso do banco; compute é item sem quota incluída na tabela de uso. A documentação atual lista, para Pro/Team, quotas como 100.000 MAU, 8 GB de banco por projeto e 250 GB de egress, com excedentes tarifados. A página de compute lista Micro por aproximadamente US$ 10/mês.

**Correção de leitura financeira:** não tratar US$ 25/mês como custo total garantido de um projeto em produção. A estimativa deve separar assinatura Pro, compute por projeto, armazenamento/egress excedentes, backups/PITR, add-ons e impostos. A afirmação anterior sobre crédito de compute deve ser revalidada na página de pricing/checkout aplicável ao plano e à organização antes de qualquer orçamento; não usar esse crédito como premissa fechada.

Fontes oficiais: Supabase billing e Supabase compute and disk.

## 14.2 Clerk — distinguir MRU de MAU e preço anual/mensal

A atualização de planos publicada pelo Clerk em 5 fev. 2026 informa 50.000 Monthly Retained Users (MRU) incluídos no plano gratuito Hobby e Pro a partir de US 20/mês em cobrança anual. A referência pública também informa que o preço mensal pode ser US 25/mês. MRU não é a mesma métrica que MAU usada por outros provedores; portanto, comparar números de usuários sem normalizar a definição pode produzir conclusões erradas. A elegibilidade de recursos como MFA, SSO/Enterprise Connections, limites e add-ons deve ser conferida na tabela vigente antes de orçamento.

Fontes: Clerk pricing update — 5 Feb 2026 e Clerk pricing.

## 14.3 Cognito + RDS — manter custo como variável por perfil

A página oficial de FAQ da AWS confirma que User Pools Lite/Essentials têm camada gratuita para os primeiros 10.000 MAU, com condições de elegibilidade; SMS é cobrado separadamente. RDS continua dependente de região, classe, armazenamento, backup, transferência e modalidade Single-AZ/Multi-AZ. Não há base para um total mensal confiável sem perfil de uso e região.

Fontes: Amazon Cognito FAQs e Amazon RDS PostgreSQL pricing.

## 14.4 Efeito na comparação e decisão

- A matriz qualitativa A/B/C permanece como avaliação preliminar; nenhuma opção ganha ou perde automaticamente por esta atualização.
- A comparação de custo deverá usar cenários equivalentes (usuários ativos/retidos, MFA/SSO, região, número de projetos/instâncias, disponibilidade, retenção, tráfego e backups), não apenas preço inicial de plano.
- Antes de recomendação financeira final, CFO/CEO devem receber TCO mensal em USD e BRL com premissas, câmbio, tributos e margem de variação explicitados.
- A recomendação arquitetural preliminar B continua sendo apenas recomendação. **A/B/C permanece NÃO DECIDIDO pelo CEO.**
- AUD9-01 e AUD9-02 continuam abertos: a seleção de autenticação/banco não comprova fencing, enforcement no destino nem DestinationContract.
## 14.5 Estado de autorização — sem alteração

Pesquisa e atualização documental: AUTORIZADAS. Seleção de fornecedor: PENDENTE. Contas, trials, projetos, bancos, credenciais, conexão, contrato, pagamento, migração, código, GitHub, Vercel, env/secrets, workflows, build, testes, endpoints, health e canary: NÃO AUTORIZADOS. Neon: PROIBIDO E EXCLUÍDO; nenhuma conexão, consulta ou teste.

