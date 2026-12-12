# Box archive reconciliation addendum 04

**Source:** Box  
**Box File ID:** `2610909637229`  
**Source version / hash:** See Box inventory; SHA1 preserved in reconciliation manifest  
**Observed:** 2026-12-06  
**Source status:** Registro de reconciliação documental; estado conforme fonte  
**Authority:** Original Box file remains preserved and authoritative for its own content.

---

# AIO-DOC-ARCHIVE-RECONCILIATION-001 — Addendum 04
**Data:** 2026-11-23  
**Escopo:** comprovação de paridade dos dois arquivos originais M07 TC-016 no Dropbox com suas fontes correspondentes no Box.

## 1. Evidência técnica adicional

A extração textual do Dropbox e a leitura via Dropbox Paper continuaram indisponíveis para os dois originais. Foi então usada uma verificação independente por integridade de conteúdo:

- Recuperação do conteúdo das fontes Box pelos IDs oficiais.
- Consulta read-only dos metadados e do `content_hash` nativo Dropbox dos dois originais.
- Cálculo do Dropbox Content Hash sobre os bytes UTF-8 do conteúdo Box, considerando que a extração textual Box omite a quebra de linha final. A inclusão de um único LF final restaura exatamente o tamanho de bytes registrado no Dropbox.
- Comparação do hash calculado com o `content_hash` nativo informado pelo Dropbox.

Os dois arquivos têm menos de 4 MiB. Para este tamanho, o Dropbox Content Hash é SHA-256 do SHA-256 do conteúdo integral.

## 2. Resultados

| Documento | Box File ID | Dropbox original ID | Bytes Dropbox | Bytes Box extraídos + LF | Dropbox content_hash | Resultado |
| --- | --- | --- | ---: | ---: | --- | --- |
| M07-SK-02_v0.1_TC-016-Review_2026-11-16.md | 2594905026373 | id:R0dSpLSZfuUAAAAAAAAOVw | 38.373 | 38.373 | 95e57145792fa43b22abd790a784f6d6f4ac7a3689f369f7b8b64df97d008b62 | MATCH EXATO |
| M07-SK-02_v0.1_TC-016-Review_2026-11-16_r2.md | 2594908480493 | id:R0dSpLSZfuUAAAAAAAAOVg | 39.182 | 39.182 | 22abd3e135970e1374f74053cb676de485868ca74338013e7e1b5eae9c291c43 | MATCH EXATO |

Para ambos, o hash calculado a partir do conteúdo Box (com LF final) coincidiu integralmente com o content_hash registrado no Dropbox. Não houve comparação baseada apenas em nomes, tamanhos ou aproximação textual.

## 3. Conclusão da paridade M07

- **VERIFICADO:** conteúdo dos dois originais Dropbox é byte-equivalente ao conteúdo das fontes Box correspondentes, conforme comparação de Dropbox Content Hash.
- **VERIFICADO:** identidade, localização e tamanho dos dois originais confirmados por metadados Dropbox.
- **VERIFICADO:** fontes Box recuperadas por conteúdo, com File IDs identificados.
- **PRESERVAÇÃO:** originais Dropbox e fontes Box permaneceram intocados; nenhuma alteração, movimentação, exclusão, mudança de permissão ou compartilhamento foi executado.
- **NÃO SYNCED:** a verificação de paridade não significa sincronização automática ou contínua.

## 4. Efeito no status global

O bloqueio técnico de paridade dos dois M07 foi resolvido. Os 52 pares nominais Box × Dropbox ficam com conteúdo equivalente verificado: 50 pares por comparação textual anterior e 2 pares adicionais por hash de integridade exato.

O inventário e a preservação continuam limitados aos diretórios AIO Digital Office efetivamente auditados nesta tarefa. Esta conclusão não certifica toda a conta Box/Dropbox nem repositórios externos a esses diretórios. O status de conclusão global deve respeitar o escopo de documentos obrigatórios formalmente identificado e as evidências de destino/preservação já registradas nos Addenda anteriores.

## 5. Referências

- Box M07 TC-016: https://app.box.com/file/2594905026373
- Box M07 TC-016 r2: https://app.box.com/file/2594908480493
- Dropbox TC-016 original: id:R0dSpLSZfuUAAAAAAAAOVw
- Dropbox TC-016 r2 original: id:R0dSpLSZfuUAAAAAAAAOVg
- Addendum 03 (histórico da limitação anterior): https://app.box.com/file/2610902072796

**Resultado desta etapa:** PARIDADE DOS DOIS ORIGINAIS M07 — VERIFICADA.

---

## Snapshot integrity note

This is a dated content snapshot exported from Box. It does not supersede Notion governance decisions, does not upgrade draft status, and does not imply implementation, testing, independent verification, or synchronization of the entire Box repository.
