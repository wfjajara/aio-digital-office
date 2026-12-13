# ADM-ARQ-001 — Arquitetura Documental Mestre Oficial — AIO Money

## Controle do documento

| Campo | Registro |
|---|---|
| Projeto | AIO Money |
| Código permanente | `ADM-ARQ-001` |
| Família | Administração e Governança Documental |
| Tipo | Arquitetura documental mestre |
| Versão | 1.1 |
| Data-base | 06/09/2026 |
| Status documental | **Aprovado e vigente** |
| Autoridade | **Máxima documental** |
| Documento subordinado de controle | `ADM-REG-001` — Registro Mestre Documental Oficial |
| Documento histórico subordinado | `ADM-HIS-001` — Histórico Mestre de Sugestões, Aprovações e Decisões |
| Formato canônico | Markdown |
| Fonte de materialização | Regras já aprovadas e registradas no `ADM-REG-001` vigente |

## 1. Finalidade

Esta Arquitetura define a estrutura, a hierarquia, a identidade permanente, os estados, as dependências e as regras de governança do acervo documental oficial do AIO Money. Ela não substitui o conteúdo dos documentos específicos; estabelece como o acervo deve ser controlado e como conflitos de autoridade devem ser resolvidos.

## 2. Hierarquia de autoridade documental

Em caso de conflito, aplica-se a ordem aprovada:

1. decisão expressamente aprovada e registrada em instrumento oficial de governança;
2. `ADM-ARQ-001` — Arquitetura Documental Mestre Oficial;
3. `ADM-REG-001` — Registro Mestre Documental Oficial;
4. documento canônico específico do tema;
5. Índice Mestre e visões documentais;
6. guias operacionais, mapas e artefatos auxiliares;
7. pesquisas, rascunhos e registros históricos sem força vigente.

Decisão aprovada não deve permanecer indefinidamente apenas em histórico conversacional: deve ser registrada no Histórico Mestre e incorporada ao documento canônico correspondente.

## 3. Identidade permanente

Os códigos permanentes são estáveis. Título, pasta, formato e versão podem mudar; um código permanente nunca deve ser reutilizado para outro objeto.

Padrões controlados: `ADM-XXX-NNN`, `DOC-00` a `DOC-17`, `GP-00` a `GP-99`, `VIS-TIPO-NNN`, `MAP-DOC-NN`, `GOV-MIN-YYYYMMDD-TOPIC` e identificadores transversais `M23` a `M54`.

## 4. Famílias documentais oficiais

O acervo usa as famílias oficiais `ADM`, `FND`, `PLN`, `OPE`, `TEC`, `DSG`, `DEF`, `FIS`, `NEG`, `INT`, `GOV`, `VAL`, `VIS`, `PES`, `ENT` e `HIS`, com os propósitos definidos no Registro Mestre vigente.

## 5. Estados controlados

### 5.1 Status documental

`Proposto` · `Em revisão` · `Preparado para aprovação` · `Aprovado e vigente` · `Parcialmente sincronizado` · `Substituído` · `Revogado` · `Arquivado`.

### 5.2 Status de implementação

`Não aplicável` · `Desenhado` · `Planejado` · `Em implementação` · `Implementado` · `Validado`.

### 5.3 Situação de sincronização

`Sincronizado` · `Conferência necessária` · `Atualização pendente` · `Materialização pendente` · `Paridade EN pendente` · `Corretamente arquivado`.

## 6. Estrutura canônica do acervo

A sequência principal vigente é `DOC-00` a `DOC-17`. O conjunto inclui fundação, planejamento, operação, tecnologia, design, definições, fiscal/patrimonial, monetização, decisões e o Catálogo Oficial de Componentes, Funções & Inteligência.

As visões oficiais usam os códigos `AIO-VIS-MAC-001`, `AIO-VIS-DET-002` e `AIO-VIS-INV-003`. Mapas são derivados auxiliares e não substituem documentos-fonte.

## 7. Regra de versionamento e histórico

Versões substituídas devem ser preservadas como histórico. Uma versão histórica não pode ser confundida com fonte vigente. Incremento de versão deve corresponder a mudança documental real; promoções artificiais sem delta devem ser evitadas.

## 8. Regra de sincronização e readback

Nenhuma gravação oficial é considerada concluída apenas pela intenção de escrita. Após alteração canônica, deve haver releitura e comparação entre estado esperado e estado persistido. Gates `SYNCED`, `CLOSED`, `PASS` ou equivalentes só podem ser emitidos após evidência de readback compatível com o escopo.

## 9. Regra PT-BR ↔ Native English

PT-BR permanece a fonte de autoridade para preparação e atualização do espelho em inglês. A versão EN deve preservar significado, código, versão, status, hierarquia, decisões, dependências e terminologia oficial, usando inglês técnico natural e não tradução literal que altere o conceito.

## 10. Formatos e representações

Markdown é o formato documental padrão. HTML/PDF e outras representações são derivados quando necessários. Mapas, diagramas e visões são auxiliares: devem permanecer rastreáveis ao documento-fonte e à versão de origem.

## 11. Gates de conclusão documental

O núcleo documental não deve ser declarado fechado enquanto houver blocker canônico relevante, materialização obrigatória ausente, fonte histórica confundida com fonte vigente ou divergência crítica não classificada. Pendências explicitamente fora do escopo de um gate devem permanecer visíveis, nunca ser apagadas ou inferidas como concluídas.

## 12. Regra-Mãe

> **Não avançamos porque a próxima etapa é tecnicamente possível. Avançamos porque a etapa anterior foi construída, testada, documentada e, quando aplicável, validada.**

## 13. Histórico de versão

| Versão | Data | Alteração | Status |
|---|---|---|---|
| 1.0 | 06/09/2026 | Materialização inicial da Arquitetura Documental Mestre a partir das regras aprovadas | Substituída |
| 1.1 | 06/09/2026 | Reconciliação controlada com o RMD vigente: sequência principal atualizada para `DOC-00`–`DOC-17`, preservando autoridade, identidade, versionamento, paridade e gates | **Aprovada e vigente** |
