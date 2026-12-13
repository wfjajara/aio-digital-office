# Checklist rápido (por repo)

## Inspeção
- [ ] git status / sync (`ahead/behind`) / branch / remote / último commit
- [ ] alterações desde última inspeção (git log/diff)
- [ ] estrutura de pastas; arquivos temporários/duplicados/obsoletos
- [ ] docs consistentes; refs/links válidos
- [ ] conflitos/alterações não concluídas

## Auditoria (padrão AIOX)
- [ ] docs taxonomy + índice
- [ ] env baseline + .env.example alinhado (sem segredos)
- [ ] README/CHANGELOG/CONTRIBUTING/LICENSE/.editorconfig/.nvmrc
- [ ] CI workflow presente
- [ ] separação código/docs/testes/artefatos
- [ ] AIOX runtime policy registrada

## Validação
- [ ] testes/verify executados (evidência)
- [ ] nenhuma regressão funcional
- [ ] git limpo e sincronizado 0/0 após push

## Registro
- [ ] backlog atualizado (classificação + evidência)
- [ ] playbook atualizado + `python .\scripts\build_index.py` + `python .\scripts\validate.py --strict`
- [ ] relatório (quando ciclo diário)
