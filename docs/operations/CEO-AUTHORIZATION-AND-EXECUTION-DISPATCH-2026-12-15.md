# Registro de autorização e despacho executivo — 2026-12-15

## Identificação
- Projeto: AIO DIGITAL OFFICE
- Frente: Gestão, governança e continuidade operacional
- Repositório: `wfjajara/aio-digital-office`
- Data: 2026-12-15
- Autoridade final: CEO
- Referência do despacho técnico: [GitHub Issue #50](https://github.com/wfjajara/aio-digital-office/issues/50)
- Backlog de referência: [docs/operations/backlog.md](./backlog.md)

## Decisão expressa do CEO
O CEO autorizou a execução imediata segundo a seguinte divisão:

1. **Documentação:** ChatGPT está autorizado a resolver diretamente as pendências documentais, preservando histórico, fontes, IDs, versões e evidências.
2. **Parte técnica:** toda pendência técnica deve ser encaminhada ao Orca Dev, que deverá acionar o agente OpenCode para execução.
3. **Autonomia:** o OpenCode pode executar etapas técnicas reversíveis, testes e correções em branches isoladas sem solicitar aprovação para cada microetapa.
4. **Prestação de contas:** cada item deve ter evidência e status separados: PROPOSTO, IMPLEMENTADO, TESTADO e VERIFICADO.

## Escopo técnico encaminhado
O despacho #50 solicita reconciliação do backlog e execução priorizada de:
- Segurança e Risk, incluindo auditoria SEC-06, PRs #45, #48 e #49, issue #47 e controles administrativos verificáveis.
- Arquitetura e correspondência dos 14 módulos M01–M14.
- Indicadores e modelo de maturidade, incluindo 210 células, 98 scorecards, 490 critérios e IMIC-001.
- Engenharia, CI, workflows, testes, licenças, observabilidade e continuidade.
- Identificação e remoção dos bloqueadores concretos do MVP.

A quantidade de atividades e seus estados precisam ser reconciliados com o backlog e com evidências atuais; não presumir que números ou estados de relatórios anteriores ainda sejam atuais.

## Limites da autorização
A autorização não inclui:
- merge de PRs ou alterações diretas em `main` para correções técnicas;
- deploy ou publicação em produção;
- sincronização externa, upload para Dropbox, promoção de documentos/candidates ou publicação de dados;
- exclusão, movimentação, reorganização ou sobrescrita de fontes e registros;
- leitura, criação, rotação ou alteração de secrets, credenciais, permissões administrativas ou integrações externas;
- gastos ou contratação de serviços.

Quando uma correção depender de qualquer ação restrita, o executor deve preparar diagnóstico, evidências e plano, interrompendo-se antes da ação.

## Critério de conclusão
O backlog só poderá ser declarado encerrado quando cada atividade estiver:
- concluída com evidência; ou
- explicitamente classificada como BLOQUEADA / AGUARDANDO TERCEIRO, com motivo, dependência, responsável e próxima ação.

Não equiparar encaminhamento a execução, implementação a teste, teste a verificação, nem aprovação a sincronização.

## Estado deste registro
- Decisão do CEO: **APROVADA**.
- Despacho técnico no GitHub: **CRIADO** — Issue #50.
- Recebimento pelo Orca: **NÃO CONFIRMADO**.
- Execução pelo OpenCode: **NÃO CONFIRMADA**.
- Documentação salva neste repositório: **IMPLEMENTADA** por este commit.
- Sincronização com Notion: **NÃO REALIZADA**; a conexão disponível rejeitou o parâmetro de versão exigido nas instruções do usuário, portanto nenhum write no Notion foi tentado.

## Próxima ação
Orca Dev deve confirmar recebimento da Issue #50, acionar OpenCode e retornar matriz de execução com evidências. ChatGPT deve continuar a resolução documental a partir do backlog e dos documentos existentes, sem duplicar fontes.
