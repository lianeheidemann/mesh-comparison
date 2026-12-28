# Agent Harness — Mesh Comparison

Um **agent harness** é a estrutura em torno de um modelo de linguagem: instruções, ferramentas, permissões, ambiente, testes, revisão e feedback. Aqui, ele serve para que mudanças feitas com Codex, Claude Code ou outro agente sejam reprodutíveis, rastreáveis e testáveis. Ele não faz parte da avaliação das malhas.

> **Estado:** instruções e contratos estão documentados. A validação científica comparativa e o ciclo supervisionado de agentes **ainda não foram demonstrados**.

## Regras do projeto

- [AGENTS.md](../../AGENTS.md): regras obrigatórias para todos os agentes. [CLAUDE.md](../../CLAUDE.md) e [CODEX.md](../../CODEX.md) só direcionam para ele.
- [Contratos científicos](CONTRATOS-CIENTIFICOS.md): referência metodológica obrigatória (CC-01 a CC-13).

O uso normal do programa é pela [interface](../../README.md#user-content-run). A API Python, o `ruff` e o `pytest` servem para desenvolvimento e testes.

## Fluxo desejável

O diagrama mostra o objetivo, não algo que já roda automaticamente. Quando um teste falha, o agente registra a falha e corrige; em caso de dúvida científica, pede uma decisão humana.

<p align="center">
  <img src="assets/fluxo-harness.svg" width="75%" alt="Fluxo desejável do Agent Harness: solicitação, agente, contexto do repositório, implementação e validação, CI, revisão humana e integração autorizada. O fluxo retorna à implementação quando há falhas.">
</p>

## O que existe e o que falta

Auditoria de arquivos e configurações feita em 18/10/2026 e atualizada em 19/10/2026. Em 21/12/2026 foram revistos só os caminhos, as instruções para agentes, o registro de uso de IA e a execução local dos testes.

✅ existe · 🟡 parcial · ❓ não verificado

| Elemento | Status | Situação |
| --- | :---: | --- |
| Documentação e arquitetura | ✅ | [Índice da documentação](../README.md) |
| Instruções para agentes | ✅ | [AGENTS.md](../../AGENTS.md); falta verificar a aplicação em tarefas reais |
| Pipelines e interface | ✅ | [Geométrico](../../code/src/meshcomparison/geometry/pipeline.py), [perceptual](../../code/src/meshcomparison/perceptual/pipeline.py) e [interface](../../code/src/meshcomparison/gui/); falta documentar um teste da janela |
| Ambiente Conda | ✅ | [environment.yml](../../code/environments/environment.yml), só PyTorch, torchvision e LPIPS têm versão fixa; falta registrar uma instalação limpa |
| Versões registradas | 🟡 | [environment-lock.yml](../../code/environments/environment-lock.yml): Windows, CPU, anterior à interface. [requirements-windows-cu128.txt](../../code/environments/requirements-windows-cu128.txt): Windows, CUDA 12.8, com a interface. Nenhum serve para Linux ou macOS |
| Lint e CI | ✅ | [Workflow](../../.github/workflows/ci.yml) em pull requests e na `main` |
| Testes | 🟡 | Aprovados localmente em 21/12/2026; faltam os cenários científicos ([detalhes](../implementation/README.md)) |
| Resultados de referência | 🟡 | [Execução de exemplo](../results/README.md); faltam hashes e comparação com o código original |
| Registro de uso de IA nos commits | ✅ | [Hook](../../.githooks/commit-msg) e [relatório](../../.github/workflows/ai-usage.yml); o hook precisa ser ativado em cada clone, como explica o [AGENTS.md](../../AGENTS.md) |
| Reprodução em outras plataformas | ❓ | Não comprovada |
| ADRs | ❓ | Não encontrados na auditoria |
| Proteção de branch e revisão obrigatória | ❓ | Configuração do GitHub não auditada |
| Permissões e limites dos agentes | ❓ | Não demonstrados |
| Ciclo de agente com erro, correção e nova validação | ❓ | Não demonstrado |
| Registro e avaliação de tarefas de agentes | ❓ | Não demonstrados |

## Próximas ações

1. Registrar uma execução de referência do código original e do atual: commits, hashes das malhas, parâmetros, dependências e resultados. No atual, usar a interface.
2. Comparar métricas e renderizações das duas versões com as mesmas entradas e parâmetros.
3. Ampliar os testes com os cenários T-01 a T-10 dos [contratos](CONTRATOS-CIENTIFICOS.md).
4. Registrar decisões em ADRs e verificar a proteção de branch, inclusive com uma falha proposital no CI.
5. Executar e registrar um ciclo supervisionado de agente, com testes e relatório de revisão.

O harness estará pronto para uso supervisionado quando atender à [definição de pronto da etapa 06](step-by-step/06-evidencias-e-aceite.md).

## Guia de implantação

O [guia passo a passo](step-by-step/README.md) explica como montar um harness em um projeto novo ou existente. As fontes estão no [catálogo de referências](REFERENCIAS.md).
