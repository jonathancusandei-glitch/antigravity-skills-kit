---
name: jamovi-cad026
description: "Criação de módulos e análises no Jamovi para a disciplina CAD026 (Métodos Quantitativos Aplicados à Administração)."
---

# Jamovi CAD026 - Métodos Quantitativos

Esta skill orienta o Antigravity na criação de módulos customizados para o Jamovi (ou execução de análises usando a estrutura do Jamovi) para atender às demandas práticas da disciplina **CAD026 - Métodos Quantitativos Aplicados à Administração**.

## 1. Conexão Antigravity <-> Jamovi API

Para interagir com o Jamovi e criar módulos precisos, o Antigravity deve adotar o framework de desenvolvimento do Jamovi (`jmvtools`), que exige a seguinte estrutura de arquivos para cada análise:

- **`jamovi/0000.yaml`**: Descritor mestre do módulo (título, versão, autores, análises incluídas).
- **`jamovi/<nome_da_analise>.a.yaml`**: Definição da Análise (opções, variáveis de entrada, testes estatísticos).
- **`jamovi/<nome_da_analise>.r.yaml`**: Definição de Resultados (tabelas, gráficos, arrays de saída).
- **`jamovi/<nome_da_analise>.u.yaml`**: Definição de Interface de Usuário (layout das opções no painel do Jamovi).
- **`R/<nome_da_analise>.b.R`**: A implementação da lógica em linguagem R, utilizando o pacote `jmvcore`.

Sempre que o usuário solicitar a resolução de um caso ou atividade do CAD026, o Antigravity pode estruturar a solução criando esses arquivos ou fornecendo as chamadas exatas da biblioteca R do Jamovi (`jmv`) correspondentes a essa estrutura.

## 2. Escopo das Atividades - CAD026

Com base no plano de curso de CAD026, as atividades cobrem os seguintes tópicos práticos que devem ser mapeados para as funções do Jamovi:

### A. Análise Descritiva e Medidas Estatísticas
- **Objetivo**: Resumir bases de dados (ex: "Base de dados - 1o exemplo", "Nexora", "BomVizinho").
- **Mapeamento Jamovi**: 
  - `jmv::descriptives()`
  - Medidas de tendência central (média, mediana, moda), dispersão (desvio padrão, variância, amplitude), e separatrizes (quartis).
  - Tabelas de frequência para variáveis categóricas.
  - Gráficos: Boxplots, Histogramas e Gráficos de Barras.

### B. Amostragem e Classificação de Variáveis
- **Objetivo**: Identificar tipos de variáveis (Nominal, Ordinal, Contínua) e definir tamanhos de amostra adequados.
- **Estrutura Jamovi**: Configuração do `measureType` (nominal, ordinal, continuous) no arquivo `.a.yaml`.

### C. Comparação de Grupos (Testes de Hipótese)
- **Objetivo**: Avaliar diferenças entre médias (ex: "ExercicioIMC", "PacienteAntesDepois", "SexoAltura", "Caso VittaMais", "AuroraVarejo").
- **Mapeamento Jamovi**:
  - **Teste T Independente**: `jmv::ttestIS()` (ex: Diferença entre sexo e altura). Assunções: Normalidade (Shapiro-Wilk) e Homogeneidade de Variâncias (Levene).
  - **Teste T Emparelhado**: `jmv::ttestPS()` (ex: Paciente Antes e Depois).
  - **ANOVA de 1 Fator (One-Way)**: `jmv::ANOVA()` (ex: IMC por faixa etária).
  - **ANOVA de 2 Fatores (Two-Way)**: `jmv::ANOVA()` com múltiplos fatores (ex: Sexo e Exercício no IMC).

## 3. Protocolo de Execução (O que é necessário fazer)

Quando acionado para resolver uma atividade do CAD026, siga rigorosamente os passos abaixo:

1. **Entendimento da Base de Dados**: Solicite ou leia o arquivo de dados (geralmente `.xlsx`, `.csv` ou `.omv`). Identifique as variáveis independentes e dependentes e suas escalas de medida.
2. **Definição da Análise (.a.yaml)**: Defina as opções adequadas. Exemplo: Para um Teste T, inclua variáveis dependentes (`vars`) e a variável de agrupamento (`group`). Sempre inclua opções para testes de assunção (`norm`, `eqv`).
3. **Estruturação de Resultados (.r.yaml)**: Garanta que a saída contenha a Tabela Principal (estatística do teste, gl, valor-p), Tabela de Assunções e Gráficos de Médias com intervalos de confiança.
4. **Implementação Analítica (.b.R ou script R)**: Ao escrever o código de execução, certifique-se de que os resultados batem precisamente com a saída esperada no Jamovi. Não pule as verificações de suposições estatísticas (são cobradas no curso!).
5. **Apresentação ao Usuário**: Apresente a conclusão gerencial além dos números (interprete o valor-p e o tamanho do efeito de acordo com as metodologias de Administração do curso).

## 4. Exemplo de Conexão com Jamovi API (Módulo de Comparação)
Ao sugerir a criação de um módulo para "Comparar Grupos", o Antigravity deve gerar:
- `.a.yaml` com `type: Variable` para as dependentes e `type: Variable` para o grupo.
- `.r.yaml` com `type: Table` para os resultados do T-test ou ANOVA.
- Arquivo `R` que lê os dados via `self$data`, executa a função base do R ou `jmvcore`, e preenche `self$results$table$setRow()`.
