# 03 — Testes e regressões

Sem testes, o agente não tem um feedback confiável. Crie o primeiro teste antes de ampliar a primeira funcionalidade.

## Passos

1. Especificar entradas, saídas, erros e invariantes antes de implementar.
2. Separar testes unitários, de integração e os que dependem de GPU, rede, banco ou janela.
3. Criar um exemplo de ponta a ponta que rode sem intervenção e devolva um código de saída claro.
4. Definir tolerâncias, seeds, arredondamento e hardware. Não validar métricas científicas só pelo aspecto visual.
5. Incluir uma falha proposital para provar que o teste detecta problemas.
6. Guardar resultados de referência pequenos, com algoritmo, versão, entrada e parâmetros. Evitar os que variam com sistema ou driver.
7. Ao corrigir um erro, registrar causa, alteração e novo resultado. **Não reduzir tolerâncias nem remover testes para esconder uma regressão.**
8. Exigir testes e documentação no PR de cada funcionalidade.

## Conjunto mínimo

| Nível | Exemplo | Aprovação |
| --- | --- | --- |
| Unitário | Função pura com casos válidos e inválidos | Resultado esperado e falhas previsíveis |
| Integração | Dois componentes trocam dados | Contrato preservado |
| Smoke | Importar o módulo ou rodar um comando mínimo | Código de saída e mensagem adequados |
| Ponta a ponta | Entrada pequena até a saída final | Saída completa e verificável |
| Regressão | Repetir um caso já resolvido | Mudanças só com aceite explícito |

**No Mesh Comparison:** veja [o que é testado e o que falta validar](../../implementation/README.md).

## Critérios de aceite

- [ ] Uma funcionalidade tem teste determinístico antes ou junto com a implementação.
- [ ] Testes unitários, de integração e smoke estão separados.
- [ ] Um teste quebrado de propósito produz falha visível.
- [ ] Entradas, tolerâncias e saídas estão documentadas.
- [ ] Mudanças de contrato exigem revisão e atualização explícita da baseline.

**Próxima etapa:** [04 — CI e proteção](04-ci-e-protecao.md)
