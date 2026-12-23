# Decisão P5: Destino dos 2.368 Snapshots + 25 .candidates Pré-Gate

## Contexto
- Existem **2.368 snapshots históricos** em `docs/sources/` (muitos sem SHA-256)
- Existem **25 arquivos `.candidates`** pré-gate (já públicos, aguardando aprovação)
- DO-5 implementou `prune_stale_files` (remover arquivos ausentes em execuções futuras)
- P5 é a decisão final sobre **o que fazer com o histórico existente**

## Opções e Implicações

### Opção A: Manter tudo onde está (Status Quo)
- **Vantagens**: Sem trabalho adicional, histórico preservado
- **Desvantagens**: Repositório maior, arquivos sem SHA-256 não serão publicados, confusão entre arquivos ativos e obsoletos
- **Custo**: Armazenamento ~2.4GB, manutenção contínua

### Opção B: Arquivar histórico em `docs/archive/`
- **Vantagens**: `docs/sources/` fica apenas com arquivos ativos, histórico organizado
- **Desvantagens**: Requer mover 2.368 arquivos, atualizar links em ADRs e READMEs, reescrita de histórico (irreversível)
- **Custo**: Operação única, ~1-2 horas de trabalho

### Opção C: Excluir arquivos sem SHA-256, manter apenas `.candidates` válidos
- **Vantagens**: `docs/sources/` fica limpo, apenas arquivos verificáveis
- **Desvantagens**: Perda de histórico, precisa documentar o que foi perdido
- **Custo**: Identificar e excluir ~2.300 arquivos, documentar perdas

## Recomendação (WFJA)

**Recomendo Opção B: Arquivar em `docs/archive/`**

### Razões:
1. **Segurança e Conformidade**: Histórico completo preservado para auditoria
2. **Limpeza Operacional**: `docs/sources/` fica apenas com arquivos ativos para sync
3. **Precedente**: Já arquivamos `docs/audit/` → `docs/reports/` (DO-6 concluído)
4. **Custo-Benefício**: 1-2 horas de trabalho vs manutenção contínua de 2.4GB

### Plano de Ação:
1. Criar `docs/archive/` e mover todos os arquivos de `docs/sources/` para lá
2. Atualizar `config/document-sync.yaml`: `output_root: "docs/sources"` continua inalterado (apenas arquivos novos)
3. Atualizar ADRs e READMEs para apontar para novos caminhos
4. Adicionar script de limpeza periódica (já implementado em `prune_stale_files`)
5. Documentar a mudança em `docs/operations/P5-decisao-destino-snapshots.md`

## Próximos Passos
- [ ] CEO aprova Opção B
- [ ] Criar PR para implementar a migração
- [ ] Executar `verify.ps1` após migração
- [ ] Atualizar workflow para manter `docs/sources/` limpo

---

*Documentado em 2026-12-23 por WFJA*
