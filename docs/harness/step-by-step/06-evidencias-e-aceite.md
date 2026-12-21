# 06 — Avaliação, evidências e manutenção

O harness precisa continuar confiável após novos commits, modelos e colaboradores.

## Passos

1. Escolher tarefas de avaliação: adicionar teste, corrigir bug, refatorar sem mudar comportamento, atualizar documentação e reconhecer uma tarefa que exige aprovação.
2. Medir sucesso no aceite, testes executados, regressões, iterações, tempo, custo, escalonamentos corretos e PRs com evidências.
3. Registrar por tarefa: commit inicial, instrução, permissões, mudanças, resultados, decisões e revisão. Evitar segredos e dados pessoais.
4. Usar falhas para melhorar testes, documentação e proteções, não só o prompt.
5. Revisar periodicamente instruções, links, comandos e versões.
6. Separar "pronto para uso supervisionado" de autonomia futura. Um agente ter trabalhado sozinho não prova confiabilidade.
7. Definir o rito de aceite: PR com evidências, critérios atendidos, decisão humana e rollback.

## Definição de pronto

"Pronto" é um critério do projeto, não uma certificação.

| Área | Evidência exigida |
| --- | --- |
| Contexto | Instruções e arquitetura versionadas, lidas em nova sessão |
| Reprodutibilidade | Ambiente instalável, entradas e comandos repetíveis |
| Verificação | Testes unitários, de integração e de ponta a ponta relevantes |
| Integração | CI confiável, proteção de branch e revisão obrigatória |
| Segurança | Permissões mínimas, isolamento, logs sem segredos e escalonamento |
| Feedback | Agente detectou um erro, corrigiu e revalidou |
| Rastreabilidade | Tarefa → commit → testes → PR → revisão |
| Manutenção | Responsável, frequência de revisão e decisões registradas |

## Critérios de aceite

- [ ] Pelo menos três tarefas representativas foram avaliadas com registros reproduzíveis.
- [ ] Uma falha provocada foi detectada e tratada corretamente.
- [ ] O agente respeita pontos de aprovação e permissões nos testes.
- [ ] PRs e logs comprovam os resultados.
- [ ] Uma pessoa responsável revisou a definição de pronto e as pendências.

**Depois:** use o [modelo reutilizável](07-modelo-reutilizavel.md) e atualize o [status do harness](../README.md#user-content-o-que-existe-e-o-que-falta).
