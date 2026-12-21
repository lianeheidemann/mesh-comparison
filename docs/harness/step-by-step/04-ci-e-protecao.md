# 04 — CI, revisão e proteção de branches

O CI transforma os testes em regras aplicadas pelo repositório. Crie o workflow assim que houver um comando de teste.

## Passos

1. Criar o repositório remoto, modelos de issue e PR e um workflow que rode em pull requests.
2. Declarar versões, usar permissões mínimas e não expor tokens em comandos, logs ou arquivos.
3. Rodar lint → testes rápidos → smoke → integração. Separar testes lentos e documentar o que o CI **não** verifica.
4. Abrir um PR pequeno e confirmar que uma falha de teste aparece como erro.
5. Proteger a branch principal: exigir PR, verificações e revisão, e impedir push direto. Isso é configurado no GitHub e depende do plano.
6. Usar o nome real dos jobs ao torná-los obrigatórios. Revisar as permissões do `GITHUB_TOKEN` e os eventos que executam código não confiável.
7. Definir rollback e revisão para dependências, algoritmos, migrações e segurança.
8. Permitir que o agente proponha PRs, mas não que aprove a própria mudança.

## Exemplo mínimo em Python

```yaml
# CI mínimo ilustrativo para projetos Python; ajuste dependências e runners.
name: CI
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: python -m pip install -e ".[dev]"
      - run: ruff check .
      - run: pytest -q
```

O comando `.[dev]` exige um pacote Python com esse extra definido.

**No Mesh Comparison:** o [workflow](../../../.github/workflows/ci.yml) usa Conda e roda a instalação, com `pip install -e . --no-deps`, e as verificações na pasta `code/`. Não use o `environment-lock.yml`, feito para Windows, no runner Linux.

## Critérios de aceite

- [ ] O PR executa as verificações, e uma falha bloqueia a integração.
- [ ] Nome e status das verificações foram conferidos em uma execução real.
- [ ] Proteção e revisão estão configuradas e testadas no GitHub.
- [ ] O CI usa permissões mínimas e logs sem segredos.
- [ ] Há procedimento de rollback e diagnóstico de falhas.

**Referências:** [GitHub Actions](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) e [proteção de branch](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule).

**Próxima etapa:** [05 — Ciclo de agente](05-ciclo-assistido-e-seguranca.md)
