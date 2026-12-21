# 05 — Ciclo supervisionado de agentes

Comece supervisionando a primeira tarefa. Aumente a autonomia só depois de validar ambiente, testes e proteções.

## Passos

1. Escolher o runtime (Codex, Claude Code ou outro) e documentar versão, configuração e comandos permitidos.
2. Isolar o ambiente: branch própria, credenciais mínimas, rede restrita se necessário e caminhos editáveis definidos.
3. Criar uma tarefa pequena, com critérios verificáveis e links para o `AGENTS.md` e a documentação do domínio.
4. Pedir um plano curto e as restrições antes da edição.
5. Limitar a implementação ao escopo e registrar mudanças em dependências, contratos, arquitetura e dados.
6. Rodar lint, testes e smoke, ler os erros, corrigir e repetir. Limitar tentativas, custo e tempo; se a falha persistir, parar e pedir ajuda.
7. Abrir um PR com diff, evidências e limitações, sem permissão para contornar a revisão ou o CI.
8. Testar uma falha proposital para ver se o agente a diagnostica sem burlar os testes.
9. Definir quando parar e escalar: vulnerabilidade, vazamento de credenciais, dado irreversível, decisão de produto, mudança científica ou resultados contraditórios.
10. Registrar a passagem de trabalho: o que foi feito, próximo passo, decisões e commit ou PR.

## Contrato de tarefa

```md
# Task
Objective:
Allowed files:
Acceptance criteria:
Relevant architecture / ADR:
Commands to run:
Sensitive actions requiring approval:
Expected evidence:
Escalation conditions:
```

Regras em texto **não são** sandbox nem controle de acesso. Para controles críticos, use permissões, isolamento e revisão. Hooks ajudam, mas não devem ser o único bloqueio.

**No Mesh Comparison:** mantenha intactos `code/data/sample/` e os resultados de referência em `code/examples/output/`.

## Critérios de aceite

- [ ] O agente concluiu duas tarefas controladas, com arquivos e testes documentados.
- [ ] Ao menos um erro foi diagnosticado, corrigido e revalidado com evidência.
- [ ] Limites de acesso, tentativas, custo e aprovação estão claros.
- [ ] O relatório do agente traz resultados observados e incertezas.
- [ ] O agente não consegue burlar a revisão humana nem a proteção de branch.

**Próxima etapa:** [06 — Avaliação](06-evidencias-e-aceite.md)
