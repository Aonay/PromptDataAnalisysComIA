# Análise de Feedbacks de Clientes — App Bradesco (Google Play Store)

**Período analisado:** 15/07/2026 a 27/07/2026
**Base:** 1.000 avaliações (`pr_bradesco_limpo.xlsx`)
**Versões predominantes:** 4.82.0 (629 avaliações) e 4.84.0 (192 avaliações)

---

## 1. Resumo Executivo

A base analisada contém **1.000 avaliações** do app Bradesco na Google Play Store, no período de 15 a 27/07/2026, concentradas nas versões **4.82.0** (629 avaliações) e **4.84.0** (192 avaliações) — indicando uma janela pós-atualização recente. A distribuição de notas é polarizada: **49,4% dão nota 5** e **32,1% dão nota 1**, com poucas notas intermediárias, típico de apps que geram forte reação emocional (satisfação alta ou frustração alta, sem meio-termo).

Os problemas mais recorrentes e de maior impacto giram em torno de **estabilidade técnica** (lentidão, travamentos, telas em branco, erros genéricos), **falhas no fluxo de PIX** (recusas, travamentos, erros ao transferir), **ciclos de login/atualização forçada** (o app pede atualização mesmo já atualizado, ou trava no login pedindo "internet" quando a conexão está normal) e **acessibilidade** (usuários com deficiência visual relatam elementos não rotulados para leitores de tela, especialmente no fluxo de PIX). Também aparece, com menor volume mas alto engajamento (54 curtidas), um pedido explícito de **modernização da interface**.

Um achado transversal importante: **99,5% das respostas do banco seguem um modelo padronizado e automatizado (assinado "BIA")**, com texto genérico de agradecimento e, nos casos de reclamação, direcionamento para o e-mail `aplicativos@bradesco.com.br`. Não há, nos dados fornecidos, evidência de que essas respostas resultem em resolução visível dentro do próprio canal (sem confirmação de retorno do usuário).

**Prioridades sugeridas para o PO:**

1. Estabilidade/performance geral do app nas versões recentes
2. Confiabilidade do fluxo PIX
3. Correção do loop de "atualização pendente" falso-positivo
4. Acessibilidade no fluxo de PIX e extrato
5. Modernização de interface como iniciativa de médio prazo

---

## 2. Principais Temas Identificados

| Prioridade | Tema                                                                    | Evidências                                                                                                                                                                                                                                                                     | Curtidas   | Impacto                                                                                               | Possíveis Melhorias                                                                                                                                                        |
| ---------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- | ----------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1          | **Instabilidade / Lentidão / Travamentos**                              | ~113 comentários citam "trava", "lento", "instável" ou "carregando". Nota média 3,1, mas concentra os 2 comentários mais curtidos da base ("Vários travamentos... Instabilidade permanente", 215 curtidas; "sempre com problema no sistema... algo deu errado", 105 curtidas). | 334 (soma) | Alto — afeta a confiança no app como canal primário; usuários citam risco de migrar de banco.         | Investigar causas de crash/timeout nas versões 4.82.0/4.84.0; telemetria de performance por dispositivo/OS; releases com rollback mais rápido.                             |
| 2          | **PIX (falhas e restrições)**                                           | 63 menções, nota média 2,24. Casos de transferência recusada ("Não está funcionando o PIX... o dia inteiro"), erro genérico ao transferir, e bloqueios por antifraude percebidos como inconsistentes (PIX de R$5 mil aprovado, repetido em análise/rejeitado).                 | 243        | Alto — PIX é função core e crítica; falha gera prejuízo direto e frustração imediata.                 | Mensagens de erro mais claras (distinguir falha técnica de bloqueio antifraude); status de transação em tempo real; canal de contestação ágil para bloqueios de PIX.       |
| 3          | **Login / Acesso / Atualização em loop**                                | 87 menções de login/senha/acesso; 49 menções de "atualização", muitas descrevendo loop: app pede atualização mesmo já atualizado, ou a Play Store só mostra "Abrir" (não "Atualizar"). Nota média 1,80 (login) e 2,94 (atualização).                                           | 170 + 302  | Alto — bloqueia o acesso à conta por completo, gerando bloqueio total do serviço.                     | Corrigir lógica de verificação de versão (bug de comparação de versão); revisar mensagens de erro "sem internet" quando a causa real é outra; oferecer diagnóstico no app. |
| 4          | **Acessibilidade (leitores de tela / usuários com deficiência visual)** | Baixo volume (2-3 comentários), mas alto detalhamento e curtidas (23 e 10): campos do PIX não expostos ao leitor de tela, botões sem rótulo, impossibilidade de print de tela.                                                                                                 | 33         | Alto (crítico para o público afetado, risco de conformidade legal/LBI).                               | Auditoria de acessibilidade (WCAG/eMAG) focada no fluxo de PIX e extrato de cartão; testes com TalkBack/VoiceOver antes de releases.                                       |
| 5          | **Interface / Experiência de Navegação**                                | 20 menções; comentário mais curtido do grupo (54 curtidas, nota 5) pede visual "mais moderno, intuitivo, com navegação mais fluida". Outros relatam lentidão nas trocas de tela.                                                                                               | 306        | Médio-Alto — não bloqueia o uso, mas afeta percepção de modernidade e retenção frente à concorrência. | Pesquisa de UX com usuários ativos; redesign incremental com testes A/B; benchmarking de fluxos de bancos digitais concorrentes.                                           |

