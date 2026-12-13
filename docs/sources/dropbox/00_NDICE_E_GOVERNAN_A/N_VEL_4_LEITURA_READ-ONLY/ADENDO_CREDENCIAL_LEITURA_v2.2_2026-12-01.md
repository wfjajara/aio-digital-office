# ADENDO — CREDENCIAL_LEITURA v2.2 publicada

[NSD-ID] REG-NIVEL4-2026-12-01-AD2 · [NSD-DATA] 2026-12-01 · [NSD-AUTORIDADE] WFJA

## Ações (readback conferido)

| Ação | Caminho | file_id | bytes |
|---|---|---|---|
| Publicado (v2.2) | `.../CREDENCIAL_LEITURA — v2.2 — 2026-12-01.md` | `id:R0dSpLSZfuUAAAAAAAAPNw` | 11.074 |
| v2.1 renomeada para superada | `.../CREDENCIAL_LEITURA — v2.1 — superado 2026-12-01.md` | `id:R0dSpLSZfuUAAAAAAAAPMg` | 10.703 |

Nada apagado; a v2.1 manteve o mesmo file_id (renomeação, não recriação). v2.0 e v1.0 do conector
seguem como superados na mesma pasta.

## Normalização de formatação aplicada (sem mudança de texto)

O arquivo entregue pelo dono vinha com CRLF (266 quebras) e com dois artefatos de colagem.
Antes de publicar: converti CRLF para LF (padrão desta pasta), removi os 4 espaços de recuo da
linha 1 do título (com o recuo o `#` deixaria de ser título e viraria bloco de código no Markdown)
e removi duas linhas finais em branco com espaços. Nenhuma palavra foi alterada.

## Mudança de conteúdo em relação à v2.1

Versão 2.2 no cabeçalho e nova seção **Decisões registradas** (2026-12-01): a proposta
"autorizado leitura e gravação para gpt, genspark, openbot" foi **REJEITADA** pelo dono; o nível 4
permanece integral — todo agente LLM recebe somente leitura pelo Passo 6-alt, e a escrita fica
exclusivamente com o dono (regras 3 e 4).

## Conflito operacional a resolver (registrado, não alterado)

A v2.2 declara que o OpenBot recebe **somente leitura**. O caminho de escrita usado hoje por este
agente é o conector Dropbox do MCP, que é read-write — foi por ele que os arquivos desta pasta
foram publicados. Portanto a decisão ainda **não está aplicada**:

1. Enquanto o app `governanca-readonly-wfja` não existir e o conector de escrita não for
   restringido ou revogado, o OpenBot continua podendo escrever no Dropbox.
2. Se o nível 4 for imposto a este agente, a rotina diária perde o meio de gravar relatórios no
   Dropbox — precisa de decisão do dono sobre onde os relatórios passam a viver (ou de exceção
   explícita e registrada, como prevê a regra 4).

Nada foi alterado no conector nem na rotina por causa disso: aguarda decisão do dono.
