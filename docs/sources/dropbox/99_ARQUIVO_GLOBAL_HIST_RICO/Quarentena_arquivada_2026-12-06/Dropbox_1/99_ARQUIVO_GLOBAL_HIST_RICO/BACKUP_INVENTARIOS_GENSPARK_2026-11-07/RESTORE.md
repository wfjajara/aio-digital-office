# RESTORE — Inventarios Genspark (INV-PROV-1.0)

Gerado por: Genspark Super Agent (Genspark AI) | 2026-11-07 14:35 -04:00

## Onde esta o backup completo

Google Drive -> pasta "BACKUP — INVENTARIOS GENSPARK — 2026-11-07"
  47 arquivos: planilhas XLSX, CSVs, procedencia JSON, skills, scripts e coletas brutas.
  Integridade: sha256sum -c SHA256SUMS.txt

Box -> 28 partes .b64 (BACKUP-INVENTARIOS-zip.partNN.b64) na raiz.
  Sao o ZIP completo em base64. Reconstrucao:
    cat BACKUP-INVENTARIOS-zip.part*.b64 > all.b64
    base64 -d all.b64 > backup_inventarios.zip
    unzip backup_inventarios.zip

Dropbox -> pasta "/BACKUP INVENTARIOS GENSPARK 2026-11-07"
  Copia em texto: manifesto, checksums e blocos de procedencia.
  A API de texto do Dropbox nao aceita binario; o ZIP completo esta no Drive e no Box.

## Numeros de referencia (para comparar com outras LLMs)

Dropbox      632 entradas / 568 arquivos / 64 pastas / 445.678.600 B
Google Drive 943 / 878 / 65 / 1.795.568.116 B
GitHub       4 repos / 54 arquivos / 67 commits
Notion       277 objetos / 37 sem titulo (PISO, nao total)
Box          195 / 159 / 36 / 6.700.246 B

## Regerar uma planilha sem recoletar

python3 scripts/inventariar-<fonte>/inventario_<fonte>.py --from-json coletas/<fonte>_tree.json
