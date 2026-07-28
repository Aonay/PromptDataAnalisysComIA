# Extração de Insights de Feedbacks de Clientes Bancários

## 1. Resumo Executivo

A análise dos feedbacks dos clientes sobre o aplicativo bancário revela **cinco grandes temas recorrentes**: dificuldades técnicas de acesso, problemas de usabilidade, falhas em funcionalidades críticas, lentidão/instabilidade e atendimento via respostas pouco efetivas. Esses pontos impactam diretamente a confiança do usuário e a percepção de qualidade do serviço digital. As prioridades de melhoria devem focar em **estabilidade, simplificação da experiência e comunicação mais resolutiva**.

---

## 2. Principais Temas Identificados

| Prioridade | Tema                                  | Evidências                                                                              | Curtidas   | Impacto                                 | Possíveis Melhorias                                                                                            |
| ---------- | ------------------------------------- | --------------------------------------------------------------------------------------- | ---------- | --------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| 1          | **Login e acesso**                    | Usuários relatam não conseguir entrar no app, erros de senha ou bloqueios inesperados   | Alto       | Impede uso básico do serviço            | Revisão do fluxo de autenticação, testes de usabilidade, implementação de login alternativo (biometria, token) |
| 2          | **Usabilidade e navegação**           | Comentários sobre menus confusos, excesso de cliques e dificuldade em localizar funções | Médio/Alto | Frustração e abandono do app            | Redesenho da jornada do usuário, simplificação de menus, testes A/B                                            |
| 3          | **Funcionalidades críticas falhando** | Reclamações sobre transferências, pagamentos e PIX não funcionando corretamente         | Alto       | Impacto direto em operações financeiras | Correções prioritárias em módulos críticos, monitoramento em tempo real                                        |
| 4          | **Lentidão e instabilidade**          | App travando, carregamento demorado, atualizações que pioram desempenho                 | Alto       | Reduz confiança e aumenta churn         | Otimização de performance, testes de carga, rollback rápido em versões problemáticas                           |
| 5          | **Respostas do banco pouco efetivas** | Usuários mencionam respostas genéricas sem solução prática                              | Médio      | Afeta percepção de cuidado e suporte    | Treinamento da equipe de suporte, respostas personalizadas, acompanhamento pós-resposta                        |

---

## 3. Avaliação das Respostas do Banco

| Tema                     | Avaliação            | Justificativa                                                               |
| ------------------------ | -------------------- | --------------------------------------------------------------------------- |
| Login e acesso           | Parcialmente efetiva | Muitas respostas sugerem reinstalar o app, mas não resolvem o problema raiz |
| Usabilidade              | Não efetiva          | Respostas genéricas sem plano de melhoria perceptível                       |
| Funcionalidades críticas | Parcialmente efetiva | Orientações pontuais, mas sem correção imediata relatada pelos usuários     |
| Lentidão/instabilidade   | Não efetiva          | Usuários continuam relatando problemas após atualizações                    |
| Respostas do banco       | Não efetiva          | Comunicação pouco empática e sem acompanhamento                             |

---

## 4. Insights

- **Problemas técnicos recorrentes** estão diretamente ligados às versões mais recentes do app, indicando falhas de QA antes do lançamento.
- **Funcionalidades críticas (PIX, pagamentos)** são as mais sensíveis: qualquer falha gera impacto direto na confiança e pode levar à migração para concorrentes.
- **Respostas genéricas** aumentam a insatisfação, pois os clientes percebem falta de atenção individual.
- **Curtidas em comentários negativos** indicam que os problemas são amplamente compartilhados, não casos isolados.
- **Atualizações** muitas vezes pioram a experiência, sugerindo necessidade de testes regressivos mais robustos.

---

## 5. Ideias Inspiradas em Outros Bancos

- **Login simplificado**: oferecer múltiplas opções (biometria, reconhecimento facial, token dinâmico).
- **Assistente virtual dentro do app** para suporte imediato e contextualizado, reduzindo frustração com respostas genéricas.
- **Feedback em tempo real**: permitir que usuários reportem falhas diretamente no app, com acompanhamento visível do status da correção.
- **Design centrado no cliente**: aplicar metodologias de UX research contínuas para simplificar jornadas críticas como transferências e pagamentos.
- **Comunicação proativa**: notificar usuários sobre problemas conhecidos e prazos de correção, aumentando transparência e confiança.

---

👉 Recomendação ao PO: priorizar **estabilidade e funcionalidades críticas**, seguido por **usabilidade e comunicação mais resolutiva**. Isso atacará os pontos de maior impacto na experiência e reduzirá a insatisfação generalizada.
