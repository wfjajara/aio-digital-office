# ADR-0005 — Modelo free padronizado em tudo: openrouter/openrouter/free

**Status:** PROPOSTO
**Autor:** Sistema
**Data:** 2026-12-23

## Contexto
O sistema atualmente usa `free-llm/auto:smart` como modelo padrão, mas está enfrentando:
- Esgotamento de quota do free-llm router (conforme RELATORIO-AUDITORIA-CANAL-G0)
- Fallback para execução local (dispatch-claim.mjs) causando roteamento incorreto
- Falhas em specs sem `execution_target` explícito

## Decisão
Padronizar em **`openrouter/openrouter/free`** em toda a ponte:
- Já é o modelo usado em agentes operacionais e backups
- Sem custo adicional (quota compartilhada do openrouter)
- Documentado como padrão em múltiplos locais

## Evidências
- `gpt-openbot-bridge/opencode.json` backup usa `openrouter/openrouter/free`
- `agents/specs/fase2-especializar-atribuir-agentes-open6.json` especifica modelo
- `RELATORIO-AUDITORIA-CANAL-G0` mostra quota esgotada do free-llm
- ADR existente já documenta `openrouter/openrouter/free` como padrão

## Implementação
1. Atualizar `opencode.json` do gpt-openbot-bridge para `openrouter/openrouter/free`
2. Atualizar `config/opencode.json` do auto-fallback para `openrouter/openrouter/free`
3. Remover referências a `free-llm/auto:smart` das configurações
4. Garantir que todas as specs tenham `execution_target` explícito

## Riscos Mitigados
- Roteamento incorreto entre canal 1 e canal 2 resolvido
- Fallback local eliminado
- Consistência de modelo em toda a ponte

## Próximos Passos
- Aplicar mudança
- Testar fluxo completo de spec
- Atualizar documentação
- Monitorar quota do openrouter

---

*Este ADR substitui a configuração atual de modelo free-llm após análise de falhas de roteamento e esgotamento de quota.*