# Guia Passo a Passo: Sincronização Completa de Docs (Notion + Dropbox + Box + Google Drive)

**Integração principal:** AIO All-Repos Sync (`42efd84a-d777-81d3-9ce6-00276866878b`)
**Workspace:** Espaço de wfja jara
**Root page Notion:** `411fd84a-d777-8105-9be2-d99dd7e6c1b7` — *03 - AIO DIGITAL OFFICE*

---

## 1. O que já está pronto

| Item | Status |
|---|---|
| Token Notion (internal integration) | ✅ configurado (não compartilhar) |
| Root page ID Notion | ✅ `411fd84a-d777-8105-9be2-d99dd7e6c1b7` (na config) |
| `.env` local com token | ✅ criado em raiz |
| Script de sincronização | ✅ `scripts/sync_documents.py` |
| Configuração `config/document-sync.yaml` | ✅ `token_env: "NOTION_TOKEN"`, `root_page_id` definido |
| Workflow GitHub Actions | ✅ `.github/workflows/document-sync.yml` (usa secret `NOTION_TOKEN`) |

### Notion (já validado)
```bash
python scripts/sync_documents.py --config references/document-sync.yaml --dry-run \
  AND set NOTION_TOKEN=[REDACTED]
```
→ Verifica se o dry-run lista páginas para criar/criar candidatos.

---

## 2. Provedores Faltando Credenciais Locais

O dry-run falhou porque **Dropbox, Box e Google Drive não têm credenciais locais**. São segredos do GitHub Actions (já existentes no repo). Para usar localmente, você precisa adicioná-los ao ambiente ou criar arquivos `.env`.

