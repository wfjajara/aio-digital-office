# ÂNCORA EXTERNA — a prova que o Dropbox não pode reescrever

[NSD-ID] ÂNCORA-EXTERNA · [NSD-ESTADO] vigente · escopo: prova de integridade da governança

## O problema que isto resolve

Quem tem credencial de escrita pode reescrever o `SELO_GOVERNANCA.json` **junto** com o conteúdo
adulterado — e a evidência desaparece junto com o crime. Uma âncora gravada **fora da conta**
quebra esse círculo: o Dropbox não tem como reescrever o que está no AI Drive.

## Onde está a âncora

| Item | Local |
|---|---|
| Pacote selado | AI Drive — `/Governanca_Dropbox_final.zip` |
| Hash oficial do pacote | AI Drive — `/ANCORA.sha256` |
| ID do pacote no AI Drive | `c710bbff-2c92-40fb-bf0d-8ad41c51e69b` |
| ID do sidecar no AI Drive | `02a15f69-fa8c-4332-b148-8386bf1c2a33` |

O SHA-256 **não** é escrito aqui de propósito: se estivesse, o próprio Dropbox guardaria a prova
de si mesmo. O valor oficial mora só do lado de fora.

## Como provar adulteração

```bash
unzip -q Governanca_Dropbox_final.zip -d bundle
sha256sum Governanca_Dropbox_final.zip    # deve ser igual ao conteúdo de ANCORA.sha256
python3 restaurar_governanca.py --bundle ./bundle --apply
python3 verificar_governanca.py           # deve terminar em VERIFICADO
```

## Reancoragem (após mudança autorizada)

1. Regenere o pacote com o estado atual de `00`.
2. Suba ao AI Drive com o mesmo nome.
3. Atualize `ANCORA.sha256` no AI Drive.
4. **Nada no Dropbox precisa mudar** — é essa propriedade que faz a âncora funcionar.
