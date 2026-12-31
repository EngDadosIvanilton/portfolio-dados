# Segmentação de clientes de cartão de crédito

## Problema
Que perfis de uso do cartão existem na base, para que o marketing trate cada grupo de forma diferente?

## Dados
[Credit Card Dataset for Clustering](https://www.kaggle.com/datasets/arjunbhasin2013/ccdata): 8.950 clientes e 17 variáveis.

## Solução
Transformação logarítmica, K-means, PCA e comparação com um autoencoder.

## Resultado
- **6 perfis**, de quem só usa o cartão para saque (24%) a compradores frequentes (16%).
- Os grupos se repetem quase iguais em execuções diferentes (concordância acima de 0,99).
- O autoencoder não melhorou a separação, então foi mantido o método mais simples.
- Os grupos se sobrepõem em parte (silhueta de 0,22).

## Como executar
Na raiz do repositório:

```bash
pip install -r requirements.txt
cd segmentacao-cartao
jupyter notebook segmentacao_cartao.ipynb
```
