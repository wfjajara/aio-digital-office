# ai-business-studio — manutenção 2026-12-12

Repo: wfjajara/ai-business-studio (privado). Clone fresco + raio-x multi-lente (estrutura/docs, git/CI/deps, codigo/arquitetura). Tag de preservacao preservation/ai-business-studio-2026-12-12 @ 1f704d4 pushada antes da onda.

## Produto real

Scaffold local CRUD de Workspaces: Fastify loopback :3001 + node:sqlite + React/Vite :5173. Zero IA/auth/env vars no codigo proprio. 1.470 de 1.488 arquivos sao vendor AIOX 5.4.1.

## Achados-chave

- CRITICA epistemica: npm test e tautologia (expect(true)); gates reais eram scripts PS manuais (um com UUID do autor, outro mutando o DB dev).
- ALTA: entrypoints mortos na raiz (App.tsx com mojibake double-encoded em bytes), Node nao pinado contra node:sqlite, build nao servido (dist orfao), server intestavel por construcao, .env.example vendor com 18 chaves e 0 consumidas, bootstrap perigoso se reexecutado (raiz hardcoded, sobrescreve manifesto, install sem pin).
- Git/CI: sem CRITICA de seguranca; audit raiz 0/160; health-dashboard 14 e .aiox-core 3 (vendor, triagem pendente); zero CI historico; protection/scanning desabilitados no plano; .gitignore com furos de credenciais.
## Decisao da equipe

Opcao 1 delimitada: congelar features, endurecer o shell. Fases: 0 quarentena (esta onda), 1 seam + testes reais, 2 portao de decisao/PRD. Opcoes 2 (congelar ja) e 3 (consolidar) rejeitadas agora.

## Aplicado (commit 40bc5db, pushado 0/0)

- Removidos mortos da raiz; branch master removida (100% ancestral; SHA 3c2a40122a699cf8b98c1e282d2c54afbdd31155 preservado).
- Banners de quarentena nos 3 scripts historicos; Node pinado (.nvmrc 24 + engines do lockfile); README honesto (app vivo, CRUD, piso de Node, build nao servido).
- BOM removido dos 7 proprios; .editorconfig/.gitattributes; estrutura P0/P1 (docs/operations, relatorio formal, CHANGELOG, LICENSE, SECURITY, CONTRIBUTING, CODEOWNERS); ci.yml e dependabot.yml; scripts typecheck/verify; .gitignore de credenciais; flags Windows no core-config.
- Gate local executado: npm run verify exit 0 (test placeholder + build OK); smoke API health/POST/GET OK na auditoria. CI remota sem runs observadas — nao afirmada.
## Pendente (backlog do repo)

Fase 1 testes reais; Fase 2 portao PRD; decisoes CEO D1 produto, D2 plano/signing, D3 LICENSA, D5 poda .env.example, D6 bootstrap, D8 footprint vendor. Triagem dependabot vendor via PRs.

Rotina diaria registrada no aio-setup-playbook (commit 4259f09, 18 entries, validate --strict OK).

