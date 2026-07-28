# Relatório de Análise de Feedbacks de Clientes Bancários

## 1. Resumo Executivo

A análise dos comentários de usuários do aplicativo bancário na Google Play Store identificou que os principais fatores de insatisfação estão relacionados à estabilidade do aplicativo, problemas de acesso, falhas em operações Pix, qualidade do atendimento para resolução de problemas e experiência de uso da interface.

Os comentários mostram que diversos usuários enfrentam dificuldades para executar operações consideradas essenciais, como acessar a conta, consultar extratos e realizar transferências via Pix. Esses problemas impactam diretamente a confiança no aplicativo e comprometem a experiência digital do cliente.

Outro padrão observado é que o banco responde à maior parte das avaliações, porém as respostas apresentam elevado grau de padronização, normalmente orientando o usuário a entrar em contato por e-mail ou canais de atendimento. Com os dados disponíveis, não é possível confirmar se os problemas relatados foram efetivamente solucionados.

### Principais prioridades para o Product Owner

1. Melhorar a estabilidade geral do aplicativo.
2. Reduzir falhas de login e autenticação.
3. Aumentar a confiabilidade das operações Pix.
4. Tornar o atendimento mais resolutivo.
5. Evoluir continuamente a experiência de navegação e desempenho da aplicação.

---

# 2. Principais Temas Identificados

| Prioridade | Tema                               | Evidências                                                                                                       | Curtidas                         | Impacto        | Possíveis Melhorias                                                                                    |
| ---------- | ---------------------------------- | ---------------------------------------------------------------------------------------------------------------- | -------------------------------- | -------------- | ------------------------------------------------------------------------------------------------------ |
| **1**      | **Instabilidade do aplicativo**    | Comentários relatando travamentos, fechamento inesperado do aplicativo, lentidão e erros durante o carregamento. | Aproximadamente **323 curtidas** | **Muito Alto** | Melhorar estabilidade, monitoramento de erros, testes de regressão e desempenho antes das publicações. |
| **2**      | **Problemas de login e acesso**    | Usuários informam dificuldades para acessar a conta, autenticação falhando e erros durante o login.              | Aproximadamente **55 curtidas**  | **Muito Alto** | Revisar fluxo de autenticação, recuperação de acesso e tratamento de mensagens de erro.                |
| **3**      | **Problemas com Pix**              | Relatos de falhas em transferências, lentidão, QR Code e indisponibilidade do serviço.                           | Aproximadamente **243 curtidas** | **Muito Alto** | Melhorar monitoramento das transações Pix e comunicação durante indisponibilidades.                    |
| **4**      | **Atendimento e suporte**          | Usuários relatam dificuldade para resolver problemas mesmo após contato com atendimento, agência ou gerente.     | Baixa recorrência de curtidas    | **Alto**       | Integrar melhor aplicativo e canais de atendimento, oferecendo acompanhamento dos chamados.            |
| **5**      | **Interface e experiência de uso** | Comentários sobre dificuldades na navegação, leitura do extrato e desempenho da interface.                       | Média                            | **Médio/Alto** | Revisar usabilidade, organização das telas e velocidade da aplicação.                                  |

---

# 3. Avaliação das Respostas do Banco

| Tema           | Avaliação                | Justificativa                                                                                                                                  |
| -------------- | ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Instabilidade  | **Parcialmente efetiva** | As respostas normalmente orientam o usuário a entrar em contato com o suporte, porém não demonstram solução imediata.                          |
| Login e acesso | **Parcialmente efetiva** | O banco solicita informações adicionais, mas não há evidências posteriores que confirmem a resolução do problema.                              |
| Pix            | **Parcialmente efetiva** | Algumas respostas informam que melhorias estão sendo realizadas, porém não é possível verificar sua efetividade pelos comentários disponíveis. |
| Atendimento    | **Não efetiva**          | Diversos usuários afirmam já ter procurado atendimento anteriormente sem sucesso, indicando baixa percepção de resolução.                      |
| Interface      | **Parcialmente efetiva** | O banco agradece as sugestões e informa que serão consideradas em futuras versões, porém sem confirmação de implementação.                     |

> **Observação:** Não é possível confirmar a efetividade definitiva das respostas porque a base não contém acompanhamento posterior do mesmo usuário.

---

# 4. Principais Insights

## 4.1 Estabilidade é o principal problema

A maior parte das reclamações está relacionada à estabilidade do aplicativo, incluindo travamentos, lentidão e falhas durante a utilização.

**Impacto para o negócio**

- Redução da confiança no aplicativo.
- Aumento da frustração dos usuários.
- Maior volume de contatos no suporte.
- Potencial aumento da evasão para concorrentes.

---

## 4.2 Funcionalidades críticas possuem maior impacto

Problemas de login e Pix aparecem entre os temas mais relevantes.

