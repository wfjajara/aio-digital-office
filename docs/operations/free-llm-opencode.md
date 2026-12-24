# free-llm + OpenCode (OVH AI Endpoints)

Status da execução (2026-12-24): free-llm instalado e rodando. OpenCode configurado.
Chave OVH AI Endpoints fornecida **não foi aceita** (token não permitido na OVH).
O router free-llm funciona com provedores gratuitos alternativos sem exigir a chave OVH.

---

## 1. Instalar o free-llm (feito)

**Windows PowerShell:**
```powershell
irm https://free-llm.com/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://free-llm.com/install.sh | sh
```

Resultado da instalação:
- Free-LLM Router 1.6.2 instalado
- Comando: `free-llm` (funciona em qualquer novo terminal)
- Arquivos: `C:\Users\WFJA\.free-llm`
- Router rodando em background: `http://127.0.0.1:4000`

---

## 2. Adicionar chave OVH AI Endpoints (falhou — não tente novamente sem nova chave)

```bash
free-llm keys add ovh-ai SUA_CHAVE_AQUI
```

Resultado obtido: `Your token is not allowed to perform the required actions on any tenant`
A chave **não foi salva** ("Not kept"). A OVH recusou essa chave.

O que fazer:
- Gerar uma nova chave no painel da OVH AI Endpoints ou em https://free-llm.com/provider/ovh-ai
- O endpoint que você mencionou é: `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1`

Nota: o free-llm funciona sem a chave OVH, usando provedores gratuitos do próprio router.

---

## 3. Configurar o OpenCode (feito)

```bash
free-llm setup opencode
```

Resultado:
- Arquivo `C:\Users\WFJA\.config\opencode\opencode.json` atualizado (backup salvo em `C:\Users\WFJA\.free-llm\backups`)
- Provedor `free-llm` adicionado apontando para `http://127.0.0.1:4000/v1`
- Modelos disponíveis: `auto`, `auto:coding`, `auto:smart`, `auto:fast`, `auto:long`

---

## 4. Usar o OpenCode com free-llm

No terminal do OpenCode, rode:

```bash
/models
```

E escolha um modelo do provedor "Free-LLM Router (free models)".

Ou inicie o OpenCode diretamente via free-llm:

```bash
free-llm launch opencode
```

---

## 5. Verificar status

```bash
free-llm status
```

Saída esperada (exemplo):
```
Router      running  http://127.0.0.1:4000
Models      60 usable (71/112 routes healthy)
Today       1468 requests · 1339 ok · 129 retried · 89.405.114 tokens
Catalog     94 providers, 490 models — cache
Strategy    balanced
```

---

## 6. Comandos úteis

```bash
free-llm models           # listar modelos disponíveis
free-llm models --ready   # apenas modelos que respondem agora
free-llm keys             # listar chaves salvas
free-llm doctor           # diagnosticar problemas
free-llm stop             # parar o router
free-llm start            # (re)iniciar o router
```

---

## Navegador Orca — Google Cloud (execução 2026-12-24)

O navegador Orca já estava logado com a conta `wfja.jara@gmail.com`.

### Service Account criada (sucesso)

- **Nome:** `aio-document-sync`
- **ID:** `114575002955189394477`
- **E-mail:** `aio-document-sync@project-08c871f7-ad79-4b74-93a.iam.gserviceaccount.com`
- **Projeto:** `My First Project` (`project-08c871f7-ad79-4b74-93a`)
- **Status:** Ativado
- **Caminho no console:** `console.cloud.google.com/iam-admin/serviceaccounts`

### Chave JSON — BLOQUEADA pela organização

Ao tentar gerar a chave JSON da Service Account, o Google Cloud retornou erro:

> A criação da chave da conta de serviço está desativada
> Uma política da organização que bloqueia a criação de chaves de conta de serviço foi aplicada na sua organização.
> Política: `iam.disableServiceAccountKeyCreation`
> Número de rastreamento: c5031997126609263

**Consequência:** `GOOGLE_SERVICE_ACCOUNT_JSON` não pôde ser gerado via UI do navegador Orca. É necessário:
1. Um administrador com papel `roles/orgpolicy.policyAdmin` na organização desativar a restrição `iam.disableServiceAccountKeyCreation`, **ou**
2. Usar uma alternativa mais segura (Workload Identity Federation), **ou**
3. O CEO fornecer os valores do secret diretamente.

Este item permanece pendente no backlog (`docs/operations/backlog.md`).

---

## Guardrail

Não commitar chaves de API nem valores de tokens em arquivos rastreados pelo Git. A chave free-llm (`fllm-...`) é gerada localmente e não é um segredo de usuário. A chave JSON do Google Service Account (quando obtida) nunca deve ser committada; grava-se apenas via `gh secret set GOOGLE_SERVICE_ACCOUNT_JSON`.
