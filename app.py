import streamlit as st

# Configuração da página
st.set_page_config(page_title="Calculadora Freelancer", page_icon="💰", layout="centered")

st.title("💰 Calculadora de Orçamento Freelancer")
st.write("Descubra quanto cobrar por hora e calcule o preço do seu próximo projeto sem sair do prejuízo.")

st.markdown("---")

# Seção 1: Custos e Objetivos
st.header("1. Seus Custos e Metas Mensais")

col1, col2 = st.columns(2)

with col1:
    salario_desejado = st.number_input(
        "Salário mensal líquido desejado (R$):", 
        min_value=0.0, 
        value=5000.0, 
        step=500.0
    )
    custos_fixos = st.number_input(
        "Custos fixos mensais (R$):\n(Internet, MEI, softwares, luz, etc.)", 
        min_value=0.0, 
        value=1200.0, 
        step=100.0
    )

with col2:
    dias_por_semana = st.slider("Dias de trabalho por semana:", min_value=1, max_value=7, value=5)
    horas_por_dia = st.slider("Horas produtivas cobráveis por dia:", min_value=1, max_value=24, value=6)

ferias_semanas = st.slider("Semanas de férias por ano (não remuneradas):", min_value=0, max_value=12, value=4)

# Cálculos de valor por hora
semanas_trabalhadas = 52 - ferias_semanas
horas_por_ano = semanas_trabalhadas * dias_por_semana * horas_por_dia
custo_anual_total = (salario_desejado + custos_fixos) * 12

if horas_por_ano > 0:
    valor_hora = custo_anual_total / horas_por_ano
else:
    valor_hora = 0.0

st.markdown("###")
st.info(f"⏱️ Seu valor por hora ideal é: **R$ {valor_hora:.2f}**")

st.markdown("---")

# Seção 2: Orçamento do Projeto
st.header("2. Orçamento do Projeto")

horas_projeto = st.number_input("Horas estimadas para o projeto:", min_value=0.0, value=20.0, step=5.0)
margem_risco = st.slider("Margem de risco/lucro extra (%):", min_value=0, max_value=100, value=20)

# Cálculos do projeto
valor_base_projeto = horas_projeto * valor_hora
valor_final_projeto = valor_base_projeto * (1 + margem_risco / 100)

st.markdown("###")
st.success(f"## 🚀 Preço sugerido para o projeto: **R$ {valor_final_projeto:.2f}**")

# Detalhes extras escondidos para não poluir a tela
with st.expander("🔍 Ver detalhes do cálculo"):
    st.write(f"**Horas trabalhadas por ano:** {horas_por_ano}h")
    st.write(f"**Custo total anual (Salário + Despesas):** R$ {custo_anual_total:.2f}")
    st.write(f"**Valor base do projeto (horas secas):** R$ {valor_base_projeto:.2f}")
    st.write(f"**Valor da margem adicionada:** R$ {(valor_final_projeto - valor_base_projeto):.2f}")