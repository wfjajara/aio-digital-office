# NÍVEL 4 — credencial somente leitura (roteiro de execução)

[NSD-ID] CREDENCIAL-LEITURA · [NSD-VERSAO] 2.3 · [NSD-ESTADO] nível 4 CONFIRMADO — TRAVA ATIVA (2026-12-01)

> **Revisão 2.1 (2026-12-01):** Passo 6 marcado como **NÃO APLICÁVEL ao Genspark** (verificado
> por `gsk connector list`: não existe conector Dropbox registrável com credenciais próprias
> nem controle de escopo). O caminho para agentes passou a ser o **Passo 6-alt** (acesso
> read-only por scripts locais). Passo 7 ajustado de acordo.

Este é o único passo do contrato que **impede** escrita em vez de apenas detectá-la.
Enquanto ele não for executado, o Dropbox opera no nível 3: alteração é provada, não impedida.

**Tempo estimado:** 10 minutos · **O que você vai ter no fim:** um segundo acesso ao Dropbox
que só consegue ler, e a conexão de escrita guardada exclusivamente com você.

---

## Antes de começar — três decisões que evitam retrabalho

| Decisão | Escolha correta | Por quê |
|---|---|---|
| App novo ou reaproveitar o atual? | **App novo** | O app de escrita continua funcionando para você; o novo nasce sem nenhuma permissão de escrita |
| App Folder ou Full Dropbox? | **Full Dropbox** | App Folder só enxerga `/Apps/<app>` — não veria a raiz do drive |
| Token gerado na tela ou OAuth offline? | **OAuth offline** | O botão "Generate access token" cria um token que expira em ~4 horas; serve para teste, não para agentes |

> Nada aqui altera o conector de escrita que a gente já usa. São acessos paralelos e independentes.

---

## Passo 1 — Criar o app somente leitura

1. Abra https://www.dropbox.com/developers/apps
2. **Create app**
3. Marque **Scoped access**
4. Escolha **Full Dropbox**
5. Nome do app: `governanca-readonly-wfja`
6. **Create app**

Anote o **App key** (aparece no topo da página do app). É público — pode ser documentado.
O **App secret** NÃO é público — vai só para o gerenciador de senhas.

---

## Passo 2 — Marcar exatamente duas permissões

Aba **Permissions**. Marque **somente**:

- [x] `files.metadata.read` — listar, buscar, ler metadados
- [x] `files.content.read` — baixar / gerar link temporário

Deixe **desmarcado**, obrigatoriamente:

- [ ] `files.content.write` — criar, editar, mover, copiar, apagar arquivos
- [ ] `files.metadata.write` — criar pasta, renomear, mover pasta
- [ ] `files.permanent_delete` — apagar definitivamente
- [ ] `sharing.write` — criar/alterar compartilhamentos
- [ ] qualquer escopo de `account_info`, `team_data` ou `sessions`

Clique **Submit** no fim da página. Sem esse Submit as permissões não são aplicadas.

> Se aparecer um aviso de que é preciso reautorizar, é esperado: permissões valem para tokens
> emitidos **depois** da mudança.

---

## Passo 3 — Teste rápido (5 minutos, token de 4 horas)

Serve só para provar que as permissões estão certas antes de montar o acesso durável.

1. Aba **Settings** → seção **OAuth 2** → **Generate access token** → copie o token.
2. No terminal:

```bash
# DEVE FUNCIONAR — listar a raiz
curl -s -X POST https://api.dropboxapi.com/2/files/list_folder \
  -H "Authorization: Bearer SEU_TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{"path":"","recursive":false}'

# DEVE FALHAR com missing_scope — é o comportamento desejado
curl -s -X POST https://api.dropboxapi.com/2/files/create_folder_v2 \
  -H "Authorization: Bearer SEU_TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{"path":"/teste-proibido"}'
```

Resultado esperado: o primeiro devolve as pastas da raiz; o segundo devolve erro de escopo
insuficiente (`missing_scope`). **Se o segundo funcionar, alguma permissão de escrita ficou
marcada** — volte ao Passo 2.

---

## Passo 4 — Gerar o acesso durável (refresh token)

O token do Passo 3 morre em ~4 horas. Scripts precisam de acesso que sobreviva.

