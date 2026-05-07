# Desafio INPP — Pantanal

Análise de dados ambientais do Pantanal: temperatura, nível do rio e NDVI.

## Como rodar

```bash
pip install -r requirements.txt
python main.py
```

Gera `graficos_pantanal.png` e abre a janela do matplotlib.

## Decisões

### Dados ausentes

Usei interpolação linear pra preencher os valores faltantes. Como são dados diários em sequência, faz mais sentido estimar pelo vizinho do que jogar a média geral.

### Gráfico 1 — Evolução temporal

As 3 variáveis têm escalas diferentes (°C, metros, índice 0–1), então normalizei cada uma pro intervalo [0, 1] pra poder comparar no mesmo eixo. Com só 10 dias de dados o gráfico mostra a tendência geral, não serve pra tirar conclusão estatística.

### Gráfico 2 — Mín / Média / Máx

Cada variável tem seu próprio subplot com valores reais no eixo Y, sem normalização. Assim dá pra ler os números direto sem distorção.
