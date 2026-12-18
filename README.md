# Pensamento Computacional em questões de Matemática do PISA

Comparação de zero-shot, few-shot e ajuste com LoRA no Gemma 3 4B-IT. O estudo avaliou nove conceitos em 161 questões de 73 cenários. A análise principal considera Decomposição.

## Dados do estudo

Os pesquisadores responsáveis autorizaram a disponibilização das planilhas inicialmente cedidas com acesso restrito. Os dados são distribuídos separadamente pelo [Google Drive](https://drive.google.com/drive/folders/1Udrx3OX0FBqRF0gtp73Sp7tEnh-sZw0C). Se o Drive pedir login, o acesso anônimo ainda não está disponível.

Copie os dois arquivos abaixo para uma pasta de trabalho separada. Preserve os nomes, o formato Excel e a ordem das abas.

| Arquivo | Conteúdo utilizado |
| --- | --- |
| `Classificação de Questões do PISA.xlsx` | Abas Questões e Cenários |
| `Classificação das Questões do PISA - 2º Etapa.xlsx` | Abas 2, 3 e 4, na ordem original |

A primeira aba da segunda planilha contém um resumo. As demais mantêm os nomes dos avaliadores. O código e o TCC usam A1, A2 e A3 na ordem das abas individuais. A planilha de análise descritiva não é uma entrada do experimento.

## Executar no Colab

1. Abra `notebooks/experimento_pisa.ipynb` e selecione uma GPU. A execução original usou uma Tesla T4 e Python 3.13.16.
2. Coloque as duas cópias em `Meu Drive/tcc_experimento` ou ajuste `pasta_drive`. Evite arquivos duplicados nas subpastas. O notebook não baixa automaticamente a pasta compartilhada.
3. Execute as células em ordem e siga as instruções de instalação e reinício. Use scikit-learn 1.6.1. Confira os totais de 161 questões, 73 cenários e 63 questões positivas para Decomposição.
4. O notebook interrompe a execução se a associação entre identificadores e partições divergir da original. As cinco partições têm 30, 35, 34, 29 e 33 questões. A conferência não compara o conteúdo integral das planilhas.
5. As saídas ficam em `resultados/` na pasta de trabalho. A execução completa requer acesso ao modelo e realiza 15 ajustes com LoRA. A assinatura desta versão é diferente da anterior.

Os arquivos em `prompts/` mostram os modelos de instruções. O notebook insere os enunciados e os rótulos de treino a partir das planilhas.

## Protocolo e resultados

Pesos de partida de quatro bits. Cinco partições agrupadas por cenário e estratificadas por Decomposição. Cada sorteio usa quatro exemplos de treino, dois de cada classe. São três sorteios por partição e três sementes-base do LoRA (42, 43 e 44). A comparação principal usa a semente-base 42 e o primeiro sorteio. O notebook registra a revisão do modelo, os hiperparâmetros e os testes de permutação com ajuste de Holm.

As tabelas em tabelas/ são agregados do estudo original. metricas_por_conceito.csv contém as dez execuções. intervalos.csv, multirrotulo.csv e permutacoes.csv foram extraídas das tabelas exibidas no notebook com a precisão ali apresentada. A tabela de permutações cobre a comparação principal. few_shot, few_shot_s1 e few_shot_s2 correspondem aos sorteios 1, 2 e 3. lora corresponde à semente-base 42. Campos de métricas indefinidas ficam vazios.

## Cuidados com as saídas

Mantenha as cópias de trabalho, as previsões individuais e os adaptadores fora do GitHub. O notebook usa códigos para os avaliadores, sem modificar os arquivos de origem. Não publique uma cópia executada do notebook com dados individuais.

A estrutura das instruções foi adaptada de https://github.com/beatriztruta/pc-competencias-llm. As definições operacionais seguem o material de anotação associado ao estudo de Mestre et al. (2015), DOI 10.5753/cbie.wcbie.2015.1281.
