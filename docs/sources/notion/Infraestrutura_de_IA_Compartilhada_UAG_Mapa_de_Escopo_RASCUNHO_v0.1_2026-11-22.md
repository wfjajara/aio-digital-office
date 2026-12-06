# Infraestrutura de IA Compartilhada (UAG) — Mapa de Escopo — RASCUNHO v0.1 — 2026-11-22

> **Estado:** DOCUMENTADO — rascunho v0.2 para revisão do CEO. Não aprovado, não implementado, não testado.
**Base:** decisão transversal de 2026-11-20 (ARQ-001) e AIO-DBE v0.3.0 (baseline documental de 2026-11-16).
**Escopo:** documental. Nenhuma API, credencial, provedor pago, hospedagem ou contrato é criado ou ativado.

## 1. Princípio aprovado

Um núcleo compartilhado em vez de três stacks de IA duplicadas, com configurações, políticas, dados, memória, credenciais, permissões e contextos isolados por produto, cliente, projeto e fluxo. Infraestrutura comum **não** significa compartilhamento indiscriminado de dados.

## 2. Produtos atendidos

- **Produto A — Business Plan Generator:** BYOAI, IA da plataforma e modo híbrido.
- **Produto C — AIO Digital Office:** reutiliza a infraestrutura comum, respeitando os 14 módulos.
- **Produto B — AI Venture Ecosystem (nome provisório):** futuro. Sem autorização para construção técnica.
## 3. Modos de uso (conceituais)

1. **BYOAI:** o cliente conecta credenciais por mecanismo suportado. Assinatura de aplicativo de consumo não implica acesso à API nem uso gratuito.
1. **Product AI:** a plataforma disponibiliza modelos e assume o custo de inferência, sujeito a limites e decisão comercial futura.
1. **Hybrid AI:** combinação selecionável, com roteamento, atribuição de uso e custo transparentes.
## 4. Mapa: compartilhado e específico

**Compartilhado (núcleo):** adaptadores de provedores e modelos; conexão e gestão de credenciais; catálogo e roteamento de modelos; interfaces de orquestração; medição de uso e custo; políticas; avaliação de qualidade; fallback; observabilidade.

**Específico de cada produto:** experiência; domínio; agentes; conhecimento; workflows; regras de negócio.

**Isolamento obrigatório:** dados, memória, prompts, arquivos, credenciais e logs por produto, cliente e projeto.

## 5. Requisitos arquiteturais mandatórios

- Independência de fornecedor.
- Segredos tratados no servidor, nunca expostos no navegador.
- Isolamento de dados e logs; transparência sobre provedores e uso de dados.
- Minimização e retenção.
- Atribuição de custos, limites e fallback.
- Trilhas de auditoria, menor privilégio e gates humanos.
- **Dados privados de um cliente não podem ser usados para aprendizagem transversal apenas pelo uso da plataforma.**
## 6. Requisitos herdados da AIO-DBE v0.3.0

- Uso de modelo, fornecedor, ferramenta ou serviço pago exige aprovação específica e avaliação de custo e termos.
- Mudança de modelo ou provedor passa por controle de mudanças e reavaliação.
- Dependência sem avaliação mínima ou sem alternativa de contingência permanece bloqueada para uso crítico.
- Inventário por modelo ou agente: finalidade, owner, provedor, versão, dados permitidos, ferramentas, riscos, supervisão, critérios de suspensão e plano de substituição.
- Em incerteza material ou falha de controle: HOLD ou NO-GO.
## 7. Decisões em aberto

- Nome e contratos da camada de gateway (UAG é provisório).
- Fornecedores e modelos: não definidos.
- Modelo de custos e responsabilidade por produto.
- Ordem de evolução incremental e primeiro corte.
- Entrada do Produto B.
## 8. Critérios de aceite do mapa

- Cobre os três produtos, sem duplicar stacks.
- Cada item marcado como compartilhado ou específico, com fronteira de isolamento descrita.
- Decisões do CEO listadas com opções e riscos.
## 9. Limites

Aprovação documental não autoriza APIs, coleta de credenciais, provedores pagos, gastos, contratações, integrações externas, hospedagem, GPU, treinamento, deploy ou operação autônoma. Estados: IMPLEMENTADO — não; TESTADO — não; VERIFICADO — pendente de readback; SYNCED — não.

## Decisão do CEO — primeiro corte — 2026-11-22

**Aprovado:** primeiro corte documental da UAG com as seguintes decisões de escopo.

- **Nome provisório:** UAG (Universal AI Gateway). Não é nome final.
- **Modelo de custos:** apenas proposta documental. Nenhum fornecedor pago é contratado ou escolhido.
- **Ordem de evolução:** primeiro o núcleo documental, depois a avaliação de fornecedores, depois qualquer piloto, cada um com autorização própria.
- **Modo de uso inicial:** Product AI e BYOAI como direção documental. Hybrid AI fica para etapa posterior.
**Limites:** aprovação documental. Não autoriza APIs, credenciais, provedores pagos, contratos, gastos, integrações, hospedagem ou produção. Para qualquer fornecedor ou modelo pago, a AIO-DBE exige aprovação específica e avaliação de custo e termos.

**Estados:** APPROVED — primeiro corte documental; IMPLEMENTED — não; TESTED — não; VERIFIED — readback pendente; SYNCED — não.

