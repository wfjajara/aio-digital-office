# Escopo de Integração — Box.com (AIO Digital Office)

**Identificador:** AIO-BOX-INTEGRATION-001  
**Versão:** 0.1  
**Status:** Escopo aprovado pelo CEO (apenas escopo, sem implementação)  
**Data:** 2026-12-06  
**Decisão do CEO:** Aprovado (escopo)  
**Implementação autorizada:** Não (aguarda Gate G3)

---

## 1. Propósito

Conectar o ecossistema AIO Digital Office ao Box.com (armazenamento de arquivos em nuvem) como destino de arquivos, permitindo operações de leitura, gravação, listagem e gestão de conteúdo a partir dos módulos aprovados.

Este documento define apenas o **escopo lógico da integração**. Não autoriza instalação, credenciais, código, deploy ou qualquer operação externa.

---

## 2. Sistema externo

| Campo | Valor |
|-------|-------|
| Sistema | Box.com |
| Tipo | Armazenamento de arquivos / content management na nuvem |
| Classe de contrato | Integration contract (sistema externo/legado) |
| Endpoint de referência | api.box.com (não verificado neste checkout) |
| Autenticação esperada | OAuth 2.0 / Token de acesso (não configurado) |

---

## 3. Módulos e consumidores envolvidos

| Módulo / Capacidade | Papel na integração | Status do módulo |
|---------------------|---------------------|------------------|
| M01 (Hub — Command & Orchestration) | Orquestrador de requisições de arquivo | Mandato CEO-aprovado; implementação não autorizada |
| M08 (Integration & Tool Center) | Candidato a dono da integração externa | Identity aprovada; dono e contrato pendentes |
| Unified portal | Consumidor da navegação/ação de arquivo | Escopo estabelecido; implementação não autorizada |

Não há módulo com dono funcional aprovado para esta integração. O dono deve ser definido no item 4 (donos funcionais) antes que a integração avance.

---

## 4. Operações no escopo

| Operação | Descrição | Sentido de dados |
|----------|-----------|------------------|
| Listar pastas e arquivos | Consultar estrutura de conteúdo do Box | Box → AIO |
| Baixar arquivo | Obter conteúdo de um arquivo do Box | Box → AIO |
| Enviar arquivo | Carregar arquivo do AIO para o Box | AIO → Box |
| Criar pasta | Criar nova pasta no Box | AIO → Box |
| Obter metadados | Ler metadados de arquivo/pasta | Box → AIO |
| Excluir arquivo/pasta | Remover item no Box | AIO → Box |

---

## 5. Exclusões explícitas

O escopo **não** inclui:

- Sincronização bidirecional automática ou contínua
- Replicação de todo o acervo do Box para o AIO ou vice-versa
- Acesso a contas de terceiros fora da organização aprovada
- Uso da API do Box para finalidades não relacionadas ao AIO Digital Office
- Armazenamento de credenciais do Box em código-fonte ou repositório público
- Qualquer deploy ou operação em produção antes do Gate G3

---

## 6. Dados trocados

| Categoria | Exemplo | Sensibilidade (provisória) |
|-----------|---------|---------------------------|
| Nomes de arquivos e pastas | `contrato_2026.pdf`, `relatorios/` | Baixa a média |
| Metadados | Tamanho, data de modificação, ID do item | Baixa |
| Conteúdo de arquivo | Bytes do arquivo enviado/baixado | Pendente classificação |
| IDs de usuário/colaborador | IDs do Box associados a ações | Média (dados pessoais potenciais) |

A classificação final de sensibilidade e retenção deve ser definida no item 7 (dados, segurança e privacidade).

---

## 7. Modelo de autorização

- Toda operação requer um token de acesso válido do Box com escopo mínimo necessário.
- Acesso cruzado entre módulos requer contrato aprovado (regra do contrato de módulo).
- Nenhum módulo acessa o Box sem registro explícito de autorização e auditoria.

---

## 8. Segurança e privacidade (pendentes)

| Item | Status |
|------|--------|
| Autenticação | Pendente |
| Autorização / least-privilege | Pendente |
| Manuseio de segredos | Pendente |
| Criptografia em trânsito | Pendente |
| Criptografia em repouso | Pendente (responsabilidade do Box.com) |
| Auditoria de log | Pendente |
| Cenários de ameaça | Pendente |
| Dados pessoais | Pendente |
| Base legal / contratual | Pendente |
| Retenção e exclusão | Pendente |
| Transferência transfronteiriça | Pendente |

O item 7 do pacote de aprovação (dados, segurança e privacidade) deve ser aprovado antes que esta integração possa avançar.

---

## 9. Confiabilidade (provisório)

| Item | Valor provisório |
|------|------------------|
| Semântica de entrega | Best-effort; confirmação por resposta da API do Box |
| Idempotência | A definir por operação |
| Retentativa | A definir |
| Tratamento de erro | A definir |
| Readback | Obrigatório após escrita (regra comum do AIO Hub) |

---

## 10. Gate e autorização

| Condição | Status |
|----------|--------|
| Item 4 — Donos funcionais definidos | Pendente |
| Item 5 — Repositório mapeado | Pendente |
| Item 6 — Contrato de integração aprovado | **Este documento (pendente)** |
| Item 7 — Segurança e privacidade aprovadas | Pendente |
| Item 8 — Gate G3 liberado | Pendente |
| Implementação autorizada | Não autorizada |

**Nenhuma instalação, credencial, código ou deploy será feito sem a aprovação do Gate G3.**

---

## 11. Decisão requerida do CEO

| Pergunta | Decisão |
|----------|---------|
| Aprovar o escopo de integração Box.com acima (apenas escopo, sem implementação)? | ✅ Aprovado pelo CEO |

---

## Traceabilidade

- Fonte: `docs/governance/ceo-approval-pack.md` (item 6 — contratos de integração)
- Fonte: `docs/governance/source-reconciliation.md`
- Fonte: `docs/contracts/contract-record-template.md`
- Fonte: `docs/governance/security-privacy-review.md`
- Relacionado: `docs/contracts/README.md` (catálogo de contratos)

---

### Após sua decisão

1. Se aprovado: adiciono este escopo ao catálogo de contratos (`docs/contracts/README.md`) como candidato.
2. Se rejeitado: arquivo como rejeitado e não prosseguirei com Box.
3. Se pendente: permanece sem decisão até novo retorno.

A execução técnica só ocorre após aprovação de todos os itens 4–8 e liberação do Gate G3.