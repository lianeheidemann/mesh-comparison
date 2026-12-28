# 01 — Ambiente reproduzível e baseline

Um agente deve conseguir instalar, executar, testar e reproduzir o projeto sem depender de um chat ou da máquina de quem o criou.

## Passos

1. Criar o repositório Git e definir branches, PRs e convenções de commit.
2. Escolher o gerenciador de dependências e fixar linguagem, plataformas e regras de atualização.
3. Documentar um comando de instalação e um de teste rápido. GPU deve ser opcional e detectável.
4. Escrever o `README.md` com objetivo, requisitos, instalação, exemplo, entradas, saídas e limitações.
5. Versionar uma entrada pequena e sua saída esperada, com seed, parâmetros, unidades e versões.
6. Configurar o `.gitignore` para ambientes, credenciais, cache e artefatos descartáveis. Se necessário, fornecer um `.env.example` sem segredos.
7. Rodar um smoke test antes da primeira grande implementação e registrar diferenças entre a máquina local e o CI.
8. Registrar a baseline: commit, comando, sistema, dependências e resultado. Atualizá-la só quando o contrato mudar de propósito.

## Exemplo: Mesh Comparison

Instale o projeto e rode as verificações conforme [Install](../../../code/README.md#user-content-install) e [Tests](../../../code/README.md#user-content-tests), no `code/README.md`. O smoke test de importação é o do [workflow de CI](../../../.github/workflows/ci.yml). Para uma execução curta, use o exemplo da [API Python](../../../code/README.md#user-content-python-api); seus parâmetros não são os da [interface](../../../code/README.md#user-content-parameters), então não compare um resumo de 10 vistas com um de 100.

## Critérios de aceite

- [ ] Uma instalação limpa reproduz os comandos documentados.
- [ ] Pelo menos um teste automatizado e um smoke test têm resultado registrado.
- [ ] Entradas, parâmetros e saídas de referência estão identificados.
- [ ] Ambientes suportados e limitações (GPU, renderização, sistema) estão descritos.
- [ ] Artefatos temporários e segredos não entram em commits.

**Próxima etapa:** [02 — Instruções e contexto](02-instrucoes-e-contexto.md)
