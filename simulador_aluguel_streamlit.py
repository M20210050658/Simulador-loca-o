import streamlit as st

# Função receita
def receita(p, n):
    return n * (p - 67.5) * 0.64

st.title("Simulador Aluguel Temporada x Anual")

# Inputs
p = st.slider("Diária média (R$)", 200, 800, 350)
n = st.slider("Noites ocupadas no mês", 0, 30, 16)

# Cálculo
r = receita(p, n)
meta = 3300

st.write(f"Receita líquida estimada: R$ {r:,.2f}")

if r >= meta:
    st.success("✅ Vale mais a pena que o aluguel fixo (R$ 3.300)!")
else:
    st.warning("❌ Não compensa o aluguel fixo ainda.")

# Exibir diária mínima necessária para a ocupação selecionada
if n > 0:
    p_min = 3300/(0.64*n) + 67.5
    st.write(f"Diária mínima necessária para compensar o aluguel fixo: R$ {p_min:,.2f}")

# Exibir noites mínimas necessárias para a diária selecionada
if p > 67.5:
    n_min = 3300 / (0.64*(p - 67.5))
    st.write(f"Noites mínimas necessárias para compensar o aluguel fixo: {n_min:.0f} noites")
