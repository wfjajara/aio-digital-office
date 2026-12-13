# Arquitetura Documental Mestre Oficial — AIO Money

## Controle do documento

| Campo | Registro |
|---|---|
| Projeto | AIO Money |
| Código permanente | `ADM-ARQ-001` |
| Família | Administração e Governança Documental |
| Tipo | Arquitetura documental mestre |
| Versão | 1.0 |
| Data-base | 06/09/2026 |
| Status documental | **Aprovado e vigente** |
| Autoridade documental | **Máxima autoridade documental estrutural** |
| Documento superior direto | Não se aplica |
| Registro canônico relacionado | `ADM-REG-001` — Registro Mestre Documental Oficial |
| Idioma canônico | PT-BR |
| Paridade EN | **PENDENTE — obrigação explícita de sincronização em até 24h** |
| Implementação | Aplicação documental imediata |
| Escopo | Todo o acervo oficial AIO Money / Ecossistema AIO |

## 1. Finalidade

Esta arquitetura define a estrutura de autoridade, identidade, dependência, versionamento, materialização, sincronização e preservação histórica do acervo oficial do AIO Money.

Ela não substitui o conteúdo dos documentos específicos. Sua função é determinar **quem tem autoridade sobre o quê**, como os documentos se relacionam e qual registro deve prevalecer quando houver conflito de localização, título, versão ou representação.

## 2. Ordem de autoridade

Em caso de conflito documental, prevalece a seguinte ordem:

1. decisão expressamente aprovada e registrada em instrumento oficial de governança;
2. `ADM-ARQ-001` — Arquitetura Documental Mestre Oficial;
3. `ADM-REG-001` — Registro Mestre Documental Oficial;
4. documento canônico específico do tema;
5. `DOC-00` — Índice Mestre e as Visões Oficiais;
6. guias, mapas e artefatos auxiliares;
7. pesquisas, rascunhos e históricos sem vigência.

## 3. Regra de identidade permanente

Cada unidade documental deve possuir identidade estável. Código permanente não deve ser reutilizado para outro objeto.

Título, pasta, formato e versão podem evoluir sem alterar a identidade do documento.

## 4. Regra de superior direto

Cada documento canônico possui no máximo **um superior direto**.

Relações adicionais devem ser registradas separadamente como:

- dependência;
- documento relacionado;
- derivado;
- representação;
- substituto;
- histórico.

As três Visões Oficiais — Macro, Detalhada e Inventário — possuem `ADM-ARQ-001` como superior direto e `ADM-REG-001` como fonte canônica de controle.

## 5. Registro Mestre

`ADM-REG-001` controla oficialmente existência, versão, status, localização, dependências, sincronização e materialização do acervo.

O RMD não substitui documentos específicos; ele declara qual unidade é vigente e qual estado documental deve ser considerado oficial.

## 6. Índice Mestre

`DOC-00` é instrumento de navegação e síntese. Ele **não é a raiz da autoridade documental** e não pode contradizer `ADM-ARQ-001` nem `ADM-REG-001`.

Sua função é orientar leitura, localização e compreensão do acervo oficial.

## 7. Sequência principal 00–16

A sequência principal oficial permanece `00–16`. Ela organiza leitura e navegação, não redefine a hierarquia de autoridade.

O Documento 16 — Decisões — integra oficialmente a sequência principal e permanece sujeito ao RMD e à governança de decisões.

## 8. Visões Oficiais

A família de Visões Oficiais utiliza códigos permanentes:

- `AIO-VIS-MAC-001` — Visão Macro;
- `AIO-VIS-DET-002` — Visão Detalhada;
- `AIO-VIS-INV-003` — Visão de Inventário.

As visões representam e sintetizam o acervo; não substituem fontes canônicas específicas.

## 9. Representações e formatos

Markdown é a fonte editável padrão quando aplicável. HTML, PDF, mapas e outras representações não criam automaticamente um novo documento.

Uma representação derivada não pode superar a autoridade da fonte canônica que representa.

## 10. Versionamento e histórico

Toda alteração relevante deve:

1. incrementar versão;
2. registrar data e natureza da alteração;
3. preservar a versão substituída;
4. atualizar referências cruzadas aplicáveis;
5. realizar readback do artefato publicado.

Versões substituídas devem ser preservadas no histórico e nunca confundidas com a fonte vigente.

## 11. Paridade PT-BR ↔ EN

PT-BR é a fonte de autoridade para preparação e atualização da versão inglesa.

Toda criação ou alteração canônica em PT-BR gera obrigação de paridade EN em até 24 horas.

Paridade significa equivalência semântica, não tradução literal. Enquanto a versão EN não tiver sido materializada e auditada, o estado deve ser declarado explicitamente como **PENDENTE**.

## 12. Gates documentais

Uma unidade documental só pode ser considerada fechada quando:

- identidade e código estiverem confirmados;
- superior direto estiver correto;
- versão e status estiverem coerentes no RMD;
- referências cruzadas não apresentarem conflito;
- materialização estiver comprovada;
- paridade EN estiver sincronizada ou explicitamente classificada como pendente;
- readback confirmar integridade da publicação.

## 13. Separação entre dívida documental e dívida técnica

Dívida documental trata de autoridade, identidade, versão, status, dependência, paridade, materialização e rastreabilidade.

Dívida técnica trata de implementação de software, infraestrutura, testes, performance, segurança de produto e produção.

Uma dívida técnica não deve ser usada para falsamente manter aberto um gate exclusivamente documental, e uma dívida documental não deve ser ocultada por implementação técnica bem-sucedida.

## 14. Regra-Mãe

> Não avançamos porque a próxima etapa é tecnicamente possível. Avançamos porque a etapa anterior foi construída, testada, documentada e, quando aplicável, validada.

## 15. Registro desta materialização

| Versão | Data | Alteração | Status |
|---|---|---|---|
| 1.0 | 06/09/2026 | Materialização autônoma da Arquitetura Documental Mestre a partir das regras de autoridade, identidade, superior direto, versionamento, histórico, paridade e gates já aprovadas | Aprovado e vigente |
