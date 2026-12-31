# Cancelamento de clientes (churn) em telecom

## Problema
Quais clientes têm maior risco de cancelar, e o que os diferencia dos que ficam?

## Dados
[Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn): base de exemplo da IBM com 7.043 clientes de uma operadora fictícia.

## Solução
Análise exploratória e comparação de regressão logística, gradient boosting e XGBoost com validação cruzada.

## Resultado
- ROC AUC de **0,867** no teste.
- Contatar os 20% de maior risco alcança **54,5% dos cancelamentos**.
- O contrato mensal tem 42,7% de cancelamento, contra 2,8% no de 2 anos.

## Como executar
Na raiz do repositório:

```bash
pip install -r requirements.txt
cd churn-telecom
jupyter notebook churn_telecom.ipynb
```
