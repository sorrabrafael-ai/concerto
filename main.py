import tkinter as tk
from tkinter import messagebox
# Ficheiros que o grupo tem de criar:
import dados_festival
import operacoes_venda
import estatisticas

class FestivalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Festival Manager Pro")
        self.root.geometry("800x650")
        
        self.bilheteira = {}
        self.setlist = []

        # --- ZONA 1: DADOS DO FESTIVAL ---
        f_dados = tk.LabelFrame(root, text="1. Gestão de Zonas e Palco", padx=10, pady=10)
        f_dados.pack(fill="x", padx=10, pady=5)

        tk.Label(f_dados, text="Zona:").grid(row=0, column=0)
        self.ent_zona = tk.Entry(f_dados, width=15); self.ent_zona.grid(row=0, column=1)
        tk.Label(f_dados, text="Lotação:").grid(row=0, column=2)
        self.ent_lot = tk.Entry(f_dados, width=8); self.ent_lot.grid(row=0, column=3)
        tk.Label(f_dados, text="Preço(€):").grid(row=0, column=4)
        self.ent_preco = tk.Entry(f_dados, width=8); self.ent_preco.grid(row=0, column=5)
        
        tk.Button(f_dados, text="Adicionar Zona", command=self.btn_add_zona).grid(row=0, column=6, padx=5)
        tk.Button(f_dados, text="Ver Info Zona", command=self.btn_info_zona).grid(row=0, column=7, padx=5)

        tk.Label(f_dados, text="Banda:").grid(row=1, column=0, pady=10)
        self.ent_banda = tk.Entry(f_dados, width=15); self.ent_banda.grid(row=1, column=1, pady=10)
        tk.Label(f_dados, text="Minutos:").grid(row=1, column=2, pady=10)
        self.ent_minutos = tk.Entry(f_dados, width=8); self.ent_minutos.grid(row=1, column=3, pady=10)
        tk.Button(f_dados, text="Adicionar à Setlist", bg="lightgreen", command=self.btn_add_banda).grid(row=1, column=4, columnspan=2)

        # --- ZONA 2: OPERAÇÕES DE VENDA ---
        f_vendas = tk.LabelFrame(root, text="2. Bilheteira (Usa a Zona escrita acima)", padx=10, pady=10)
        f_vendas.pack(fill="x", padx=10, pady=5)

        tk.Label(f_vendas, text="Qtd Bilhetes:").grid(row=0, column=0)
        self.ent_qtd = tk.Entry(f_vendas, width=8); self.ent_qtd.grid(row=0, column=1)
        
        tk.Button(f_vendas, text="Vender Bilhete(s)", bg="lightblue", command=self.btn_vender).grid(row=0, column=2, padx=10)
        tk.Button(f_vendas, text="Devolver Bilhete(s)", bg="lightcoral", command=self.btn_devolver).grid(row=0, column=3, padx=10)

        # --- ZONA 3: ESTATÍSTICAS ---
        f_stats = tk.LabelFrame(root, text="3. Estatísticas e Relatórios", padx=10, pady=10)
        f_stats.pack(fill="both", expand=True, padx=10, pady=5)

        self.lbl_stats = tk.Label(f_stats, text="Receita Total: 0€ | Duração Total: 0 min\nZona mais lucrativa: ---", font=("Arial", 11))
        self.lbl_stats.pack(pady=10)
        
        tk.Button(f_stats, text="Atualizar Estatísticas", command=self.btn_estatisticas).pack()

    def btn_add_zona(self):
        zona = self.ent_zona.get()
        lotacao = int(self.ent_lot.get() or 0)
        preco = float(self.ent_preco.get() or 0)
        dados_festival.adicionar_zona(self.bilheteira, zona, lotacao, preco)
        messagebox.showinfo("Sucesso", f"Zona '{zona}' criada com sucesso!")

    def btn_info_zona(self):
        zona = self.ent_zona.get()
        info = dados_festival.pesquisar_zona(self.bilheteira, zona)
        messagebox.showinfo("Info da Zona", str(info))

    def btn_add_banda(self):
        banda = self.ent_banda.get()
        minutos = int(self.ent_minutos.get() or 0)
        dados_festival.adicionar_banda(self.setlist, banda, minutos)
        messagebox.showinfo("Sucesso", f"Banda '{banda}' adicionada à Setlist!")

    def btn_vender(self):
        zona = self.ent_zona.get()
        qtd = int(self.ent_qtd.get() or 0)
        if operacoes_venda.verificar_disponibilidade(self.bilheteira, zona, qtd):
            operacoes_venda.vender_bilhete(self.bilheteira, zona, qtd)
            total = operacoes_venda.calcular_valor_compra(self.bilheteira, zona, qtd)
            messagebox.showinfo("Venda Registada", f"Total a pagar: {total:.2f}€")
        else:
            messagebox.showwarning("Esgotado", "Não há lugares suficientes nesta zona!")

    def btn_devolver(self):
        zona = self.ent_zona.get()
        qtd = int(self.ent_qtd.get() or 0)
        operacoes_venda.devolver_bilhete(self.bilheteira, zona, qtd)
        messagebox.showinfo("Devolução", "Lotação reposta com sucesso.")

    def btn_estatisticas(self):
        total_euros = estatisticas.calcular_receita_total(self.bilheteira)
        total_minutos = estatisticas.calcular_duracao_total(self.setlist)
        melhor_zona = estatisticas.obter_zona_mais_lucrativa(self.bilheteira)
        texto = f"Receita Total: {total_euros:.2f}€ | Duração Total: {total_minutos} min\nZona mais lucrativa: {melhor_zona}"
        self.lbl_stats.config(text=texto)

if __name__ == "__main__":
    root = tk.Tk()
    app = FestivalApp(root)    
    root.mainloop()