1. Monte esta URL, trocando `SEU_APP_KEY`:

```
https://www.dropbox.com/oauth2/authorize?client_id=SEU_APP_KEY&response_type=code&token_access_type=offline
```

2. Abra no navegador, logado na conta dona do Dropbox, e clique **Allow**.
3. O Dropbox mostra um **código de autorização** na tela (não redireciona, porque não há
   `redirect_uri` configurado — é o fluxo correto para uso por linha de comando). Copie.
4. Troque o código pelos tokens:

```bash
curl -s -X POST https://api.dropboxapi.com/oauth2/token \
  -d grant_type=authorization_code \
  -d code=CODIGO_COPIADO \
  -d client_id=SEU_APP_KEY \
  -d client_secret=SEU_APP_SECRET
```

A resposta traz três campos que importam:

| Campo | O que fazer |
|---|---|
| `access_token` | temporário (~4h) — não guarde |
| `refresh_token` | **guarde no gerenciador de senhas** — é a credencial durável |
| `expires_in` | segundos de vida do access token |

O código de autorização serve **uma única vez**. Se der erro, refaça do Passo 4.1.

---

## Passo 5 — Renovar quando expirar

```bash
curl -s -X POST https://api.dropboxapi.com/oauth2/token \
  -d grant_type=refresh_token \
  -d refresh_token=SEU_REFRESH_TOKEN \
  -d client_id=SEU_APP_KEY \
  -d client_secret=SEU_APP_SECRET
```

Isso devolve um `access_token` novo, sem interação humana. SDKs oficiais fazem isso sozinhos.

---

## Passo 6 — ~~Ligar ao Genspark como conector separado~~ — NÃO APLICÁVEL

