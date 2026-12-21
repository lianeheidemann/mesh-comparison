# 07 — Modelo reutilizável para novos projetos

Copie e adapte à linguagem e à plataforma. É uma sugestão de prática, não uma norma.

## Ordem de implantação

| Momento | Ação | Evidência | Etapa |
| --- | --- | --- | --- |
| Antes do código | Escopo, invariantes, riscos, permissões e critérios | Especificação curta e revisável | [00](00-planejamento-e-arquitetura.md) |
| Primeiro commit | README, arquitetura, `AGENTS.md`, dependências e projeto mínimo | O agente localiza os comandos e explica os limites | [01](01-auditoria-e-linha-de-base.md), [02](02-instrucoes-e-contexto.md) |
| Primeira funcionalidade | Testes, ponto de entrada e resultado de referência | Execução local determinística | [03](03-testes-e-regressoes.md) |
| Primeiro PR | CI, lint, testes, modelo de PR e revisão | A verificação obrigatória detecta uma falha introduzida | [04](04-ci-e-protecao.md) |
| Primeira tarefa de agente | Branch isolada, limites, plano, testes e passagem de trabalho | PR com evidências e aprovação | [05](05-ciclo-assistido-e-seguranca.md) |
| Primeiro marco | Tarefas de avaliação e relatórios de regressão | Indicadores e pendências rastreáveis | [06](06-evidencias-e-aceite.md) |
| Evolução | Atualizar ADRs, documentação, testes e limites a cada mudança | Código, documentação e regras coerentes | [06](06-evidencias-e-aceite.md) |

## Estrutura sugerida

```text
project/
├── README.md
├── AGENTS.md
├── docs/
│   ├── architecture.md
│   ├── adr/
│   │   └── 0001-decisoes-iniciais.md
│   └── harness/
│       ├── README.md                 # Política e status
│       └── step-by-step/             # Manual de desenvolvimento
├── src/                               # Ou pacote, app/, lib/, etc.
├── tests/
│   ├── unit/
│   └── integration/
├── .github/
│   ├── workflows/ci.yml
│   └── pull_request_template.md
└── <manifesto e lock de dependências>
```

A proteção de branch é configurada no GitHub, não em um arquivo dessa árvore.

## Modelo de especificação

```md
# Nova funcionalidade / tarefa

## Problema e motivação
O que precisamos resolver e por quê?

## Entradas, saídas e invariantes
Quais formatos, contratos, condições de erro e regras são obrigatórios?

## Critérios verificáveis de aceite
- [ ] Caso válido funciona
- [ ] Caso inválido falha de forma explícita
- [ ] Teste de regressão existente continua válido
- [ ] README/ADR atualizados quando houver decisão relevante

## Execução do agente
Escopo de arquivos:
Ferramentas e permissões:
Limite de tentativas/custo:
Ações que exigem revisão:

## Evidências de entrega
Comandos executados e resultados:
Artefatos/links dos testes:
Riscos e limitações:
Link do PR e revisão:
```

Os testes e a aprovação devem ficar fora do controle do agente que escreveu o código.

**Voltar:** [índice do guia](README.md)