### 2.1 Dropbox
1. Acesse [https://www.dropbox.com/developers/apps](https://www.dropbox.com/developers/apps).
2. Clique **Create app**, dê um nome (ex: *AIO Digital Office*).
3. Escolha tipo **App folder** (ou Full Dropbox se necessário).
4. Salve as chaves:
   - `DROPBOX_APP_KEY`
   - `DROPBOX_APP_SECRET`
   - `DROPBOX_REFRESH_TOKEN`
   - `DROPBOX_ROOT_FOLDER`
5. No Dropbox → Settings → Apps & Files → **Add App** → paste key/secret/token.
6. Copie os valores para um arquivo local (não commitar):

```env
DROPBOX_APP_KEY=...
DROPBOX_APP_SECRET=...
DROPBOX_REFRESH_TOKEN=...
DROPBOX_ROOT_FOLDER=...
```

### 2.2 Box (JWT)
1. Acesse [https://app.box.com/developers/console](https://app.box.com/developers/console).
2. Clique **Create new JWT application**.
3. Configure:
   - Client ID / Enterprise ID / Client Secret
   - Scopes (needed for folder read/write)
4. Gera credenciais Client Credentials Grant (CCG).
5. Obtém:
   - `BOX_ROOT_FOLDER_ID`
   - `BOX_CLIENT_ID`
   - `BOX_CLIENT_SECRET`
   - `BOX_ENTERPRISE_ID`
6. Cole nos arquivos:

```env
BOX_ROOT_FOLDER_ID=...
BOX_CLIENT_ID=...
BOX_CLIENT_SECRET=...
BOX_ENTERPRISE_ID=...
```

### 2.3 Google Drive (Service Account)
1. Google Cloud Console → **APIs & Services → Credentials → Create Service Account**.
2. Dê nome (ex: `aio-drive-sync`), crie chave JSON.
3. Em **Grant access**, adicione pasta do source drive (ex: `source/aio-digital-office`).
4. Ative API `drive.file`, `drive.files.list`.
5. Baixe `service_account.json`.
6. Em `.env`:

```env
GOOGLE_DRIVE_ROOT_FOLDER_ID=<pasta_root_id>
GOOGLE_SERVICE_ACCOUNT_JSON=<arquivo_service_account.json>
```

---

## 3. Configurar Segredos no GitHub (se ainda não estiverem)

Se os segredos do GitHub não existirem, crie-os:

| Secreto GitHub (Actions) | Provedor |
|---|---|
| `NOTION_TOKEN` | Notion internal integration |
| `NOTION_ROOT_PAGE_ID` | `411fd84a-d777-8105-9be2-d99dd7e6c1b7` |
| `DROPBOX_APP_KEY` | Dropbox app key |
| `DROPBOX_APP_SECRET` | Dropbox app secret |
| `DROPBOX_REFRESH_TOKEN` | Dropbox refresh token |
| `DROPBOX_ROOT_FOLDER` | Dropbox root folder |
| `BOX_ROOT_FOLDER_ID` | Box root folder ID |
| `BOX_CLIENT_ID` | Box CCG client ID |
| `BOX_CLIENT_SECRET` | Box CCG client secret |
| `BOX_ENTERPRISE_ID` | Box enterprise ID |
| `GOOGLE_DRIVE_ROOT_FOLDER_ID` | Google Drive root folder ID |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | Google service account JSON |

> **Nota:** O workflow já usa `DOCUMENT_SYNC_TOKEN || github.token` para o token do Notion. O `NOTION_TOKEN` é o seu token `[REDACTED]``.

---

## 4. Testes Locais (sem depender dos outros provedores)

Para rodar apenas o Notion (já configurado), execute:

```bash
pip install -r requirements-document-sync.txt
python scripts/sync_documents.py --config references/document-sync.yaml --dry-run \
  AND export NOTION_TOKEN="[REDACTED]"
```

Verifique o output no terminal. Depois, sem o parâmetro `--dry-run`:

```bash
python scripts/sync_documents.py --config references/document-sync.yaml \
  AND export NOTION_TOKEN="[REDACTED]"
```

→ Gerará arquivos sob `docs/sources/notion/` e atualizará o manifesto.

---

## 5. Rodar o Workflow Completo (GitHub Actions)

O workflow `.github/workflows/document-sync.yml` já existe. Ele:

- Roda diariamente às **06:00 UTC** (cron `0 6 * * *`).
- Suporta `workflow_dispatch` manual.
- Lê `NOTION_TOKEN`, `NOTION_ROOT_PAGE_ID`, e todos os segredos de provedores.
- Commita `docs/sources` após sincronizar.
- Pode executar `promote_candidates` e `prune_stale` via dispatch.

**Passo a passo:**

1. Garanta que os segredos do GitHub contêm:
   - `NOTION_TOKEN` → `[REDACTED]`
   - `NOTION_ROOT_PAGE_ID` → `411fd84a-d777-8105-9be2-d99dd7e6c1b7`
   - `DROPBOX_APP_KEY`, `DROPBOX_APP_SECRET`, `DROPBOX_REFRESH_TOKEN`, `DROPBOX_ROOT_FOLDER`
   - `BOX_ROOT_FOLDER_ID`, `BOX_CLIENT_ID`, `BOX_CLIENT_SECRET`, `BOX_ENTERPRISE_ID`
   - `GOOGLE_DRIVE_ROOT_FOLDER_ID`, `GOOGLE_SERVICE_ACCOUNT_JSON`

2. Push as changes (commit o workflow existente ou adicione novo).

3. Verificar o cron no GitHub Actions → deve estar `0 6 * * *`.

---

## 6. Próximos Passos

- [ ] Criar/atualizar os segredos no GitHub (Dropbox, Box, Google Drive).
- [ ] Adicionar os segredos acima como **GitHub Repository Secrets** (Settings → Secrets and variables → Actions).
- [ ] Rodar o **dry-run** completo (com todos os provedores) para validar:
  ```bash
  python scripts/sync_documents.py --config config/document-sync.yaml \
    AND export NOTION_TOKEN="..." DROPBOX_APP_KEY="..." ...
  ```
- [ ] Executar manualmente via `workflow_dispatch` (opcional) para gerar snapshots.
- [ ] Confirmar o commit nas pastas `docs/sources/notion/`, `dropbox/`, etc.
- [ ] Promover candidatos (opcional, via `promote-candidates` dispatch) e prunir stale (opcional).

---

## Resumo das Variáveis Necessárias

| Provador | Variável (env) | Onde definir |
|---|---|---|
| Notion | `NOTION_TOKEN` | `.env` local ou GitHub secret |
| Notion | `NOTION_ROOT_PAGE_ID` | config `document-sync.yaml` (já fixo) |
| Dropbox | `DROPBOX_APP_KEY`, `DROPBOX_APP_SECRET`, `DROPBOX_REFRESH_TOKEN`, `DROPBOX_ROOT_FOLDER` | GitHub secret ou .env |
| Box | `BOX_ROOT_FOLDER_ID`, `BOX_CLIENT_ID`, `BOX_CLIENT_SECRET`, `BOX_ENTERPRISE_ID` | GitHub secret ou .env |
| Google Drive | `GOOGLE_DRIVE_ROOT_FOLDER_ID`, `GOOGLE_SERVICE_ACCOUNT_JSON` | GitHub secret ou .env |

---

*Documento gerado a partir da configuração existente e do token validado. Segue a AGENTS.md: nunca commitar segredos (.env, tokens).*
