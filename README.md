# vehicles

# Dashboard de anúncios de venda de carros

Aplicativo web desenvolvido com **Streamlit** e **Plotly Express** para explorar um conjunto de dados de anúncios de venda de carros usados (`vehicles_us.csv`).

## O que o aplicativo faz

- Exibe um cabeçalho e uma breve descrição do dashboard.
- Permite mostrar uma amostra dos dados (primeiras 20 linhas).
- Cria um **histograma** da quilometragem dos veículos (`odometer`) ao marcar a caixa de seleção correspondente.
- Cria um **gráfico de dispersão** de preço (`price`) x quilometragem (`odometer`) ao marcar a outra caixa de seleção.

## Aplicativo online

Acesse o aplicativo publicado no Render: **https://vehicles-v9su.onrender.com**

> Observação: no plano gratuito do Render, o aplicativo "adormece" após alguns minutos de inatividade. Se a página não carregar de primeira, aguarde um pouco e atualize.

## Estrutura do projeto

```
.
├── README.md
├── app.py
├── vehicles_us.csv
├── requirements.txt
├── notebooks
│   └── EDA.ipynb
└── .streamlit
    └── config.toml
```

## Como executar localmente

1. Crie e ative um ambiente virtual:

   ```bash
   python -m venv vehicles_env
   source vehicles_env/bin/activate      # Windows: vehicles_env\Scripts\activate
   ```

2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

3. Execute o aplicativo:

   ```bash
   streamlit run app.py
   ```

## Implantação no Render

- **Build Command:** `pip install --upgrade pip && pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py`