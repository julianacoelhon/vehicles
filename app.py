import pandas as pd
import plotly.express as px
import streamlit as st

# Leitura dos dados
car_data = pd.read_csv('vehicles.csv')

# Cabeçalho
st.header('Dashboard de anúncios de venda de carros')
st.write('Explore o conjunto de dados de anúncios de carros usados com gráficos interativos.')

# Amostra dos dados
if st.checkbox('Mostrar uma amostra dos dados'):
    st.dataframe(car_data.head(20))

st.subheader('Gráficos')

# Histograma (caixa de seleção)
build_histogram = st.checkbox('Criar um histograma da quilometragem (odometer)')

if build_histogram:
    st.write('Criando um histograma para a coluna odometer')
    fig_hist = px.histogram(
        car_data,
        x='odometer',
        title='Distribuição da quilometragem dos veículos',
    )
    st.plotly_chart(fig_hist, use_container_width=True)

# Gráfico de dispersão (caixa de seleção)
build_scatter = st.checkbox('Criar um gráfico de dispersão (preço x quilometragem)')

if build_scatter:
    st.write('Criando um gráfico de dispersão entre odometer e price')
    fig_scatter = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Preço x quilometragem',
    )
    st.plotly_chart(fig_scatter, use_container_width=True)