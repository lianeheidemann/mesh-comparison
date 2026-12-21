# Referências sobre Agent Harness

Fontes de estudo para a documentação do [harness](README.md), com URLs conferidas em **18/10/2026**. Elas não indicam que suas recomendações já estejam implementadas no projeto.

## Fundamentos

| Fonte | Referência | Uso |
| --- | --- | --- |
| Anthropic | [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps) — 24/03/2026 | Separar planejamento, implementação e avaliação ([etapa 05](step-by-step/05-ciclo-assistido-e-seguranca.md)) |
| OpenAI | [Alavancando o Codex em um mundo centrado no agente](https://openai.com/pt-BR/index/harness-engineering/) — 11/02/2026 ([mesmo artigo em inglês](https://openai.com/index/harness-engineering/)) | Documentação como fonte de verdade ([etapa 02](step-by-step/02-instrucoes-e-contexto.md)) |
| Visual Studio Code / Microsoft | [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) | Diferença entre o modelo e o ambiente que o cerca |
| OpenAI Developers | [Codex as a platform: build on the open agent harness](https://developers.openai.com/blog/codex-as-a-platform) | Componentes de um harness |

## Instruções, execução e avaliação

| Fonte | Referência | Uso |
| --- | --- | --- |
| OpenAI Cookbook | [Iterating Development Workflows with Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex) | Fluxos repetíveis com validação e feedback |
| OpenAI Developers | [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) | Ajustar instruções à capacidade do modelo |
| OpenAI Cookbook | [Using PLANS.md for multi-hour problem solving](https://developers.openai.com/cookbook/articles/codex_exec_plans) | Planejar tarefas longas em etapas |
| Claude Code / Anthropic | [How Claude remembers your project](https://code.claude.com/docs/en/memory) | Organizar instruções persistentes |
| Claude Code / Anthropic | [Hooks reference](https://code.claude.com/docs/en/hooks) | Automatizar verificações; não substitui CI nem permissões |

## Integração contínua

| Fonte | Referência | Uso |
| --- | --- | --- |
| GitHub Docs | [Workflows](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) | Configurar jobs e gatilhos de CI |
| GitHub Docs | [Managing a branch protection rule](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule) | Exigir verificações e revisão |

## Complementar: IA local

| Fonte | Referência | Uso |
| --- | --- | --- |
| CanIRun.ai | [Can I run AI locally?](https://www.canirun.ai/) | Estimar se o hardware suporta um modelo local; não trata de harness |

Registre no PR ou ADR a fonte que fundamentou uma decisão e reavalie este catálogo periodicamente.
