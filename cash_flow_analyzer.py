import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import calendar


class CashFlowAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("Analisador de Fluxo de Caixa")
        self.root.geometry("1200x800")
        
        # Data storage
        self.cash_flows = []
        
        self.create_widgets()
    
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Analisador de Fluxo de Caixa", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input frame
        input_frame = ttk.LabelFrame(main_frame, text="Adicionar Transação", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(1, weight=1)
        
        # Date
        ttk.Label(input_frame, text="Data:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.date_entry = ttk.Entry(input_frame, width=12)
        self.date_entry.insert(0, datetime.now().strftime("%d/%m/%Y"))
        self.date_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Description
        ttk.Label(input_frame, text="Descrição:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.desc_entry = ttk.Entry(input_frame, width=30)
        self.desc_entry.grid(row=0, column=3, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Type
        ttk.Label(input_frame, text="Tipo:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.type_combo = ttk.Combobox(input_frame, values=["Receita", "Despesa"], width=10, state="readonly")
        self.type_combo.set("Receita")
        self.type_combo.grid(row=0, column=5, padx=(0, 10))
        
        # Amount
        ttk.Label(input_frame, text="Valor (R$):").grid(row=0, column=6, sticky=tk.W, padx=(0, 5))
        self.amount_entry = ttk.Entry(input_frame, width=15)
        self.amount_entry.grid(row=0, column=7, padx=(0, 10))
        
        # Add button
        self.add_button = ttk.Button(input_frame, text="Adicionar", command=self.add_transaction)
        self.add_button.grid(row=0, column=8)
        
        # Transactions list frame
        list_frame = ttk.LabelFrame(main_frame, text="Transações", padding="10")
        list_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Create treeview for transactions
        columns = ("#", "Data", "Descrição", "Tipo", "Valor", "Acumulado")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=8)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        
        # Adjust specific columns
        self.tree.column("#", width=40, anchor="center")
        self.tree.column("Descrição", width=200, anchor="w")
        self.tree.column("Valor", width=100, anchor="e")
        self.tree.column("Acumulado", width=100, anchor="e")
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(list_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid treeview and scrollbars
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=3, column=0, columnspan=3, pady=(0, 10))
        
        ttk.Button(buttons_frame, text="Remover Selecionado", command=self.remove_selected).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Limpar Tudo", command=self.clear_all).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Atualizar Gráficos", command=self.update_charts).pack(side=tk.LEFT, padx=(0, 10))
        
        # Analysis frame
        analysis_frame = ttk.LabelFrame(main_frame, text="Análise", padding="10")
        analysis_frame.grid(row=4, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        analysis_frame.columnconfigure(0, weight=1)
        analysis_frame.rowconfigure(1, weight=1)
        
        # Summary stats
        self.summary_text = scrolledtext.ScrolledText(analysis_frame, height=8, width=40)
        self.summary_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Charts frame
        charts_frame = ttk.LabelFrame(main_frame, text="Gráficos", padding="10")
        charts_frame.grid(row=4, column=1, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        charts_frame.columnconfigure(0, weight=1)
        charts_frame.rowconfigure(0, weight=1)
        
        # Matplotlib figure
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(8, 6))
        self.fig.tight_layout(pad=3.0)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=charts_frame)
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Initial update
        self.update_summary()
    
    def add_transaction(self):
        try:
            date_str = self.date_entry.get()
            description = self.desc_entry.get()
            trans_type = self.type_combo.get()
            amount_str = self.amount_entry.get().replace(',', '.')
            
            # Validate inputs
            if not date_str or not description or not amount_str:
                messagebox.showerror("Erro", "Por favor, preencha todos os campos!")
                return
            
            # Parse date
            try:
                date = datetime.strptime(date_str, "%d/%m/%Y").date()
            except ValueError:
                messagebox.showerror("Erro", "Formato de data inválido! Use DD/MM/AAAA")
                return
            
            # Parse amount
            try:
                amount = float(amount_str)
                if trans_type == "Despesa":
                    amount = -abs(amount)  # Ensure negative for expenses
                else:
                    amount = abs(amount)  # Ensure positive for revenues
            except ValueError:
                messagebox.showerror("Erro", "Valor inválido! Use números separados por ponto ou vírgula.")
                return
            
            # Add transaction
            self.cash_flows.append({
                "date": date,
                "description": description,
                "type": trans_type,
                "amount": amount
            })
            
            # Sort by date
            self.cash_flows.sort(key=lambda x: x["date"])
            
            # Update UI
            self.update_transactions_list()
            self.update_summary()
            self.update_charts()
            
            # Clear inputs
            self.desc_entry.delete(0, tk.END)
            self.amount_entry.delete(0, tk.END)
            
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro ao adicionar a transação: {str(e)}")
    
    def remove_selected(self):
        selected_items = self.tree.selection()
        if not selected_items:
            messagebox.showwarning("Aviso", "Selecione uma transação para remover!")
            return
        
        # Get the index of the selected item
        for item in selected_items:
            idx = int(self.tree.item(item, "values")[0]) - 1  # Convert to 0-based index
            if 0 <= idx < len(self.cash_flows):
                del self.cash_flows[idx]
        
        # Update UI
        self.update_transactions_list()
        self.update_summary()
        self.update_charts()
    
    def clear_all(self):
        if not self.cash_flows:
            return
        
        if messagebox.askyesno("Confirmação", "Tem certeza que deseja limpar todas as transações?"):
            self.cash_flows.clear()
            self.update_transactions_list()
            self.update_summary()
            self.update_charts()
    
    def update_transactions_list(self):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Calculate cumulative amounts
        cumulative = 0
        for i, cf in enumerate(self.cash_flows):
            cumulative += cf["amount"]
            self.tree.insert("", "end", values=(
                i+1,
                cf["date"].strftime("%d/%m/%Y"),
                cf["description"],
                cf["type"],
                f"R$ {cf['amount']:,.2f}",
                f"R$ {cumulative:,.2f}"
            ))
    
    def update_summary(self):
        if not self.cash_flows:
            self.summary_text.delete(1.0, tk.END)
            self.summary_text.insert(tk.END, "Nenhuma transação registrada.\n")
            return
        
        # Calculate metrics
        total_revenue = sum(cf["amount"] for cf in self.cash_flows if cf["amount"] > 0)
        total_expense = sum(cf["amount"] for cf in self.cash_flows if cf["amount"] < 0)
        net_cash_flow = total_revenue + total_expense
        
        # Find min and max dates
        dates = [cf["date"] for cf in self.cash_flows]
        min_date = min(dates) if dates else None
        max_date = max(dates) if dates else None
        
        # Prepare summary text
        summary = f"RESUMO DO FLUXO DE CAIXA\n"
        summary += "="*30 + "\n\n"
        summary += f"Período: {min_date.strftime('%d/%m/%Y') if min_date else 'N/A'} - {max_date.strftime('%d/%m/%Y') if max_date else 'N/A'}\n"
        summary += f"Número de transações: {len(self.cash_flows)}\n\n"
        summary += f"Receitas totais: R$ {total_revenue:,.2f}\n"
        summary += f"Despesas totais: R$ {total_expense:,.2f}\n"
        summary += f"Fluxo de caixa líquido: R$ {net_cash_flow:,.2f}\n\n"
        
        if net_cash_flow > 0:
            summary += f"SITUAÇÃO: Positiva (Sobras de caixa)\n"
        elif net_cash_flow < 0:
            summary += f"SITUAÇÃO: Negativa (Falta de caixa)\n"
        else:
            summary += f"SITUAÇÃO: Equilibrada (Entradas = Saídas)\n"
        
        # Calculate monthly breakdown if possible
        if dates:
            df = pd.DataFrame(self.cash_flows)
            df['month_year'] = df['date'].apply(lambda x: x.strftime('%Y-%m'))
            monthly_summary = df.groupby('month_year').agg({
                'amount': ['sum', lambda x: sum(x[x > 0]), lambda x: sum(x[x < 0])]
            }).round(2)
            monthly_summary.columns = ['Total', 'Receitas', 'Despesas']
            
            summary += f"\nBREAKDOWN MENSAL:\n"
            summary += "-"*30 + "\n"
            for month, data in monthly_summary.iterrows():
                summary += f"{month}: Total={data['Total']:,.2f}, Receitas={data['Receitas']:,.2f}, Despesas={data['Despesas']:,.2f}\n"
        
        # Update text widget
        self.summary_text.delete(1.0, tk.END)
        self.summary_text.insert(tk.END, summary)
    
    def update_charts(self):
        if not self.cash_flows:
            # Clear plots
            self.ax1.clear()
            self.ax2.clear()
            self.ax1.text(0.5, 0.5, 'Sem dados para exibir', horizontalalignment='center', verticalalignment='center', transform=self.ax1.transAxes)
            self.ax2.text(0.5, 0.5, 'Sem dados para exibir', horizontalalignment='center', verticalalignment='center', transform=self.ax2.transAxes)
            self.canvas.draw()
            return
        
        # Prepare data for plotting
        df = pd.DataFrame(self.cash_flows)
        df['month_year'] = df['date'].apply(lambda x: x.strftime('%Y-%m'))
        
        # Chart 1: Monthly revenue vs expense
        monthly_data = df.groupby('month_year').agg({
            'amount': ['sum', lambda x: sum(x[x > 0]), lambda x: sum(x[x < 0])]
        }).round(2)
        monthly_data.columns = ['Total', 'Receitas', 'Despesas']
        
        months = list(monthly_data.index)
        revenues = [monthly_data.loc[m, 'Receitas'] for m in months]
        expenses = [abs(monthly_data.loc[m, 'Despesas']) for m in months]  # Make positive for bar chart
        
        # Clear and plot
        self.ax1.clear()
        x = range(len(months))
        width = 0.35
        
        self.ax1.bar([i - width/2 for i in x], revenues, width, label='Receitas', color='green', alpha=0.7)
        self.ax1.bar([i + width/2 for i in x], expenses, width, label='Despesas', color='red', alpha=0.7)
        
        self.ax1.set_xlabel('Mês')
        self.ax1.set_ylabel('Valor (R$)')
        self.ax1.set_title('Receitas vs Despesas por Mês')
        self.ax1.legend()
        self.ax1.tick_params(axis='x', rotation=45)
        
        # Rotate x-axis labels if too many
        if len(months) > 5:
            self.ax1.tick_params(axis='x', rotation=45)
        
        # Chart 2: Cumulative cash flow over time
        self.ax2.clear()
        
        # Sort by date for cumulative calculation
        sorted_cf = sorted(self.cash_flows, key=lambda x: x["date"])
        dates = [cf["date"] for cf in sorted_cf]
        amounts = [cf["amount"] for cf in sorted_cf]
        
        # Calculate cumulative values
        cumulative_values = []
        cum_sum = 0
        for amount in amounts:
            cum_sum += amount
            cumulative_values.append(cum_sum)
        
        self.ax2.plot(dates, cumulative_values, marker='o', linewidth=2, markersize=6)
        self.ax2.fill_between(dates, cumulative_values, alpha=0.3)
        self.ax2.set_xlabel('Data')
        self.ax2.set_ylabel('Valor Acumulado (R$)')
        self.ax2.set_title('Fluxo de Caixa Acumulado ao Longo do Tempo')
        self.ax2.grid(True, linestyle='--', alpha=0.6)
        
        # Rotate x-axis labels
        self.ax2.tick_params(axis='x', rotation=45)
        
        # Adjust layout and draw
        self.fig.tight_layout()
        self.canvas.draw()


def main():
    root = tk.Tk()
    app = CashFlowAnalyzer(root)
    root.mainloop()


if __name__ == "__main__":
    main()