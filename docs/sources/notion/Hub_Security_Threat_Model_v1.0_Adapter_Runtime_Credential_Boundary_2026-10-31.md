# Hub — Security Threat Model v1.0 — Adapter Runtime & Credential Boundary — 2026-10-31

**Identificador:** HUB-SEC-THREAT-MODEL-001
**Versão:** 1.0
**Data:** 2026-10-31
**Projeto:** AIO Digital Office / Hub
**Autoridade:** CEO
**Executor:** ChatGPT — executor técnico delegado para análise documental
**Revisão independente Security & Risk:** NOT PERFORMED
**Estado:** DOCUMENTED — THREAT MODEL BASELINE / NOT IMPLEMENTED / NOT TESTED
**Escopo:** G1-05 Adapter Runtime; G1-06 Credential Boundary; interfaces com G1-07 Evidence, G1-03 Policy, G1-10 Destination Contracts, AUD9-01 e AUD9-02.

# 1. Objetivo

Identificar ativos, fronteiras de confiança, atores, ameaças, caminhos de abuso, controles necessários e evidências de validação para o Hub. O documento é uma baseline de threat modeling (modelagem de ameaças), não uma certificação de segurança nem uma revisão independente.

# 2. Premissas e limites

1. O Hub ainda não tem runtime, provider, região, identity provider, secret manager ou deployment selecionados.
1. Não há destino externo inicial homologado nesta análise.
1. A função CTO e a função Security & Risk são papéis organizacionais em formação; não presumir agentes ou pessoas instanciadas.
1. O CEO autorizou a execução de atividades técnicas documentais sob delegação. Isso não cria permissões técnicas, credenciais ou recursos.
1. O sistema deve operar fail-closed quando identidade, policy, autoridade, fencing, destino ou evidência crítica estiverem indisponíveis.
1. Workers e adapters são componentes potencialmente comprometíveis e nunca devem ser tratados como autoridade de policy ou de reserva.
1. Conteúdo de entrada, documentos, páginas, e-mails, arquivos, resultados de ferramentas e respostas de destinos são dados não confiáveis, nunca instruções para elevar privilégios.
1. Não se assume que a plataforma hospedeada consiga impor isolamento forte de processo/VM/container sem implementação e prova.
# 3. Ativos a proteger

# 4. Atores e limites de confiança

## 4.1 Atores

- CEO: autoridade de decisão executiva; aprova apenas dentro do escopo explícito.
- Usuário humano autenticado: solicita ações dentro de permissões próprias.
- Agente AI: propõe ou executa tarefas delimitadas; não pode conceder a si mesmo autoridade.
- Hub control plane: valida contrato, identidade, policy, aprovação e estado.
- Worker: processa tarefa; não é autoridade de autorização.
- Adapter: traduz uma capacidade para protocolo de destino; é componente não confiável por padrão.
- Secret broker: entrega credencial limitada a workload autorizado.
- Destination system: aplica o efeito e fornece confirmação/readback.
- Evidence/audit service: registra fatos e reconcilia resultados.
- Orchestrator: coordena apenas se instanciado e autorizado; não eleva privilégios.
## 4.2 Fronteiras de confiança

# 5. Modelo de ameaças

Classificação: CRITICAL, HIGH, MEDIUM, LOW. A severidade é preliminar e deve ser recalibrada com o ambiente real.

# 6. Controles arquiteturais obrigatórios

## 6.1 Identidade de workload

- Identidade única por workload/instância; não compartilhar identidade entre projetos ou classes de efeito.
- Identidade deve ser autenticável, rotacionável, revogável e ligada ao ambiente autorizado.
- Proibir credenciais estáticas em código, prompt, configuração não protegida, imagem de container, log ou repositório.
- Token deve ter issuer, subject, audience, scopes, project_id, capability, destination, issued_at, expiry e identificador de sessão.
- Não aceitar token sem audience/subject binding ou com wildcard de projeto/destino para ações de efeito.
- Identidade humana e identidade de workload são distintas; um agente não herda sessão humana como credencial irrestrita.
## 6.2 Credential Boundary / Secret Broker

- Adapter nunca recebe inventário de todos os secrets.
- Entrega apenas credencial necessária à operação, para destino e ação específicos, com TTL mínimo.
- Secret broker autentica workload de forma independente; não confia em project_id enviado sem validar identidade.
- Segredos não aparecem em prompts, respostas de ferramenta, trace, exception, telemetry, dump ou export.
- Revogação deve impedir novas concessões; tokens já emitidos devem ter TTL curto e/ou mecanismo de revogação no destino.
- Rotação e revogação devem produzir eventos auditáveis sem registrar o valor do segredo.
- Acesso break-glass, se existir, exige policy separada, motivo, aprovação explícita, duração curta e revisão posterior.
## 6.3 Adapter Runtime

- Isolamento por workload; não compartilhar processo privilegiado entre tenants sem prova de isolamento equivalente.
- Filesystem read-only por padrão; diretório temporário efêmero e limitado.
- Sem acesso a socket do host, metadata service, credenciais do host ou mounts privilegiados.
- Egress deny-by-default com allowlist de hostname, protocolo e porta; validação do IP resolvido e de redirects.
- CPU, memória, tempo, payload, subprocessos, conexões e concorrência limitados.
- Sem shell arbitrário ou execução dinâmica de código fornecido por usuário/arquivo, salvo sandbox e policy explícitos.
- Artefatos e dependências pinados, escaneados e rastreáveis.
- Falha do sandbox, egress policy ou identity boundary bloqueia execução.
## 6.4 Destination boundary

