# 00 — Planejamento e arquitetura

Antes de pedir código a um agente, defina o que ele deve produzir, como o resultado será julgado e o que exige aprovação.

## Passos

1. **Finalidade:** o que será produzido e o que fica fora do escopo.
2. **Critérios de sucesso:** entradas, saídas, comportamento em falhas e exemplos executáveis. "Parece funcionar" não é critério.
3. **Invariantes:** regras que nenhuma mudança pode quebrar sem revisão, como definições de métricas, contratos de API e políticas de segurança.
4. **Autonomia:** só sugestões, edição supervisionada ou PR automatizado. Liste as ações proibidas, como merge sem aprovação, apagar dados ou expor segredos.
5. **Fluxo:** especificação → plano → branch isolada → alteração → testes locais → CI → PR → revisão → integração.
6. **Arquitetura mínima:** módulos, interfaces, linguagens, dependências e estratégia de testes.
7. **Fontes de verdade:** um lugar para cada informação (veja a [estrutura sugerida](07-modelo-reutilizavel.md)).
8. **Riscos:** dados pessoais, propriedade intelectual, acesso à rede, custos, limite de tentativas, logs e rollback.
9. **Primeira tarefa vertical:** uma entrada, um processamento, uma saída e um teste, para demonstrar o fluxo inteiro.

Use um runtime de agentes existente antes de pensar em construir um orquestrador.

**No Mesh Comparison:** os invariantes são os [contratos científicos](../CONTRATOS-CIENTIFICOS.md).

## Critérios de aceite

- [ ] Existe uma especificação curta com pelo menos um teste de aceitação verificável.
- [ ] Invariantes, riscos, permissões e revisão humana estão documentados.
- [ ] A estrutura inicial e a fonte de verdade de cada informação estão decididas.
- [ ] Há um fluxo para o primeiro PR e um plano de rollback.

**Próxima etapa:** [01 — Ambiente e baseline](01-auditoria-e-linha-de-base.md)
