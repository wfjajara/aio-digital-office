# OpenCode: Erros Comuns e Soluções

## 1. O modelo atual caiu ou não inicia

**Sintoma:** OpenCode não responde ou retorna erro ao iniciar.

**Causas e soluções:**

| Causa | Solução |
|-------|---------|
| O modelo gratuito atual esgotou seus recursos ou foi removido do catálogo. | Rode `opencode-auto-fallback.ps1` para rodar a rotação automática ou execute `opencode --model` para escolher outro modelo gratuito da lista (tier 1‑2). |
| A flag `tier5Pending` está **True** e o script está travando esperando confirmação. | Rode `opencode-auto-fallback.ps1 -ConfirmTier5` para autorizar o próximo tier (OpenCode Go ou OpenRouter). |
| O índice do modelo está fora do intervalo (ex.: `currentIndex=97/97`). | Aguarde a rotação automática ou rode `opencode-auto-fallback.ps1 -Status` para ver o estado atual. |

---

## 2. O aviso “ATENÇÃO: Uso pago necessária” aparece repetidamente

**Sintoma:** A cada uso do OpenCode, surge o aviso de que modelos gratuitos se esgotaram.

**Causas e soluções:**

| Causa | Solução |
|-------|---------|
| A flag `paidConfirmedCredits` ainda é **False**. | Rode `opencode-auto-fallback.ps1 -ConfirmTier5` uma única vez. A flag passa a **True** e o aviso não aparece mais (até você limpar o estado). |
| Você não quer usar OpenRouter/ créditos. | Não faça nada. O fallback continuará usando apenas modelos gratuitos (tier 1‑12). Ele não vai tentar OpenRouter novamente. |
| Você quer usar OpenRouter, mas a chave de API não está configurada. | Garanta que a variável de ambiente `OPENROUTER_API_KEY` existe: `setx OPENROUTER_API_KEY "sk-or-v1-..."` e reinicie o PowerShell. |

---

## 3. O script “trava” e não mais avança

**Sintoma:** OpenCode parece parado, não roda prompts, ou o cursor pisca sem resposta.

**Causas e soluções:**

| Causa | Solução |
|-------|---------|
| A tarefa agendada “OpenCode Auto‑Fallbac k” está corrompendo o estado. | Rode `powershell -NoProfile -ExecutionPolicy Bypass -Command "Stop-ScheduledTask -TaskName 'OpenCode Auto-Fallback'"` para desativar a tarefa agendada e, depois, rode o script manualmente quando precisar. |
| O processo orphaned (órfão) do OpenCode está sendo morto pelo reaper. | Verifique o log `C:\Users\WFJA\scripts\oc-opencode-reaper.log`. Se aparecer `reaped: opencode.exe#XXXX`, é normal — o reaper está removendo processos pais mortos. |
| O estado do modelo `.opencode-model-state.json` está inconsistente. | Zere o estado manualmente: <br>`(Get-Content "C:\Users\WFJA\.opencode-model-state.json" -Raw | ConvertFrom-Json).paidConfirmedCredits = $false | Set-Content "C:\Users\WFJA\.opencode-model-state.json" -InputObject ($state | Add-Member -NotePropertyName paidConfirmedCredits -Value $false -Force)` |

---

## 3. A variável de ambiente OPENROUTER_API_KEY não é reconhecida

**Sintoma:** Ao tentar usar modelos OpenRouter, aparece erro de autenticação (“invalid key”).

**Causa e solução:**

| Causa | Solução |
|-------|---------|
| A variável `OPENROUTER_API_KEY` não foi carregada na sessão atual. | Feche e abra novamente o PowerShell (ou o terminal onde usa o OpenCode) após ter rodado `setx OPENROUTER_API_KEY "sk-or-v1-..."`. |

---

## 4. Quero pausar/retomar o fallback

**Sintoma:** Quero interromper o roteamento automático temporariamente.

**Solução:**

| Comando | Efeito |
|---------|--------|
| `opencode-auto-fallback.ps1 -Pause` | O script para imediatamente. Nenhum modelo é verificado enquanto estiver pausado. |
| `opencode-auto-fallback.ps1 -Resume` | Retoma o script no ponto onde estava pausado. |

---

## 5. Resumo rápido de checagem

Execute este comando no PowerShell para ver o estado atual de um só olhar:

```powershell
$j = Get-Content "C:\Users\WFJA\.opencode-model-state.json" -Raw | ConvertFrom-Json
"tier5Pending=$($j.tier5Pending) paidSub=$($j.paidConfirmedSubscription) paidCredits=$($j.paidConfirmedCredits) currentIndex=$($j.currentIndex) paused=$($j.paused)"
```

**Estado esperada (após as correções feitas):**

```
tier5Pending=False paidSub=True paidCredits=False currentIndex=92 paused=False
```

- `tier5Pending=False` → ninguém está preso esperando confirmação.
- `paidSub=True` → OpenCode Go já autorizado.
- `paidCredits=False` → OpenRouter ainda não autorizado (seguirá só grátis, a menos que autorize).
- `currentIndex=92` → quase no fim da lista de modelos gratuitos.
- `paused=False` → fallback ativo.

---

**Documentação gerada em 23/12/2026 para auxiliar no diagnóstico e na solução de problemas do OpenCode fallback.**