# Pensamento Computacional em questões de Matemática do PISA

Comparação de zero-shot, few-shot e ajuste com LoRA no Gemma 3 4B-IT. O estudo avaliou nove conceitos em 161 questões de 73 cenários. A análise principal considera Decomposição.

## Testar sem GPU ou Google Drive

Extraia o projeto, abra um terminal na raiz e execute em ambiente Python isolado:

```bash
python -m pip install pandas numpy scipy scikit-learn openpyxl
python verificar.py
```

O teste lê as duas planilhas fictícias de dados/, confere a votação por maioria, a separação de cenários, os sorteios e a leitura de JSON. Usa as células do notebook por posição. Se mudar a ordem, atualize verificar.py. Não treina o modelo. As 30 questões artificiais de 15 cenários servem apenas para testar o formato. Os exemplos em prompts/ usam esses dados e mostram o texto antes do molde de conversa do Gemma.

## Executar no Colab

1. Abra notebooks/experimento_pisa.ipynb no Colab e selecione uma GPU. A execução original usou uma Tesla T4 e Python 3.13.16. A primeira célula de código instala as dependências. Reinicie a sessão se solicitado.
2. Na sua própria conta, crie Meu Drive/tcc_experimento. Copie para essa pasta os dois arquivos de dados/ para demonstração ou duas cópias privadas autorizadas conforme o esquema abaixo. Use uma pasta separada para cada base e ajuste pasta_drive ao mudar a pasta. A busca inclui subpastas. Evite duplicatas.
3. Execute as células em ordem e autorize a montagem do seu Drive apenas em uma sessão privada. Para testar só o preparo, pare antes da seção 5. A execução completa requer acesso ao modelo e faz até 15 ajustes com LoRA. Não use a demonstração para interpretar desempenho.
4. As saídas ficam em tcc_experimento/resultados. A retomada verifica a assinatura da execução. A edição pública usa identificadores de abas e de código próprios e não retoma a execução privada original.

## Arquivos de entrada

- questoes.xlsx, aba Questões, cabeçalho na linha 2. Colunas Nº do Cenário, Tema da Questão, Nº da Questão, Enunciado da Questão e Ano Aplicação. Os códigos de cenário começam com M.
- No mesmo arquivo, aba Cenários, cabeçalho na linha 1. Colunas Nº do Cenário e Cenário da Questão.
- votos.xlsx, abas A1, A2 e A3, uma por avaliador, cabeçalhos na linha 1. Coluna Questões no formato “Cenário Horta fictícia 1 - Questão 1” e nove colunas de conceitos conforme o exemplo. Use 1 para presença e 0 para ausência. O leitor também interpreta células vazias como ausência. Confira se não representam dados faltantes.
- A associação usa tema e número da questão. Preserve a ordem original dos avaliadores ao renomear as abas nas cópias. Não altere os arquivos de origem.

## Protocolo e resultados

Pesos de partida de quatro bits. Cinco partições agrupadas por cenário e estratificadas por Decomposição. Cada sorteio usa quatro exemplos de treino, dois de cada classe. São três sorteios por partição e três sementes-base do LoRA (42, 43 e 44). A comparação principal usa a semente-base 42 e o primeiro sorteio. O notebook registra a revisão do modelo, os hiperparâmetros e os testes de permutação com ajuste de Holm.

As tabelas em tabelas/ são agregados do estudo original. metricas_por_conceito.csv contém as dez execuções. intervalos.csv, multirrotulo.csv e permutacoes.csv foram extraídas das tabelas exibidas no notebook com a precisão ali apresentada. A tabela de permutações cobre a comparação principal. few_shot, few_shot_s1 e few_shot_s2 correspondem aos sorteios 1, 2 e 3. lora corresponde à semente-base 42. Campos de métricas indefinidas ficam vazios.

## Acesso e privacidade

Os votos originais foram cedidos sob acesso restrito. Para reproduzir os números publicados é necessário obter autorização dos responsáveis e usar os mesmos dados de entrada. O repositório não fornece acesso a contas ou arquivos privados. Não publique planilhas reais, saídas individuais, adaptadores nem uma cópia executada do notebook. O arquivo .gitignore não remove dados já versionados.

A estrutura das instruções foi adaptada de https://github.com/beatriztruta/pc-competencias-llm. As definições operacionais seguem o material de anotação associado ao estudo de Mestre et al. (2015), DOI 10.5753/cbie.wcbie.2015.1281.
