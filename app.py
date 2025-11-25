import streamlit as st

st.set_page_config(page_title="Calculadora de Custo de Funcionário", layout="wide")
st.title("🧮 Calculadora de Custo de Funcionário")

# --- Parâmetros Gerais (fixos ou editáveis) ---
st.header("⚙️ Parâmetros Gerais")
col1, col2, col3 = st.columns(3)

with col1:
    salario_minimo = st.number_input("Salário Mínimo (R$)", min_value=0.0, value=954.00, step=10.0)

with col2:
    gps_patronal = st.number_input("GPS (Patronal %)", min_value=0.0, max_value=100.0, value=8.0) / 100
    gps_rat = st.number_input("GPS (RAT %)", min_value=0.0, max_value=100.0, value=0.8) / 100
    gps_terceiros = st.number_input("GPS (Terceiros %)", min_value=0.0, max_value=100.0, value=0.0) / 100

with col3:
    fgts = st.number_input("FGTS (%)", min_value=0.0, max_value=100.0, value=8.0) / 100
    grrf_empregado = st.number_input("GRRF Empregado (%)", min_value=0.0, max_value=100.0, value=40.0) / 100
    pis_folha = st.number_input("PIS/Folha (%)", min_value=0.0, max_value=100.0, value=0.0) / 100

# --- Dados do Funcionário ---
st.header("🧑 Dados do Funcionário")
col4, col5, col6 = st.columns(3)

with col4:
    salario = st.number_input("Salário Base (R$)", min_value=0.0, value=1388.02, step=10.0)
    tipo = st.selectbox("Tipo de Contrato", ["Mensalista"])
    comissoes = st.number_input("Comissões/Bônus (R$)", min_value=0.0, value=0.0)

with col5:
    dias_uteis = st.number_input("Dias Úteis no Mês", min_value=1, max_value=31, value=22)
    periculosidade = st.checkbox("Periculosidade")
    insalubridade = st.number_input("Insalubridade (%)", min_value=0.0, max_value=100.0, value=0.0) / 100

with col6:
    vale_transporte = st.number_input("Vale-Transporte (R$/dia)", min_value=0.0, value=2.85)
    alimentacao = st.number_input("Vale-Alimentação (R$/dia)", min_value=0.0, value=9.00)
    outros_gastos = st.number_input("Outros Gastos (R$)", min_value=0.0, value=0.0)

# --- Cálculos ---
# Fixo + Provisão
decimo_terceiro = salario * (1/12)  # 8.33%
ferias_com_terco = salario * (1/3) / 12 + salario / 12  # aproximadamente 11.11%
subtotal_fixo = salario + decimo_terceiro + ferias_com_terco

# Variável
vt_total = vale_transporte * dias_uteis
va_total = alimentacao * dias_uteis
subtotal_variavel = vt_total + va_total

# Encargos
gps_total = salario * (gps_patronal + gps_terceiros + gps_rat)
fgts_mensal = salario * fgts
multa_fgts = fgts_mensal * grrf_empregado  # normalmente 40% do FGTS em rescisão
fgts_provisao = (decimo_terceiro + ferias_com_terco) * fgts
total_fgts = fgts_mensal + multa_fgts + fgts_provisao

pis_total = (salario + decimo_terceiro + ferias_com_terco) * pis_folha

# Total Mensal + Provisões
total_mes = (
    salario +
    vt_total +
    va_total +
    gps_total +
    fgts_mensal +
    pis_total
)

total_provisao = (
    decimo_terceiro +
    ferias_com_terco +
    fgts_provisao +
    multa_fgts
)

custo_total = total_mes + total_provisao

# --- Resultados ---
st.header("📊 Resultado do Custo")
st.metric("Custo Mensal (sem provisões)", f"R$ {total_mes:,.2f}")
st.metric("Provisões (13º, Férias, Multa FGTS, etc.)", f"R$ {total_provisao:,.2f}")
st.metric("Custo Total Efetivo", f"R$ {custo_total:,.2f}")
st.caption(f"Percentual sobre salário: {custo_total / salario * 100:.2f}%")

# --- Detalhamento (opcional) ---
with st.expander("🔍 Ver cálculo detalhado"):
    st.write("**Fixo + Provisão:**")
    st.write(f"- Salário: R$ {salario:,.2f}")
    st.write(f"- 13º Salário: R$ {decimo_terceiro:,.2f}")
    st.write(f"- Férias + 1/3: R$ {ferias_com_terco:,.2f}")
    st.write(f"**Subtotal Fixo:** R$ {subtotal_fixo:,.2f}")

    st.write("**Variável:**")
    st.write(f"- Vale Transporte ({dias_uteis} dias): R$ {vt_total:,.2f}")
    st.write(f"- Vale Alimentação ({dias_uteis} dias): R$ {va_total:,.2f}")
    st.write(f"**Subtotal Variável:** R$ {subtotal_variavel:,.2f}")

    st.write("**Encargos:**")
    st.write(f"- GPS Patronal: R$ {salario * gps_patronal:,.2f}")
    st.write(f"- FGTS Mensal: R$ {fgts_mensal:,.2f}")
    st.write(f"- Multa Rescisória FGTS: R$ {multa_fgts:,.2f}")
    st.write(f"- FGTS sobre 13º e Férias: R$ {fgts_provisao:,.2f}")
    st.write(f"- PIS: R$ {pis_total:,.2f}")