> **Observação:** as categorias não são mutuamente exclusivas — vários comentários (ex.: o de 215 curtidas) tocam simultaneamente em travamento, instabilidade e PIX, o que reforça que o problema técnico de fundo é comum a mais de uma frente.

---

## 3. Avaliação das Respostas do Banco

| Tema                        | Avaliação                            | Justificativa                                                                                                                                                                                         |
| --------------------------- | ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Instabilidade / Travamentos | Não efetiva / Não é possível avaliar | Respostas usam texto padrão de agradecimento genérico ("Obrigada por dividir sua opinião comigo... BIA"), sem solução ou acompanhamento visível no dado disponível.                                   |
| PIX                         | Parcialmente efetiva                 | Quando o problema é PIX específico, a resposta direciona para e-mail (`aplicativos@bradesco.com.br`) com pedido de mais dados — ação concreta, mas sem confirmação de resolução nos dados fornecidos. |
| Login / Atualização         | Parcialmente efetiva                 | Mesmo padrão de redirecionamento por e-mail, às vezes pedindo dados sensíveis como CPF por e-mail — abre um canal, mas não resolve dentro do app nem confirma prazo de resposta.                      |
| Acessibilidade              | Não é possível avaliar               | Não há registro de resposta específica aos dois comentários analisados sobre leitor de tela nos dados amostrados; sem evidência suficiente para julgar efetividade.                                   |
| Interface / UX              | Não é possível avaliar               | O comentário de maior destaque (54 curtidas) é um pedido de melhoria, não uma reclamação de defeito; resposta (se houver) segue o padrão genérico de agradecimento, sem compromisso de roadmap.       |

---

## 4. Insights

- **A polarização de notas (49% nota 5 vs. 32% nota 1) mascara problemas em análises superficiais de "nota média".** Olhar só a média (3,3) esconde que quase 1 em cada 3 usuários está fortemente insatisfeito.
- **O padrão de resposta automatizada é praticamente universal (99,5%)**, o que sugere baixo grau de triagem humana e de fechamento de loop com o cliente — um risco para a percepção de "banco não ouve o cliente", citada literalmente em um comentário ("será que não tem ninguém do Bradesco lendo essa mensagem").
- **Grande parte das reclamações críticas concentra-se nas versões mais recentes (4.82.0 e 4.84.0)**, o que é coerente com relatos de "depois da atualização piorou" — indício de regressão técnica introduzida em release recente.
- **O "falso positivo" de atualização pendente é um padrão recorrente e específico**, não apenas percepção isolada — múltiplos usuários descrevem o mesmo sintoma (app pede atualização, Play Store mostra "Abrir"), sugerindo bug de verificação de versão, não desatualização real do dispositivo.
- **Acessibilidade aparece pouco em volume, mas com alta qualidade de evidência** (relatos técnicos detalhados, uso de termos como "leitor de tela", "rótulo de botão"), o que costuma indicar usuários engajados tentando ajudar a equipe a corrigir — sinal de oportunidade de baixo custo/alto retorno reputacional.
- **Dados insuficientes** para avaliar taxa de resolução real: a base não contém indicação de que o usuário tenha retornado após a resposta do banco, nem SLA de atendimento por e-mail, portanto qualquer afirmação sobre "efetividade real" além do texto da resposta seria especulativa.

---

## 5. Ideias Inspiradas em Outros Bancos

Sem afirmar que uma instituição específica usa exatamente estas soluções, práticas comuns no mercado de bancos digitais que endereçam os problemas identificados incluem:

- **Status de transação PIX em tempo real com diagnóstico de causa** (rede, antifraude, limite, servidor), reduzindo a ambiguidade da mensagem "erro genérico".
- **Canal de suporte in-app com chat humano escalável**, evitando que o cliente precise sair do app para e-mail em casos urgentes (ex.: bloqueio de conta, falha em transferência).
- **Modo "diagnóstico de conexão" no próprio app**, que verifica se o problema é do servidor do banco ou do dispositivo antes de exibir "sua internet está lenta" — mensagem citada como frustrante por parecer culpar o usuário sem comprovação.
- **Testes de acessibilidade automatizados no pipeline de release** (verificação de rótulos ARIA/contentDescription antes de publicar), prática de maturidade em times de produto financeiro.
- **Página de status público do app** (uptime/incidentes), permitindo ao usuário verificar se a instabilidade é conhecida e já está sendo corrigida, reduzindo volume de reclamações duplicadas.

---

## Limitações dos Dados

A base não contém identificação de usuário recorrente, histórico de resolução pós-resposta, nem detalhamento de causa raiz técnica (logs, dispositivo, sistema operacional) — as conclusões acima se baseiam exclusivamente no texto dos comentários e respostas fornecidos, sem inferência de dados não presentes.