> **[Revisado 2026-12-01]** O Genspark **não aceita credenciais de app Dropbox próprio**
> (App key + App secret ou refresh token). Em `Settings → Connectors → Dropbox` só existe o
> OAuth do app do próprio Genspark — um conector único, **read-write** e sem controle de
> escopo. Verificado em 2026-12-01 com `gsk connector list`: nenhuma entrada Dropbox conectada
> e o único conector Dropbox do catálogo (hospedado, "Search, read, and **manage** Dropbox
> files") não pode ser restringido a leitura nem receber o app `governanca-readonly-wfja`.
>
> **Não tente registrar `governanca-readonly-wfja` como conector do Genspark** — o formulário
> não tem onde receber as credenciais do seu app. O caminho para agentes é o **Passo 6-alt**.
>
> Consequência para `conector_governanca.json`: mantenha `connector_readonly: null` (não há
> ID read-only a preencher) e **não** deixe o conector Dropbox hospedado do Genspark como
> `fallback` — ele é read-write e furaria o nível 4.

---

## Passo 6-alt — Caminho alternativo: acesso read-only por scripts locais

Como o conector do Genspark não serve, agentes não confiáveis **nunca recebem acesso direto
ao Dropbox**. Quem lê é um script local do dono; os agentes recebem apenas os RESULTADOS
(listas de arquivos, textos, trechos extraídos) — nunca o token, nunca o app.

**Fluxo:**

1. `refresh_token` e `App secret` ficam só no gerenciador de senhas (regra 1 abaixo).
2. O dono injeta o token na sessão do terminal, sem gravar em arquivo ou histórico:

   ```bash
   export DBX_RO_TOKEN=$(curl -s -X POST https://api.dropboxapi.com/oauth2/token \
     -d grant_type=refresh_token \
     -d refresh_token=SEU_REFRESH_TOKEN \
     -d client_id=SEU_APP_KEY \
     -d client_secret=SEU_APP_SECRET | jq -r '.access_token')
   ```

   O token vive ~4 h e só existe na variável de ambiente da sessão — nada em disco.
3. O script de leitura usa `$DBX_RO_TOKEN` nas chamadas (`list_folder`, `get_metadata`,
   `download`) e entrega aos agentes apenas o resultado — nunca o token.
4. Registro: anote no log que a leitura daquele dia usou o caminho read-only.

**Regras do caminho alternativo (sem exceção):**

- O token nunca entra em documento, chat, log, histórico de shell ou corpo de script.
- Se o token vazar ou quiser revogar: https://www.dropbox.com/account/connected_apps →
  app `governanca-readonly-wfja` → **Remove** (e refaça do Passo 4).
- `conector_governanca.json` continua com `connector_readonly: null`.

---

## Passo 7 — Provar a trava e registrar

Teste final. Como o Passo 6 não se aplica (não existe conector Genspark read-only), a prova
da trava é o **teste do Passo 3 repetido com o token durável do Passo 4** (via Passo 6-alt):
leitura da raiz OK + `missing_scope` na tentativa de escrita. O script `testar_trava.py`
continua disponível para o caso de um conector read-only vir a existir algum dia (aí sim,
registrado em `conector_governanca.json` ou passado por `--connector`):

```bash
python3 testar_trava.py
```

Ele executa 2 provas de leitura e 2 de escrita **sem criar, mover ou apagar nada** (as operações
de escrita usam origem inexistente: falham sempre, mas por motivo diferente — escopo negado versus
caminho não encontrado). Saída esperada:

| Saída | Significado |
|---|---|
| `TRAVA ATIVA` + `exit 0` | nível 4 confirmado |
| `TRAVA INATIVA` + `exit 1` | o acesso ainda escreve — refaça os passos 1-2 |
| `INCONCLUSIVO` + `exit 2` | leitura falhou; token ou permissão de leitura errada |

Teste manual equivalente com o token read-only (o token entra só por variável de ambiente,
nunca colado no comando, nunca em log):

```bash
# positivo — DEVE funcionar
curl -s -X POST https://api.dropboxapi.com/2/files/list_folder \
  -H "Authorization: Bearer $DBX_RO_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"path":"","recursive":false}'

# negativo — DEVE falhar com missing_scope
curl -s -X POST https://api.dropboxapi.com/2/files/create_folder_v2 \
  -H "Authorization: Bearer $DBX_RO_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"path":"/teste-proibido"}'
```

Com os dois resultados em mãos, atualize este documento com data, App key e o erro exato do
teste negativo; re-selo (`SELO_GOVERNANCA.json`), regero o pacote e reagendo a âncora no AI Drive.

---

## Rollback — como desfazer tudo

| Situação | Ação |
|---|---|
| Quer revogar o acesso de leitura | https://www.dropbox.com/account/connected_apps → app `governanca-readonly-wfja` → **Remove** |
| Quer revogar só o token | `curl -X POST https://api.dropboxapi.com/2/auth/token/revoke -H "Authorization: Bearer TOKEN"` |
| Quer voltar tudo ao estado anterior | Nada no Dropbox foi alterado por este roteiro — basta revogar o app |

Este roteiro **não move, não renomeia e não apaga** nada. Ele só cria um segundo caminho de acesso.

---

## Decisões registradas

| Data | Decisão |
|---|---|
| 2026-12-01 | Proposta "autorizado leitura e gravação para gpt, genspark, openbot" avaliada e **REJEITADA** pelo dono. Nível 4 permanece INTEGRAL: todos os agentes LLM (incluindo gpt, genspark e openbot) recebem SOMENTE leitura, via Passo 6-alt; a escrita fica exclusivamente com o dono (regras 3 e 4). |
| 2026-12-01 | **Passo 7 EXECUTADO — TRAVA ATIVA (`exit 0`).** Prova via `dropbox_ro.py test` com token do app `governanca-readonly-wfja` (escopos somente `files.metadata.read` + `files.content.read`): leitura da raiz OK (12 entradas); `move` com origem inexistente → `missing_scope`; `create_folder` com pai inexistente → `missing_scope`. Nada criado, movido ou apagado. App key: `[PREENCHER — é público, pode ser colado aqui]`. Nível 4 vigente a partir de 2026-12-01. |

---

## Regras de segurança que não têm exceção

1. **O `App secret` e o `refresh_token` nunca entram no Dropbox, em documento, em chat ou em log.**
   Este documento registra apenas o App key.
2. Guarde os dois num gerenciador de senhas, não em arquivo solto.
3. O acesso de escrita fica só com você. Nenhum agente recebe esse acesso.
4. Se um agente precisar escrever algum dia, isso é decisão pontual e registrada — não uma
   configuração permanente.
