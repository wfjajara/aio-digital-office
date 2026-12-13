# Escopo: Fechar os 807 compartilhados do Drive
Version 2 — 2026-12-12 — Status: Draft — waiting for approval

Change from Version 1: added the completed API reconciliation (800 + 6, 0 public) and the documented 7-item difference. Reason: Google Drive Steward reported the classification on 2026-12-12.

Problem: A tela do Google Drive indica 807 itens compartilhados, mas a API retornou 806 itens (800 compartilhados por mim + 6 compartilhados comigo), então ninguém sabe hoje o que são os 7 restantes. Fonte: relatórios do Google Drive Steward de 2026-12-12 e página no Notion "Escopo: Fechar os 807 compartilhados do Drive".

In:
- Lista visível dos 806 itens encontrados, com dono, tipo de acesso (nominal, público ou domínio), data quando disponível e ID
- Contagem reconciliada: 800 por mim + 6 comigo = 806, com os 7 da tela separados como diferença documentada
- Classificação de cada item, sem item sem tipo: 800 nominais nos "por mim", 0 públicos, 0 de domínio
- Registro no NS-LOG do `00` com data, fonte da consulta e resultado

Out:
- Revogar, converter ou alterar qualquer permissão ou link (why: esta leva é só de leitura)
- Mover, copiar ou apagar arquivos de terceiros que aparecem como compartilhados comigo (why: estão fora da conta do dono)
- Reabrir a governança da raiz, já fechada como `RAIZ_CONFORME` na NS-D 1.4 (why: fora do problema atual)

Done when:
1. A lista cobre 100% dos itens retornados pela consulta documentada, sem item sem classificação — measured by contagem da lista conferida contra a saída da consulta (806/806)
2. A diferença entre 807 e 806 (= 7) está explicada em uma frase verificável, ou registrada como inconclusiva com o erro exato — measured by texto no NS-LOG
3. Zero permissões alteradas — measured by comparação antes/depois, com diferença 0

First deliverable: Comparar a lista/print da tela dos 807, por nome ou ID, com o CSV v2 — date: to agree — proves: a diferença de 7 é critério de contagem da interface do Drive, e não item faltando na API.

Risks:
- A tela não for reproduzível por API — trigger: nenhum filtro (lixeira, drives compartilhados, escopo) fecha 807 — response: fechar como inconclusivo documentado e só reabrir com print/lista da tela
- Paginação cortar a lista antes do fim — trigger: `nextPageToken` presente no fim da varredura — response: paginar até o fim e registrar o teto usado
- Um clique acidental mudar permissão durante a leitura pela tela — trigger: diálogo de compartilhamento aberto — response: usar só menus de informação, nunca o botão de compartilhar

Decisions needed:
- Aceitar o fechamento como "diferença de critério da UI (7) não identificável por API" ou manter aberto até trazer print da tela — options: aceitar inconclusivo / manter aberto com print — decides: dono do workspace — blocks: Done when 2

Owners: Listagem e classificação → Google Drive Steward; Registro no NS-LOG → Google Drive Steward; Aprovação deste escopo → dono do workspace

Assumptions: O número 807 veio da tela do Google Drive como relatado pelo Google Drive Steward (assumption: não reconferido). Nenhum item dos 6 retornados pela API é de propriedade do dono (assumption: conforme relatado, "ownedByMe=false").
