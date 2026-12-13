# BACKUP — Inventários Genspark (INV-PROV-1.0)

**Gerado por:** Genspark Super Agent (Genspark AI)  
**Gerado em:** 2026-11-07 14:25 -04:00 (America/Campo_Grande)  
**Arquivos no pacote:** 45  
**Tamanho:** 3,7 MB

## Por que existe

Cópia de recuperação dos inventários feitos no Genspark, para que o trabalho não dependa do acesso à conta Genspark. Autossuficiente: contém planilhas, CSVs, blocos de procedência, skills empacotadas, scripts-fonte e as coletas brutas em JSON.

## Como restaurar

1. Baixe a pasta inteira deste drive.
2. Confira a integridade: `sha256sum -c SHA256SUMS.txt` (Linux/macOS) ou `certutil -hashfile <arquivo> SHA256` (Windows).
3. As planilhas em `planilhas/` abrem direto no Excel/LibreOffice.
4. Para regerar qualquer planilha sem recoletar: `python3 scripts/inventariar-<fonte>/inventario_<fonte>.py --from-json coletas/<fonte>_tree.json`.
5. As skills em `skills/` são instaláveis (arraste para o Genspark ou descompacte).

## Números de referência (para comparar com outras LLMs)

| Fonte | Métricas |
|---|---|
| **Dropbox** | 632 entradas / 568 arquivos / 64 pastas / 445.678.600 B |
| **Google Drive** | 943 / 878 / 65 / 1.795.568.116 B |
| **GitHub** | 4 repos / 54 arquivos / 67 commits |
| **Notion** | 277 objetos / 37 sem título (piso) |
| **Box** | 195 / 159 / 36 / 6.700.246 B |

## Conteúdo

- `coletas/box_tree.json` — 68001 B — `500a5995360db266…`
- `coletas/dbx_live.json` — 353978 B — `c4dce4059bb8d8ec…`
- `coletas/drive_live.json` — 401623 B — `27180b9309da4ee6…`
- `coletas/drive_tree_live.json` — 413039 B — `88420d00dc6a1466…`
- `coletas/github_tree.json` — 29049 B — `cbce84941f5b48fd…`
- `coletas/notion_full.json` — 41692 B — `29f96b23452fcffa…`
- `coletas/notion_tree.json` — 123677 B — `62a112c33c391ac7…`
- `csv/Inventario_Box_2026-11-07.csv` — 82441 B — `ac30c81abe72b8b1…`
- `csv/Inventario_Dropbox_2026-11-07.csv` — 335282 B — `2845baef18a7b56c…`
- `csv/Inventario_Dropbox_Completo_2026-11-07.csv` — 219315 B — `b9f821e99e4fd1da…`
- `csv/Inventario_GitHub_2026-11-07.csv` — 13551 B — `0afb96c04cc8e369…`
- `csv/Inventario_GoogleDrive_2026-11-07.csv` — 464821 B — `b110aca662f295ff…`
- `csv/Inventario_Notion_2026-11-07.csv` — 106358 B — `de6be7738af01241…`
- `planilhas/Inventario_Box_2026-11-07.xlsx` — 41557 B — `9faa629925b3646b…`
- `planilhas/Inventario_Dropbox_2026-11-07.xlsx` — 90697 B — `4f8af670d29df6f2…`
- `planilhas/Inventario_Dropbox_Completo_2026-11-07.xlsx` — 73965 B — `61156c1b5741760f…`
- `planilhas/Inventario_GitHub_2026-11-07.xlsx` — 22856 B — `f1fa5666f924f205…`
- `planilhas/Inventario_GoogleDrive_2026-11-07.xlsx` — 169987 B — `c87ab0caecf22713…`
- `planilhas/Inventario_Mestre_4_Fontes_2026-11-07.xlsx` — 106089 B — `84f2d64b41aaada1…`
- `planilhas/Inventario_Mestre_4_Fontes_FINAL_2026-11-07.xlsx` — 126474 B — `715b05bee0cdfc0f…`
- `planilhas/Inventario_Mestre_4_Fontes_v2_2026-11-07.xlsx` — 120823 B — `8ddfb3bbc931dbb5…`
- `planilhas/Inventario_Notion_2026-11-07.xlsx` — 40983 B — `0212de8f47941082…`
- `procedencia/Inventario_Box_2026-11-07.provenance.json` — 2221 B — `28c82443a76adf6f…`
- `procedencia/Inventario_Dropbox_2026-11-07.provenance.json` — 1351 B — `219e0dd96665bd51…`
- `procedencia/Inventario_GitHub_2026-11-07.provenance.json` — 1973 B — `f1fe6d1e66d05dbf…`
- `procedencia/Inventario_GoogleDrive_2026-11-07.provenance.json` — 2148 B — `1a1275ffc1ceca5f…`
- `procedencia/Inventario_Notion_2026-11-07.provenance.json` — 2199 B — `77294f516984df55…`
- `scripts/inventariar-box/inventario_box.py` — 16293 B — `9fb1630cf32339d7…`
- `scripts/inventariar-box/provstd.py` — 5589 B — `49af5ce77c4b1957…`
- `scripts/inventariar-drive/inventario_drive.py` — 17629 B — `ad36ac0357ec08e1…`
- `scripts/inventariar-drive/provstd.py` — 5589 B — `49af5ce77c4b1957…`
- `scripts/inventariar-dropbox/build_dropbox_inventory.py` — 10843 B — `2d4e34ab13ad2640…`
- `scripts/inventariar-dropbox/dropbox_live.py` — 2654 B — `4e43d31e4df2f197…`
- `scripts/inventariar-github/build_github_inventory.py` — 7734 B — `c3f8369ffc55cf54…`
- `scripts/inventariar-github/github_tree.py` — 3864 B — `5e6a83610b5fefa0…`
- `scripts/inventariar-github/inventario_github.py` — 18557 B — `2d1c8e8bda44c66c…`
- `scripts/inventariar-github/provstd.py` — 5589 B — `49af5ce77c4b1957…`
- `scripts/inventariar-notion/inventario_notion.py` — 19278 B — `b123e2bc3f4e0c19…`
- `scripts/inventariar-notion/provstd.py` — 5589 B — `49af5ce77c4b1957…`
- `skills/inventariar-box.skill` — 10752 B — `30cc6205304440eb…`
- `skills/inventariar-comparar-dois-drives.skill` — 11841 B — `4330878cf8133747…`
- `skills/inventariar-drive.skill` — 11109 B — `20a0018a227c182e…`
- `skills/inventariar-dropbox.skill` — 8106 B — `daddf4f709ee51bc…`
- `skills/inventariar-github.skill` — 16086 B — `9fb8a3d623eaa55a…`
- `skills/inventariar-notion.skill` — 12155 B — `9abc548316e6ee55…`