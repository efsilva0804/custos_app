import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import calendar

# Set page config
st.set_page_config(
    page_title="Analisador de Fluxo de Caixa",
    page_icon="💰",
    layout="wide"
)

# Initialize session state
if 'cash_flows' not in st.session_state:
    st.session_state.cash_flows = []

def add_transaction(date, description, trans_type, amount):
    st.session_state.cash_flows.append({
        "date": date,
        "description": description,
        "type": trans_type,
        "amount": amount
    })
    # Sort by date
    st.session_state.cash_flows.sort(key=lambda x: x["date"])

def remove_transaction(index):
    if 0 <= index < len(st.session_state.cash_flows):
        del st.session_state.cash_flows[index]

def clear_all():
    st.session_state.cash_flows = []

# Title
st.title("💰 Analisador de Fluxo de Caixa")

# Input form
with st.form("transaction_form", clear_on_submit=True):
    st.subheader("Adicionar Transação")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        date = st.date_input("Data", value=datetime.today())
    
    with col2:
        description = st.text_input("Descrição")
    
    with col3:
        trans_type = st.selectbox("Tipo", ["Receita", "Despesa"])
    
    with col4:
        amount = st.number_input("Valor (R$)", min_value=0.0, step=0.01)
    
    submitted = st.form_submit_button("Adicionar Transação")
    
    if submitted:
        if not description or amount <= 0:
            st.error("Por favor, preencha todos os campos corretamente!")
        else:
            final_amount = amount if trans_type == "Receita" else -amount
            add_transaction(date, description, trans_type, final_amount)
            st.success("Transação adicionada com sucesso!")

