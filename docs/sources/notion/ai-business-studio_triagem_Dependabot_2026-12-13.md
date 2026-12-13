# ai-business-studio — triagem Dependabot 2026-12-13

Autorizacao CEO: "Executar" (triagem uma a uma com teste por branch, proposta na Fase 1).

## Mergeados (6) — teste executado antes do merge

- #1 actions/checkout 4→7 e #2 actions/setup-node 4→7 (ci.yml; inputs inalterados)
- #5 tar 7.5.24→8.1.6 em /.aiox-core — npm ci OK + smoke funcional create/list nos padroes reais do backup-manager (TAR_SMOKE_OK)
- #4 globals 16.5→17.15 (health-dashboard) — lint OK
- #9 @eslint/js 9.39.4→10.0.1 (health-dashboard) — lint OK
- #6 react-router-dom 6.30→7.18.7 (health-dashboard) — npm ci + build OK; APIs usadas (Routes/Route/useNavigate/useParams/Link/BrowserRouter) compativeis com v7
## Fechados com evidencia (4) — comentario em cada PR, branch deletada

- #10 @vitejs/plugin-react 6.3.1: npm ci ERESOLVE (exige peer vite ^8; health esta em vite ^7) — requer bump pareado futuro
- #7 react-dom 19.3.1: npm ci ERESOLVE (exige peer react ^19; health em react ^18) — requer bump pareado
- #8 execa 10.2.1: quebra padrao vendor — require('execa') vira namespace; codigo vendor chama execa(...) → TypeError testado. Aguarda sync AIOX
- #3 inquirer 15.0.0: quebra padrao vendor — require retorna {__esModule, createPromptModule, default}; inquirer.prompt undefined (testado); elicitation.js usa .prompt. Aguarda sync AIOX
## Pos-merge medido (main)

- npm run verify (app): exit 0 — 9 testes reais + build
- health-dashboard combinado: npm ci 0, lint 0, build 0
- .aiox-core: npm ci 0 + tar smoke OK
- Auditoria: raiz 0/160 limpa; health-dashboard 11 (era 14; 1 critical dev restante na cadeia vite 7, depende do bump pareado do #10); .aiox-core 2 moderate (era 3)
- Zero PRs abertos restantes; branches dependabot locais/remotas limpas
- Registro no backlog do repo: commit 794c297 (docs). Merges #1/#2/#5/#4/#9/#6 via GitHub.
Nota: CI remota segue sem runs observadas (billing account-wide) — merges validados localmente por branch + pos-merge, nao por CI.

