# NÍVEL 4 — credencial somente leitura (roteiro de execução)

[NSD-ID] CREDENCIAL-LEITURA · [NSD-VERSAO] 2.9 · [NSD-ESTADO] nível 4 CONFIRMADO — TRAVA ATIVA re-provada com o app definitivo (2026-12-06)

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
| 2026-12-01 | **Passo 7 EXECUTADO — TRAVA ATIVA (`exit 0`).** Prova via `dropbox_ro.py test` com token do app `governanca-readonly-wfja` (escopos somente `files.metadata.read` + `files.content.read`): leitura da raiz OK (12 entradas); `move` com origem inexistente → `missing_scope`; `create_folder` com pai inexistente → `missing_scope`. Nada criado, movido ou apagado. App key: `sg9hb02udx9puiq`. Nível 4 vigente a partir de 2026-12-01. |
| 2026-12-01 | **Revisão arquitetural APROVADA pelo dono.** Incorporadas as regras 5 (A2: `nivel4.ps1` só no terminal do dono; agente não toca na sessão do token) e 6 (A3: log append-only de leitura no `NS-LOG-DRIVES.md`). Pendência de roadmap: A4 — portar `verificar_governanca.py` para o caminho read-only. |
| 2026-12-01 | **v2.5:** a linha real da prova da trava (2026-12-01T17:18, leitura da raiz, 12 entradas) incluída como **exemplo canônico** da regra 6 (A3). Nota: a linha ainda não está anexada ao `NS-LOG-DRIVES.md` no Dropbox — anexação pendente do dono (append manual na pasta protegida `00`). |
| 2026-12-01 | **v2.6:** incluído o **Checklist de fechamento do dono** com passo exato por pendência (1–6), separando o que executo no Dropbox/Box/gerenciador; anexo lateral do log reclassificado de resíduo para padrão oficial (mesmo formato de `— entrada 2026-12-01.md`), aguardando mescla. |
| 2026-12-01 | **v2.7 (Caminho B):** app recriado pelo dono na conta correta — `governanca-readonly-wfja`, Full Dropbox, scoped, App key `sg9hb02udx9puiq`. Linha do log anexada pelo dono ao `NS-LOG-DRIVES.md` no Dropbox (~18:23). Novo refresh token a ser gerado (Bloco 3 do guia) e trava a re-provar com o token novo. |
| 2026-12-02 | **Arquitetura de agentes, registrada pelo dono:** a governança NS é configurada no Genspark (esta sessão); a ROTINA DIÁRIA de organização de Dropbox, Box e Notion roda no **OpenBot** (ferramenta gratuita de uso pessoal), com um agente dedicado por nuvem. **PENDÊNCIA registrada:** definir o modelo de leitura/escrita do agente OpenBot — o dono expressou intenção de conceder leitura E gravação ao OpenBot por ser ferramenta confiável de manutenção; isto requer exceção formal à regra 3 (decisão pontual e registrada, regra 4) e ainda não foi decidida/executada. Enquanto não resolvida, vale o nível 4 integral (só leitura). |
| 2026-12-06 | **v2.9 — TRAVA re-provada com o token do app definitivo (`TRAVA ATIVA`, `exit 0`).** Novo refresh token gerado (OAuth offline, `token_access_type=offline`) e teste via `dropbox_ro.py`: leitura da raiz OK; `move` e `create_folder` (origem/pai inexistentes) recusados por falta do escopo `files.content.write` — nada criado, movido ou apagado. **`dropbox_ro.py` atualizado para v1.1**: o Dropbox passou a recusar escrita sem escopo com corpo em TEXTO PURO ("Your app ... does not have the required scope '...'") em vez do JSON `{.tag: missing_scope}` — o classificador agora reconhece as duas formas (corrige `INCONCLUSIVO` falso-negativo; a trava nunca esteve inativa). **Nota de segurança:** na troca de tokens, o App secret e um código de autorização (já morto) foram colados por engano em chat — recomendação registrada: rotação do secret (Reset App secret no console, ou recriar o app) como decisão pontual do dono. Leitura da raiz retornou 1 arquivo (12 em 2026-12-01) — divergência a conferir com `list` no próximo uso. |