Essas funcionalidades representam a principal razão de uso do aplicativo bancário e, quando falham, impedem completamente a realização das operações financeiras.

---

## 4.3 Comentários com mais curtidas representam problemas coletivos

Os comentários que receberam maior quantidade de curtidas normalmente descrevem falhas técnicas compartilhadas por diversos usuários.

Isso sugere que a quantidade de curtidas pode ser utilizada como um indicador complementar de priorização no backlog do produto.

---

## 4.4 Atendimento não transmite sensação de resolução

Embora o banco responda grande parte das avaliações, os usuários frequentemente demonstram insatisfação com o direcionamento para canais externos de atendimento.

Isso indica oportunidade para tornar o processo de suporte mais integrado ao próprio aplicativo.

---

## 4.5 Há oportunidades de melhoria na experiência do usuário

Diversos comentários sugerem dificuldades relacionadas à navegação, leitura de informações e organização da interface.

Mesmo quando não impedem o uso do aplicativo, esses problemas contribuem para uma experiência menos satisfatória.

---

# 5. Oportunidades de Melhoria

## Curto Prazo

- Corrigir bugs recorrentes.
- Melhorar estabilidade do aplicativo.
- Revisar mensagens de erro.
- Melhorar comunicação durante indisponibilidades.
- Priorizar correções em funcionalidades críticas.

---

## Médio Prazo

- Revisar o fluxo completo de login.
- Melhorar recuperação de acesso.
- Aprimorar a experiência das operações Pix.
- Disponibilizar acompanhamento de chamados dentro do aplicativo.

---

## Longo Prazo

- Evoluir continuamente a experiência do usuário.
- Implantar monitoramento proativo de falhas.
- Utilizar análises automáticas de comentários para priorização do backlog.
- Criar indicadores de satisfação por funcionalidade.

---

# 6. Ideias Inspiradas em Boas Práticas do Mercado

Sem afirmar que um banco específico utiliza determinada solução, algumas práticas observadas em aplicativos financeiros podem servir como referência:

## Status dos serviços

Exibir em tempo real o funcionamento de serviços como:

- Pix
- Login
- Pagamentos
- Investimentos

---

## Mensagens de erro inteligentes

Substituir mensagens genéricas por mensagens que expliquem:

- o que aconteceu;
- por que ocorreu;
- como resolver;
- quando tentar novamente.

---

## Envio automático de diagnóstico

Permitir que o usuário envie automaticamente informações técnicas quando ocorrer uma falha, reduzindo o tempo necessário para investigação.

---

## Melhor visualização do extrato

- Categorizar transações.
- Melhorar descrições.
- Adicionar filtros.
- Destacar movimentações recentes.

---

## Acompanhamento de chamados

Disponibilizar no próprio aplicativo:

- andamento do atendimento;
- histórico;
- prazo estimado;
- notificações sobre atualizações.

---

## Monitoramento contínuo

Implementar monitoramento automático para identificar:

- aumento na taxa de erros;
- falhas após novas versões;
- problemas específicos por dispositivo;
- impacto de atualizações.

---

# 7. Recomendações para o Product Owner

## Prioridade Alta

- Resolver problemas de estabilidade.
- Corrigir falhas de login.
- Garantir disponibilidade do Pix.

---

## Prioridade Média

- Melhorar atendimento digital.
- Aprimorar mensagens de erro.
- Evoluir usabilidade do aplicativo.

---

## Prioridade Baixa

- Implementar melhorias visuais.
- Ajustar detalhes de navegação.
- Incorporar sugestões de personalização.

---

# 8. Limitações da Análise

Esta análise foi realizada exclusivamente com base nos dados fornecidos.

As conclusões respeitam as seguintes limitações:

- Não foram utilizadas informações externas.
- Não foram inferidas causas não mencionadas pelos usuários.
- Não há confirmação de que os problemas relatados foram resolvidos posteriormente.
- A classificação temática foi realizada a partir do conteúdo textual disponível.
- A efetividade das respostas do banco não pode ser confirmada sem acompanhamento dos usuários.

---

# Conclusão

Os comentários analisados demonstram que os principais desafios do aplicativo concentram-se em funcionalidades essenciais para a experiência bancária digital.

A estabilidade do aplicativo, o acesso à conta e a confiabilidade das operações Pix representam os temas de maior prioridade, tanto pela recorrência dos relatos quanto pelo impacto potencial na satisfação do cliente.

Embora o banco responda à maior parte das avaliações, há oportunidades para tornar essas respostas mais resolutivas e reduzir a necessidade de encaminhamento para canais externos.

Para a equipe de Produto, recomenda-se priorizar correções que afetem funcionalidades críticas, utilizar a recorrência dos comentários e a quantidade de curtidas como indicadores de priorização e incorporar o monitoramento contínuo do feedback dos usuários como parte do processo de evolução do aplicativo.
