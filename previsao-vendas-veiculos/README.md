# Previsão de vendas de veículos novos

## Problema
Qual é o comportamento das vendas de veículos novos no Brasil ao longo do ano e quanto dá para antecipar dos próximos 12 meses?

## Dados
Emplacamentos mensais de janeiro/2008 a agosto/2021, coletados do site [Autoo](https://www.autoo.com.br/emplacamentos/).

## Solução
Web scraping, análise exploratória, decomposição da série mensal e modelo SARIMA. O teste usa os 12 meses de 2019, que o modelo não viu, e compara com a referência de repetir o ano anterior.

## Resultado
- Erro médio (MAPE) de **5,4%**, contra 8,1% da referência.
- RMSE de 14,4 mil veículos por mês, contra 21,4 mil.
- O 4º trimestre tem a maior média de vendas e o 1º a menor.
- Em 2020 as vendas ficaram 32% abaixo do que o padrão histórico indicava.

## Como executar
Na raiz do repositório:

```bash
pip install -r requirements.txt
cd previsao-vendas-veiculos
jupyter notebook previsao_vendas_veiculos.ipynb
```

Os dados já estão em `dados/`. Para coletar de novo, use `python coleta.py`.
