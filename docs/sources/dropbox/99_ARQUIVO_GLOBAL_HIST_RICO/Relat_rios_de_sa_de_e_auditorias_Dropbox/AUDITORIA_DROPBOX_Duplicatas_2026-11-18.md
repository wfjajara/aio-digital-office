# Auditoria Dropbox — Duplicatas e Falsos Positivos

Data: 2026-11-18
Origem: verificação de arquivos duplicados e falsos positivos

## 1. Busca e varredura

- Busca por "(1)"/"(2)" no Dropbox retornou 50+ resultados, mas eram falsos positivos: o buscador casa o dígito em datas e versões, não o sufixo literal.
- Varredura literal com list_folder recursivo (3.101 objetos): 17 objetos com "(1)" e 0 com "(2)".

## 2. Movidos para quarentena

Destino: 98 — QUARENTENA DE RECONCILIAÇÃO/Duplicatas Conflitantes

| # | Arquivo | Origem |
|---|---------|--------|
| 1 | AIO Prop Control Plane — Local Schema Source Recovery v1.0 (1).paper | 01 — PROJETOS ATIVOS/Prop Intelligence |
| 2 | HUMANANOVA — Historical Recovery v1.0 — Strategic Scope Addendum — v1.0 (1).paper | 01 — PROJETOS ATIVOS/HUMANOVA |
| 3 | HUMANANOVA — SOP HN-03 — Acquisition & Performance Media v1.0 (1).paper | 01 — PROJETOS ATIVOS/HUMANOVA |
| 4 | HUMANANOVA — SOP HN-04 — Content & Creative Studio v1.0 (1).paper | 01 — PROJETOS ATIVOS/HUMANOVA |
| 5 | DROPBOX — Pacote CEO — Divergências de Título 59, 63 e 73 — 2026-11-06 (1).paper | 07 — ECOSYSTEM MASTER REPOSITORY |
| 6 | AIO Prop Intelligence — Base Oficial do Protótipo v1 (1).xlsx | 05 — SISTEMAS COMPARTILHADOS |

## 3. Decisão AIO Prop Intelligence xlsx

- Versão A — 4.342.289 bytes, content_hash 1a860125eb12641d1a591afa5583ca57e00deaee7cd9f4954c94808655d53069. Original em A ROTEAR — da raiz 2026-11-16; cópia "(1)" movida para quarentena.
- Versão B — 4.430.891 bytes, content_hash a89d35a4137924abb6aa54e9bb4719dccdc1fd06ad6ffb9543a6e52b0f806cf5. Mantida como canônica em 01 — Base Oficial & Evidências; cópia idêntica em placeholders-legados.
- Hashes distintos confirmam que são conteúdos diferentes, não duplicatas exatas.

## 4. Permaneceu intocado (11 objetos)

- 10 em placeholders-legados/TRIAGEM (namespaces compartilhados 13848189553, 13852197889, 13852722385, 13852982849) — sem permissão de escrita pela API.
- 1 pasta vazia Google AI Studio (1) na quarentena; original na raiz contém applet_access_history.json (2.379 bytes).

## 5. Limitações

- Conteúdo interno dos .paper (200 bytes, ponteiros) não comparado por rev.
- Extração de texto dos .xlsx falhou por limite de 6 MB do servidor; comparação feita por content_hash.
- Escolha da versão B como canônica baseada na localização em pasta oficial, não em inspeção do conteúdo.

---
Registro gerado por: OpenBot — agente dropbox
