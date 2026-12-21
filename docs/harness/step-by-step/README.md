# Guia de implantação do harness

Roteiro para preparar um projeto para desenvolvimento com agentes, com exemplos do Mesh Comparison. O que este projeto já tem e o que falta está na [visão geral do harness](../README.md#user-content-o-que-existe-e-o-que-falta).

## Como usar

- **Projeto novo:** siga as etapas 00 a 06 desde o primeiro commit, começando por uma funcionalidade pequena com testes, CI e revisão.
- **Projeto existente:** faça um inventário, reaproveite o que funciona e execute só as etapas com lacunas.

## Etapas

| Etapa | Resultado |
| --- | --- |
| [00 — Planejamento](00-planejamento-e-arquitetura.md) | Escopo, critérios de aceite, invariantes e permissões |
| [01 — Ambiente e baseline](01-auditoria-e-linha-de-base.md) | Instalação reproduzível e primeira saída conhecida |
| [02 — Instruções e contexto](02-instrucoes-e-contexto.md) | `AGENTS.md`, arquitetura e ADRs |
| [03 — Testes e regressões](03-testes-e-regressoes.md) | Testes desde a primeira funcionalidade |
| [04 — CI e proteção](04-ci-e-protecao.md) | Verificações obrigatórias e revisão humana |
| [05 — Ciclo de agente](05-ciclo-assistido-e-seguranca.md) | Tarefas supervisionadas, com limites e feedback |
| [06 — Avaliação](06-evidencias-e-aceite.md) | Evidências, indicadores e manutenção |
| [07 — Modelo reutilizável](07-modelo-reutilizavel.md) | Estrutura e modelo de especificação para copiar |

## Quando uma etapa está concluída

A existência de um arquivo ou ferramenta não basta. É preciso ter:

- artefato versionado;
- uso demonstrado em ambiente controlado;
- resultado registrado;
- limites conhecidos;
- revisão humana, quando necessária.
