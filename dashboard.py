import pandas as pd
import plotly.express as px
import streamlit as st

# Configurar a página
st.set_page_config(
    page_title="Dashboard Fortune 500",
    layout="wide"
)

# Título e descrição
st.title("Dashboard - Fortune 500")
st.write("Análise das maiores empresas por receita.")

# Carregar os dados
df = pd.read_csv('f500 - f500.csv')

# Selecionar as 10 empresas com maiores receitas
top_10 = df.nlargest(10, 'revenues')

# Ordenar para apresentação no gráfico
top_10 = top_10.sort_values('revenues', ascending=True)

# Criar o gráfico
fig = px.bar(
    top_10,
    x='revenues',
    y='company',
    orientation='h',
    title='As 10 Empresas com Maiores Receitas',
    labels={
        'revenues': 'Receita',
        'company': 'Empresa'
    },
    text='revenues',
    height=600
)

# Personalizar o gráfico
fig.update_layout(
    template='plotly_white',
    xaxis_title='Receita',
    yaxis_title='',
    showlegend=False
)

fig.update_traces(
    textposition='outside'
)

# Exibir o gráfico no Streamlit
st.plotly_chart(fig, width="stretch")