---

## Checklist de fechamento do dono (v2.6, 2026-12-01)

| # | Pendência | Onde executo | Passo exato | Status |
|---|---|---|---|---|
| 1 | Anexar linha da prova ao `NS-LOG-DRIVES.md` | **Dropbox** (app ou site) → pasta `00 — ÍNDICE E GOVERNANÇA` → abrir `NS-LOG-DRIVES.md` → colar no FIM: linha canônica da regra 6 | ✅ FEITO pelo dono (2026-12-01 ~18:23). Os 2 anexos a limpar estão no **Box** (não no Dropbox), ver item 1b | resolvida |
| 1b | Apagar anexos laterais do log | **Box** (site box.com) → pasta `00 — ÍNDICE E GOVERNANÇA` → `NS-LOG-DRIVES — entrada 2026-12-01.md` (972 B) e `NS-LOG-DRIVES — v2026-12-01 — nivel 4.md` (327 B) → `…` → Excluir | — | aberta |
| 2 | Preencher App key no registro da prova | **Dropbox** (console) → https://www.dropbox.com/developers/apps → app `governanca-readonly-wfja` → copiar App key do topo | ✅ FEITO — App key `sg9hb02udx9puiq` colado na linha do Passo 7 (v2.7) | resolvida |
| 3 | Guardar os 3 valores no gerenciador de senhas | **Gerenciador de senhas** (fora da nuvem) → entrada "governanca-readonly-wfja": App key, App secret, refresh_token | refresh_token gerado 2026-12-06; guard e rotação do secret (vazio no chat em 2026-12-06) pendentes | aberta |
| 4 | Renomear versões 2.0–2.4 do roteiro como `— superado` | **Box** (site) → `99 — ARQUIVO GLOBAL & HISTÓRICO/02 — OPCIONAIS NÃO ADOTADOS` → renomear cada um | — | aberta |
| 5 | Re-selo completo (regras 5–6 no corpo do selo) | **Depende do 1** — no próximo recálculo do selo, com acesso Dropbox | — | futura |
| 6 | Zip histórico `Governanca_Dropbox_2026-11-07.zip` | **AI Drive** → raiz → manter (histórico válido) ou apagar com pedido escrito | — | opcional |

> Nota (2026-12-01 17:55): o anexo `NS-LOG-DRIVES — v2026-12-01 — nivel 4.md` (327 B) segue o
> padrão oficial de anexo lateral já usado em `— entrada 2026-12-01.md` (não é poluição):
> ambos aguardam mescla no arquivo principal (pendência 1).


---

## Regras de segurança que não têm exceção

1. **O `App secret` e o `refresh_token` nunca entram no Dropbox, em documento, em chat ou em log.**
   Este documento registra apenas o App key.
2. Guarde os dois num gerenciador de senhas, não em arquivo solto.
3. O acesso de escrita fica só com você. Nenhum agente recebe esse acesso.
4. Se um agente precisar escrever algum dia, isso é decisão pontual e registrada — não uma
   configuração permanente.
5. **O `nivel4.ps1` é digitado pelo dono, no terminal do dono.** Agente não roda, não copia
   e não lê essa sessão — o `DBX_RO_TOKEN` vive só nela e morre com ela (revisão A2,
   2026-12-01).
6. **Toda sessão de leitura gera 1 linha append-only no `NS-LOG-DRIVES.md`**:
   `AAAA-MM-DDThh:mm:ss-04:00 | <agente> | LEU | <escopo/ comando> | <pasta ou "raiz">`
   (revisão A3, 2026-12-01).

   Exemplo canônico (registro real da prova da trava de 2026-12-01, incluído na v2.5):

   ```
   2026-12-01T17:18:00-04:00 | dropbox_ro.py (dono WFJA, terminal local) | LEU | files.list_folder (nivel4, prova da trava) | raiz
   ```
