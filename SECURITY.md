# Politica de Seguranca

## Contexto: repositorio publico (decisao do CEO, 2026-12-13)

Este repositorio e **publico por decisao explicita do CEO**, para usufruir dos recursos gratuitos do GitHub Actions. Consequencia direta: **tudo que for commitado e publico para sempre** (inclusive historico Git). A defesa e preventiva: segredo nunca entra no repositorio; se entrar, e exposicao publica permanente ate rotacao.

## O que NUNCA pode ficar exposto (nunca commitar)

- Tokens e chaves: Notion (`secret_...`), GitHub (`ghp_...`, `github_pat_...`), Dropbox (app secret/refresh token), Box JWT config completa, Google service account JSON / chaves privadas, senhas, API keys.
- Arquivos: `.env` (qualquer variante), `*.pem`, `*.key`, `*.p12`/`*.pfx`, JSON de credenciais/service account (ver `.gitignore`).
- JWTs, cookies de sessao, URLs com credenciais embutidas, dumps de banco, dados pessoais realistas.
- Segredos de Actions pertencem somente a GitHub Secrets (Settings > Secrets and variables > Actions) — nunca ao codigo, config, issues ou logs.

## Defesas ativas

- **GitHub Secret Scanning + Push Protection: habilitados** (2026-12-13) — bloqueia push com segredo de provider reconhecido e alerta vazamentos. Limitacao conhecida: padroes nao-provider e validity checks nao puderam ser habilitados na conta (retornam `disabled`); por isso existe o guard local abaixo.
- **Guard local/CI:** `scripts/verify.ps1` e o workflow `test-sync.yml` falham se um padrao de alta confianca de credencial (token GitHub/Notion, chave AWS, chave privada) aparecer em arquivo rastreado.
- **Actions pinadas por SHA** (checkout/setup-python) e **permissoes minimas**: `contents: read` por padrao; escrita somente no job de sync documental.
- **Dependabot security updates habilitado**; alertas em `Security > Dependabot`. Superficie principal hoje: vendor `.aiox-core/scripts/diagnostics/health-dashboard` (congelado por politica da frota; triagem exige aprovacao do CEO).
- **`.env.example`** contem apenas nomes de variaveis com valores vazios.

## Superficie de atencao permanente

- `docs/sources/` recebe snapshots sincronizados de Notion/Dropbox/Box/Google Drive **commitados no repo publico**. Antes de habilitar Box/Google, revisar o que os snapshots podem conter (documentos internos, nomes, e-mails). Segredos estruturados sao barrados pelo scanning/push protection; conteudo sensivel nao-estruturado depende de revisao humana.
- Historico: arquivos `.env`/`*.pem`/`*.key` **nunca** foram commitados (auditado em 2026-12-13, `git log --all`). Se um segredo ja vazou, o unico saneamento e **rotacionar/revogar** — remover do historico nao desfaz a exposicao publica.

## Reportando uma vulnerabilidade

Como o repositorio e publico, **nao abra uma issue publica com detalhes exploraveis**. Contate o mantenedor pelo perfil no GitHub (<https://github.com/wfjajara>) com descricao, passos para reproduzir (sem segredos reais — use valores ficticios) e, se houver, logs ou provas de conceito. Se a questao envolver um segredo vazado, rotacione-o antes de qualquer outro passo.

## Versoes suportadas

| Versao | Suporte |
|---|---|
| branch padrao (HEAD) | Sim - correcoes de seguranca |
| releases antigas | Nao |

## Escopo de interesse

- exposicao de segredos em codigo/workflows/artefatos/snapshots sincronizados;
- abuso de tokens de Actions;
- bypass de autenticacao/autorizacao ou execucao remota de codigo via entradas nao confiaveis.