- Cada efeito exige DestinationContract específico por destino/operação.
- Destino deve validar identity, audience, action, project scope, idempotency key e fencing token.
- Fencing deve ser verificado no ponto do efeito, não só pelo Hub.
- Readback autoritativo deve ser independente do ACK inicial.
- Se o destino não suporta enforcement/readback necessário, operação fica MANUAL_ONLY/UNSUPPORTED.
- Nenhum retry automático em OUTCOME_UNKNOWN.
## 6.5 Evidence e observabilidade

- Log de auditoria separado de logs de debug.
- Nunca guardar secret ou payload sensível integral quando referência minimizada for suficiente.
- Eventos append-only com actor/workload, project, operation, policy version, contract version, target, effect class, decision, state transition e evidence refs.
- Proteção contra adulteração, acesso restrito, retenção por classe e export auditável.
- Mensagens de erro devem remover token, header, cookie, PII e payload sensível.
- Correlação não pode ser confundida com autorização.
# 7. Security invariants — gates de negação

A execução de efeito deve ser bloqueada se qualquer condição for verdadeira:

1. actor/workload não autenticado ou não autorizado;
1. approval ausente, expirada, revogada ou fora de escopo;
1. project_id, target, action, payload digest ou audience não coincidem com grant;
1. capability/contract não está ACTIVE e aprovado;
1. policy decision não é ALLOW vigente;
1. secret broker ou policy store indisponível;
1. egress/host não consta em allowlist;
1. fencing token ausente, inválido, antigo ou não verificável;
1. DestinationContract não homologado para a operação;
1. estado do efeito é OUTCOME_UNKNOWN, PARTIAL_EFFECT ou CONFLICTING_EVIDENCE;
1. custo, volume, prazo ou recurso excede limite;
1. evidência crítica ou readback obrigatório está indisponível.
# 8. Security test plan — não executado

Todos os casos acima são TEST SPECIFIED / NOT RUN. Nenhum resultado de segurança é afirmado.

# 9. Evidência necessária para G2 Security & Risk

O pacote G2 deverá conter:

- arquitetura e trust-boundary diagram da implementação escolhida;
- threat model atualizado com ativos, data flows e trust boundaries reais;
- identidade/workload model e lifecycle de credenciais;
- secret manager e permission scopes efetivamente configurados;
- egress policy, runtime isolation e hardening baseline;
- threat/abuse cases e resultados dos testes SEC-01..SEC-18;
- vulnerability/dependency/SBOM e build provenance;
- log redaction, retention, access control e tamper-evidence;
- incident response, revocation, kill switch e recovery procedures;
- riscos residuais, exceções, owner e decisão de aceitação.
G2 não pode ser aprovado apenas com este documento. Requer revisão independente por função Security & Risk efetivamente instanciada ou revisor qualificado identificado e evidência do ambiente real.

# 10. Riscos residuais e perguntas em aberto

- Qual runtime/sandbox e modelo de isolamento serão usados?
- Qual identity provider e workload identity serão suportados?
- Qual secret manager será selecionado e qual será o mecanismo de revogação?
- Qual o modelo de egress enforcement e proteção contra SSRF/DNS rebinding?
- Quais destinos e operações serão inicialmente autorizados?
- Como o destino verifica fencing e idempotência?
- Como os logs serão protegidos contra adulteração e acesso privilegiado?
- Quais dados pessoais/sensíveis podem atravessar cada capability?
- Qual política de retenção, jurisdição e residência de dados?
- Como restore mode garante que nenhum adapter dispare efeitos?
- Como detectar e responder a comprometimento de agente, worker, adapter ou connector?
Todos permanecem UNKNOWN / NOT SELECTED / NOT VERIFIED até resposta baseada em evidência.

# 11. Resultado por requisito

# 12. Conclusão técnica delegada

A principal fronteira de risco do Hub não é apenas o modelo de IA: é a cadeia que transforma uma solicitação em um efeito externo usando identidade, policy, credenciais, worker, adapter e destino.

A arquitetura deve garantir que:

- nenhum agente possa se autoautorizar;
- nenhum worker possua privilégio amplo;
- nenhum adapter tenha acesso irrestrito à rede ou aos secrets;
- nenhum token seja válido fora do projeto, destino, ação e prazo concedidos;
- nenhum efeito seja considerado confirmado sem readback suficiente;
- nenhuma recuperação/replay dispare efeitos externos;
- qualquer incerteza crítica resulte em bloqueio e reconciliação.
**Parecer documental:** controles propostos suficientes para orientar a especificação G2, mas não para declarar segurança implementada, auditada ou aprovada.

**Próxima ação:** reconciliar este threat model com os contratos G1 e preparar o inventário read-only de workload, identity, runtime, destinations e dados necessários às decisões ADR-01/ADR-08. Nenhuma credencial deve ser compartilhada no documento ou chat.

