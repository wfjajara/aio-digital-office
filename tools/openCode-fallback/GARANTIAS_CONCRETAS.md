# Garantias Concretas - OpenCode Fallback

## 1. Caminhos seguros

| O que você faz | Resultado |
|----------------|-----------|
| **Nunca digite `-ConfirmTier5`** | O fallback fica **para sempre** em modo "apenas grátis". **Nunca trava.** |
| **Rodar `-Pause`** (se quiser interromper tudo agora) | O script **para imediatamente**. Nenhum modelo é verificado enquanto estiver pausado. Depois pode rodar `-Resume`. |
| **Verificar o estado** (a qualquer momento) | Execute este comando no PowerShell:<br>`$j = Get-Content "C:\Users\WFJA\.opencode-model-state.json" -Raw | ConvertFrom-Json; "tier5Pending=$($j.tier5Pending) paidSub=$($j.paidConfirmedSubscription) paidCredits=$($j.paidConfirmedCredits) currentIndex=$($j.currentIndex) paused=$($j.paused)"`<br>Você deve ver algo como:`tier5Pending=False paidSub=True paidCredits=False currentIndex=92 paused=False`<br>**Leitura:** <br>- `tier5Pending=False` → ninguém está preso esperando confirmação. <br>- `paidSub=True` → OpenCode Go já autorizado (já resolvemos isso). <br>- `paidCredits=False` → OpenRouter com créditos ainda **não autorizado**; da próxima vez que o sistema chegar ao OpenRouter, ele vai parar e escrever o aviso (como acima). <br>- `currentIndex=92` → último modelo testado estava no índice 92 do catálogo (dentro dos tiers gratuitos). <br>- `paused=False` → fallback **não está pausado**; ele pode rodar normalmente. |
| **Zerar o estado manualmente** (se algo der estranho) | Execute isso num PowerShell:<br>`(Get-Content "C:\Users\WFJA\.opencode-model-state.json" -Raw | ConvertFrom-Json).paidConfirmedCredits = $false | Set-Content "C:\Users\WFJA\.opencode-model-state.json" -InputObject ($state | Add-Member -NotePropertyName paidConfirmedCredits -Value $false -Force)`<br>Isso reseta a flag de créditos e retoma o comportamento "só grátis". |
| **Desativar a tarefa agendada** (se quiser que o fallback **nunca** rode sozinho) | Execute:<br>`powershell -NoProfile -ExecutionPolicy Bypass -Command "Stop-ScheduledTask -TaskName 'OpenCode Auto-Fallback'"`<br>Isso impede que o script rode a cada alguns minutos. Você continua podendo rodá‑lo manualmente. |

### 2. Resumo "pacote de segurança"

1. **Variável de ambiente** `OPENROUTER_API_KEY` setada (já feita) → não vai embora.
2. **Flags** já definidas: Go confirmado, OpenRouter pendente.
3. **Próxima vez** que o sistema chegar ao OpenRouter, ele vai:
   - **Escrever o aviso** aqui no chat (ou console).
   - **Esperar** você digitar `opencode-auto-fallback.ps1 -ConfirmTier5` **ou** ignorar.
4. **Se você ignorar** → segue só com modelos gratuitos para sempre.
5. **Se autorizar** → a flag vira True e o sistema ganha a opção de usar OpenRouter (com créditos), mas não é obrigatório — ainda usará modelos gratuitos primeiro.
6. **O sistema tem três caminhos de saída** (autorizar, ignorar, pausar). Não há looping nem bloqueio invisível.

### 2. Checklist rápido (o que garantir agora)

1. **Variável de ambiente** `OPENROUTER_API_KEY` setada (já feita).
2. **Estado atual** (rode o comando acima e confirme que `tier5Pending=False`, `paidSub=True`, `paidCredits=False`).
3. **Se quiser desativar a verificação automática**: rode `Stop-ScheduledTask -TaskName "OpenCode Auto-Fallback"`.
4. **Se quiser testar o aviso agora**: rode `opencode-auto-fallback.ps1 -Status` (isso só mostra estado, não muda nada) ou simplesmente espere chegar ao Tier 13/16 (o que acontecerá quando você usar o OpenCode bastante com modelos gratuitos esgotados).

---

*Documento gerado em 23/12/2026 para registro das garantias de estabilidade do sistema OpenCode fallback.*