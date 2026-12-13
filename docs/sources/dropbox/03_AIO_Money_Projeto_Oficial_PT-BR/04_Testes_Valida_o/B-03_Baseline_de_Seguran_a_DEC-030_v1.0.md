# B-03 — Baseline de Segurança DEC-030

## Controle do documento

- Projeto: AIO Money
- Artefato: B-03 — Supabase Auth + RLS
- Versão: 1.0
- Data-base: 5 de setembro de 2026
- Classificação do Gate: **HOLD_BLOCKER_OPEN**
- Teste com usuários: **NÃO AUTORIZADO**
- Paridade EN: criada simultaneamente

## Resultado executivo

O núcleo PWA v1.1 foi convertido de local-first para um fluxo fechado por autenticação. Foram implementados Supabase Auth, persistência autenticada, propriedade obrigatória por linha, RLS com negação por padrão, autorização por objeto, auditoria gerada no servidor e importações em quarentena com limites e deduplicação.

O baseline local executável passou integralmente: Golden Dataset 28/28, estrutura PWA, análise estática DEC-030 e 16 ataques adversariais no modelo de políticas, todos bloqueados ou isolados, com zero vazamento observado no modelo.

Isso **não encerra o B-03**. Não havia projeto Supabase configurado, CLI, Postgres local ou credenciais de banco disponíveis. Portanto, o teste pgTAP e o ataque cruzado com duas sessões reais não puderam ser executados. A evidência final de “zero acesso cruzado” no banco continua pendente.

## Controles DEC-030

| Controle | Implementação | Evidência obtida | Estado |
|---|---|---|---|
| 1. Isolamento de usuário | `owner_id`, RLS e `FORCE RLS` em sete tabelas | Análise estática + modelo A/B | Parcial — banco real pendente |
| 2. Autorização por objeto | Policies SELECT/INSERT/UPDATE/DELETE e FKs compostas por proprietário | Tentativas de ler, alterar e excluir objeto alheio bloqueadas no modelo | Parcial — API real pendente |
| 3. Proteção de importação | Lote em `QUARANTINED`, hash SHA-256 e linhas segregadas | Regras e ataque de injeção cruzada materializados | Parcial — execução real pendente |
| 4. Limites de recursos | 10.000 linhas, 5 MiB por lote e 32 KiB por payload | Constraints verificadas estaticamente | Implementado em código |
| 5. Trilha de auditoria | Trigger `SECURITY DEFINER`, `search_path` fixo, leitura própria e sem mutação cliente | Forjar/alterar/excluir auditoria bloqueado no modelo | Parcial — trigger real pendente |
| 6. Proteção de credenciais | Somente chave publicável no runtime; service role rejeitada; CSP sem scripts externos | Varredura do bundle: zero credenciais | Implementado em código |
| 7. Teste de acesso cruzado | Suite pgTAP com dois usuários e 23 asserções + modelo adversarial | Modelo: 16/16 bloqueados, 0 vazamentos; pgTAP não executado | **Bloqueador aberto** |
| 8. Recuperação e integridade | Migração transacional, constraints, FKs, timestamps e deduplicação | Testes funcionais locais; restore não executado | **Bloqueador aberto** |

## Artefatos materializados

- `supabase/migrations/202609050001_financial_core_rls.sql`
- `supabase/tests/database/rls_isolation_test.sql`
- `dist/supabase-client.mjs`
- `dist/runtime-config.mjs`
- `tests/dec030-static.test.mjs`
- `tests/rls-adversarial-model.test.mjs`
- `evidence/dec030-baseline-results.json`

## Evidência executada

- `PASS` — Golden Dataset: 28/28; sete mercados; cinco moedas.
- `PASS` — PWA: 11 arquivos obrigatórios; nove elementos críticos; cache offline completo.
- `PASS_STATIC_DEC030` — sete tabelas RLS; cinco conjuntos de políticas; zero segredo encontrado.
- `PASS_POLICY_MODEL` — 16 ataques; 16 bloqueados/isolados; zero acesso cruzado no modelo.
- `NOT_EXECUTED` — pgTAP no Supabase real.
- `NOT_EXECUTED` — duas sessões autenticadas reais via API.
- `NOT_EXECUTED` — restauração/recuperação do banco.

## Condições obrigatórias para reabrir o Gate

1. Conectar um projeto Supabase de homologação.
2. Aplicar a migração B-03 e confirmar sete tabelas com RLS ativo e forçado.
3. Executar as 23 asserções pgTAP sem falhas.
4. Criar dois usuários descartáveis A/B e repetir leitura, inserção com proprietário forjado, atualização, exclusão, importação e auditoria cruzadas.
5. Registrar **zero linhas vazadas e zero mutações cruzadas** no banco e na API.
6. Restringir o `connect-src` ao host exato do projeto.
7. Executar e documentar ao menos um teste de recuperação/integridade.
8. Somente então alterar o estado para `READY_FOR_VALIDATION` ou `READY_WITH_CONDITIONS`.

## Decisão

O B-03 está **implementado em código e reproduzível**, mas **não aprovado operacionalmente**. O núcleo deve permanecer indisponível para usuários de teste até a prova real de isolamento e recuperação.