# Display transactions and analysis
if st.session_state.cash_flows:
    # Create DataFrame
    df = pd.DataFrame(st.session_state.cash_flows)
    df['month_year'] = df['date'].apply(lambda x: x.strftime('%Y-%m'))
    
    # Calculate cumulative values
    df = df.sort_values('date').reset_index(drop=True)
    df['cumulative'] = df['amount'].cumsum()
    
    # Show transactions table
    st.subheader("Transações Registradas")
    display_df = df[['date', 'description', 'type', 'amount', 'cumulative']].copy()
    display_df['date'] = display_df['date'].dt.strftime('%d/%m/%Y')
    display_df['amount'] = display_df['amount'].apply(lambda x: f"R$ {x:,.2f}")
    display_df['cumulative'] = display_df['cumulative'].apply(lambda x: f"R$ {x:,.2f}")
    display_df = display_df.rename(columns={
        'date': 'Data',
        'description': 'Descrição', 
        'type': 'Tipo',
        'amount': 'Valor',
        'cumulative': 'Acumulado'
    })
    
    st.dataframe(display_df, use_container_width=True, height=400)
    
    # Action buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Limpar Todas as Transações", type="secondary"):
            clear_all()
            st.rerun()
    
    # Analysis section
    st.subheader("Análise Financeira")
    
    # Calculate metrics
    total_revenue = df[df['amount'] > 0]['amount'].sum()
    total_expense = abs(df[df['amount'] < 0]['amount'].sum())
    net_cash_flow = total_revenue - total_expense
    
    # Create metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Receitas Totais", f"R$ {total_revenue:,.2f}", delta=None)
    col2.metric("Despesas Totais", f"R$ {total_expense:,.2f}", delta=None)
    col3.metric("Saldo Líquido", f"R$ {net_cash_flow:,.2f}", 
                delta=f"{((net_cash_flow/total_revenue)*100):.1f}%" if total_revenue != 0 else "0%")
    
    # Situation indicator
    if net_cash_flow > 0:
        col4.metric("Situação", "Positiva", "📈")
    elif net_cash_flow < 0:
        col4.metric("Situação", "Negativa", "📉")
    else:
        col4.metric("Situação", "Equilibrada", "⚖️")
    
    # Monthly breakdown
    st.subheader("Breakdown Mensal")
    monthly_summary = df.groupby('month_year').agg({
        'amount': ['sum', lambda x: sum(x[x > 0]), lambda x: sum(x[x < 0])]
    }).round(2)
    monthly_summary.columns = ['Total', 'Receitas', 'Despesas']
    monthly_summary = monthly_summary.reset_index()
    monthly_summary['month_year'] = pd.to_datetime(monthly_summary['month_year'])
    
    st.dataframe(
        monthly_summary.assign(
            **{
                'Total': monthly_summary['Total'].apply(lambda x: f"R$ {x:,.2f}"),
                'Receitas': monthly_summary['Receitas'].apply(lambda x: f"R$ {x:,.2f}"),
                'Despesas': monthly_summary['Despesas'].apply(lambda x: f"R$ {abs(x):,.2f}")
            }
        ).rename(columns={'month_year': 'Mês'}),
        use_container_width=True
    )
    
    # Charts
    st.subheader("Visualizações Gráficas")
    
    # Create two columns for charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Monthly Revenue vs Expense Bar Chart
        st.subheader("Receitas vs Despesas por Mês")
        
        fig1, ax1 = plt.subplots(figsize=(10, 6))
        
        if not monthly_summary.empty:
            months = monthly_summary['month_year'].dt.strftime('%m/%Y')
            revenues = monthly_summary['Receitas']
            expenses = abs(monthly_summary['Despesas'])
            
            x = np.arange(len(months))
            width = 0.35
            
            ax1.bar(x - width/2, revenues, width, label='Receitas', color='green', alpha=0.7)
            ax1.bar(x + width/2, expenses, width, label='Despesas', color='red', alpha=0.7)
            
            ax1.set_xlabel('Mês')
            ax1.set_ylabel('Valor (R$)')
            ax1.set_title('Receitas vs Despesas por Mês')
            ax1.set_xticks(x)
            ax1.set_xticklabels(months, rotation=45)
            ax1.legend()
            ax1.grid(axis='y', linestyle='--', alpha=0.7)
        
        st.pyplot(fig1)
    
    with col2:
        # Cumulative Cash Flow Over Time
        st.subheader("Fluxo de Caixa Acumulado")
        
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        
        if not df.empty:
            dates = pd.to_datetime(df['date'])
            cumulative_values = df['cumulative']
            
            ax2.plot(dates, cumulative_values, marker='o', linewidth=2, markersize=6)
            ax2.fill_between(dates, cumulative_values, alpha=0.3)
            ax2.set_xlabel('Data')
            ax2.set_ylabel('Valor Acumulado (R$)')
            ax2.set_title('Fluxo de Caixa Acumulado ao Longo do Tempo')
            ax2.grid(True, linestyle='--', alpha=0.6)
            ax2.tick_params(axis='x', rotation=45)
        
        st.pyplot(fig2)
    
    # Additional chart - Revenue vs Expense Distribution
    st.subheader("Distribuição de Receitas e Despesas")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Pie chart for revenue sources
        if (df['amount'] > 0).any():
            revenue_df = df[df['amount'] > 0].groupby('description')['amount'].sum().nlargest(10)
            if not revenue_df.empty:
                fig3, ax3 = plt.subplots(figsize=(8, 8))
                ax3.pie(revenue_df.values, labels=revenue_df.index, autopct='%1.1f%%', startangle=90)
                ax3.set_title('Distribuição das Receitas (Top 10)')
                st.pyplot(fig3)
    
    with col2:
        # Pie chart for expenses
        if (df['amount'] < 0).any():
            expense_df = df[df['amount'] < 0].groupby('description')['amount'].sum().nsmallest(10).abs()
            if not expense_df.empty:
                fig4, ax4 = plt.subplots(figsize=(8, 8))
                ax4.pie(expense_df.values, labels=expense_df.index, autopct='%1.1f%%', startangle=90)
                ax4.set_title('Distribuição das Despesas (Top 10)')
                st.pyplot(fig4)

else:
    st.info("Nenhuma transação registrada ainda. Adicione algumas transações para começar a análise!")
    
    # Show example of how to use the app
    st.subheader("Como usar:")
    st.markdown("""
    1. Preencha os campos na seção "Adicionar Transação"
    2. Escolha entre "Receita" ou "Despesa"
    3. Informe o valor em Reais
    4. Clique em "Adicionar Transação"
    5. Visualize as análises financeiras automaticamente geradas
    """)