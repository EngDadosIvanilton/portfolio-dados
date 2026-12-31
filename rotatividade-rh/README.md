# Rotatividade de funcionários (RH)

## Problema
Quais funcionários têm maior risco de sair da empresa, e que fatores estão associados à saída?

## Dados
[IBM HR Analytics Attrition](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset): base fictícia com 1.470 funcionários.

## Solução
Análise exploratória e comparação de regressão logística, random forest e rede neural com validação cruzada.

## Resultado
- Quem faz hora extra sai quase 3 vezes mais: 30,5% contra 10,4%.
- A regressão logística encontrou **63% das saídas** no teste, com ROC AUC de 0,81.
- 38% dos alertas eram de fato saídas: o modelo serve para priorizar conversas, não para decidir.

## Como executar
Na raiz do repositório:

```bash
pip install -r requirements.txt
cd rotatividade-rh
jupyter notebook rotatividade_rh.ipynb
```
