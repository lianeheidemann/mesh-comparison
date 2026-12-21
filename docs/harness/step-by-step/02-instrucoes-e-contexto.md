# 02 — Instruções e contexto do agente

O agente precisa saber onde procurar, como trabalhar, o que não alterar sem aprovação e como provar que concluiu.

## Passos

1. Escrever um `AGENTS.md` curto na raiz: propósito, mapa dos arquivos, comandos, regras de segurança e formato do relatório.
2. Manter os detalhes em documentos próprios e apenas criar links para eles no `AGENTS.md`.
3. Documentar a arquitetura: módulos, dependências, fluxo de dados e integrações.
4. Registrar decisões importantes em ADRs: contexto, alternativas, decisão, consequências e quando reavaliar.
5. Definir acordos de trabalho: tamanho das tarefas, definição de pronto, revisão e atualização conjunta de código, testes e documentação.
6. Manter uma única fonte de regras. Se a ferramenta usar outro arquivo, faça-o apontar para o `AGENTS.md`. No Claude Code, um `CLAUDE.md` com a linha `@AGENTS.md` carrega as regras ([documentação](https://code.claude.com/docs/en/memory)).
7. Em tarefas longas, criar um plano por tarefa, com decisões e ponto de retomada, fora do `AGENTS.md`.
8. Testar sem editar: pedir ao agente que localize código, explique como testar e liste as restrições. Corrigir instruções que gerem respostas inventadas.

## Modelo de AGENTS.md

```md
# Agent instructions — <nome-do-projeto>

Before editing: read README.md, docs/architecture.md and the relevant ADRs.
Work in an isolated branch and keep changes scoped to the task.
Do not modify public contracts, data formats, security rules or scientific
methodology without explicit review.
Run the project-specific lint, tests and smoke checks documented in README.md.
Never claim tests passed unless you observed their actual output.
Report: summary, files changed, checks run/results, assumptions, limitations.
Open a pull request for human review; do not merge automatically.
```

Instruções **não substituem** a proteção real de arquivos, credenciais e branches.

**No Mesh Comparison:** as regras estão no [`AGENTS.md`](../../../AGENTS.md); [`CLAUDE.md`](../../../CLAUDE.md) e [`CODEX.md`](../../../CODEX.md) só apontam para ele.

## Critérios de aceite

- [ ] O agente localiza as fontes de verdade em uma sessão nova.
- [ ] As instruções são curtas, versionadas e coerentes com a arquitetura e o CI.
- [ ] Mudanças em contratos e domínios críticos têm regra de revisão explícita.
- [ ] Um modelo de tarefa ou PR define critérios de aceite e evidências.
- [ ] Uma tarefa só de leitura confirma que os arquivos e comandos citados existem.

**Próxima etapa:** [03 — Testes e regressões](03-testes-e-regressoes.md)
