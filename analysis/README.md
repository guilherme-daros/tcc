# Análise e Dados Experimentais

Medições de consumo elétrico coletadas em bancada e scripts Python utilizados para modelagem energética, cálculo de ganhos de eficiência e geração dos gráficos presentes na monografia.

## Estrutura

```text
analysis/
├── data/               # Arquivos CSV com medições de corrente e tensão coletadas em laboratório
└── scripts/            # Scripts Python de modelagem energética e geração de figuras (.eps / .png)
    ├── data.py         # Parâmetros medidos (potências médias e tempos de execução por modelo)
    ├── modeling.py     # Funções de modelagem do consumo energético (baseline vs. proposta)
    ├── utils.py        # Funções auxiliares de cálculo de melhoria e filtragem mediana
    ├── compare_*.py    # Scripts comparativos (ciclos, janela de dados, intervalos, modelos, tarefas)
    ├── plot_*.py       # Scripts de plotagem direta a partir dos CSVs de medição
    ├── only_model.py   # Plotagem da medição isolada de inferência
    └── dev_env/        # Scripts exploratórios e anotações de análise
```

## Execução

Os scripts requerem Python 3 com as bibliotecas `numpy`, `pandas`, `scipy` e `matplotlib`:

```bash
pip install numpy pandas scipy matplotlib
```

Execute os scripts a partir de `analysis/scripts/` (os caminhos para `analysis/data/` são resolvidos automaticamente em relação à localização de cada script):

```bash
cd analysis/scripts
python3 compare_models.py
python3 compare_intervals.py
python3 plot_beacon5s.py
```

Os gráficos gerados (`.eps` / `.png`) são salvos no diretório de execução atual.

---

← [Voltar ao README principal](../README.md)
