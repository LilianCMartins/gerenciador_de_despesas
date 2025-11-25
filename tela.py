import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ------------------- BANCO DE DADOS ---------------------
def conectar():
    return sqlite3.connect("despesas.db")

def criar_tabela():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS despesas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            valor REAL NOT NULL,
            descricao TEXT
        )
    """)
    conn.commit()
    conn.close()

def inserir_despesa(titulo, valor, descricao):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("INSERT INTO despesas (titulo, valor, descricao) VALUES (?, ?, ?)",
                (titulo, valor, descricao))
    conn.commit()
    conn.close()

def listar_despesas():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("SELECT * FROM despesas")
    dados = cur.fetchall()
    conn.close()
    return dados

def atualizar_despesa(id, titulo, valor, descricao):
    conn = conectar()
    cur = conn.cursor()
    cur.execute(
        "UPDATE despesas SET titulo=?, valor=?, descricao=? WHERE id=?",
        (titulo, valor, descricao, id)
    )
    conn.commit()
    conn.close()

def excluir_despesa(id):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM despesas WHERE id=?", (id,))
    conn.commit()
    conn.close()

# ------------------- INTERFACE TKINTER ---------------------
def carregar_despesas():
    for item in tabela.get_children():
        tabela.delete(item)

    for id, titulo, valor, descricao in listar_despesas():
        tabela.insert("", "end", values=(id, titulo, f"R$ {valor:.2f}", descricao))

def abrir_formulario():
    form = tk.Toplevel(janela)
    form.title("Nova Despesa")
    form.geometry("400x300")
    form.configure(bg="#dbe7ff")  # 💙 Fundo azul suave

    tk.Label(form, text="Título:", bg="#dbe7ff", fg="#003366", font=("Arial", 11, "bold")).pack()
    titulo_entry = tk.Entry(form)
    titulo_entry.pack()

    tk.Label(form, text="Valor:", bg="#dbe7ff", fg="#003366", font=("Arial", 11, "bold")).pack()
    valor_entry = tk.Entry(form)
    valor_entry.pack()

    tk.Label(form, text="Descrição:", bg="#dbe7ff", fg="#003366", font=("Arial", 11, "bold")).pack()
    desc_entry = tk.Entry(form)
    desc_entry.pack()

    def salvar():
        titulo = titulo_entry.get()
        valor = valor_entry.get()
        descricao = desc_entry.get()

        if not titulo or not valor:
            messagebox.showwarning("Erro", "Título e valor são obrigatórios!")
            return

        try:
            valor = float(valor)
        except:
            messagebox.showwarning("Erro", "Valor inválido.")
            return

        inserir_despesa(titulo, valor, descricao)
        carregar_despesas()
        form.destroy()

    tk.Button(form, text="Salvar", bg="#0052cc", fg="white", width=12).pack(pady=10)

def editar():
    item = tabela.selection()
    if not item:
        messagebox.showwarning("Erro", "Selecione uma despesa para editar.")
        return

    dados = tabela.item(item)["values"]
    id_editar, titulo_antigo, valor_antigo, descricao_antiga = dados
    valor_antigo = valor_antigo.replace("R$ ", "")

    form = tk.Toplevel(janela)
    form.title("Editar Despesa")
    form.geometry("400x300")
    form.configure(bg="#dbe7ff")  # 💙 Azul suave

    tk.Label(form, text="Título:", bg="#dbe7ff", fg="#003366", font=("Arial", 11, "bold")).pack()
    titulo_entry = tk.Entry(form)
    titulo_entry.insert(0, titulo_antigo)
    titulo_entry.pack()

    tk.Label(form, text="Valor:", bg="#dbe7ff", fg="#003366", font=("Arial", 11, "bold")).pack()
    valor_entry = tk.Entry(form)
    valor_entry.insert(0, valor_antigo)
    valor_entry.pack()

    tk.Label(form, text="Descrição:", bg="#dbe7ff", fg="#003366", font=("Arial", 11, "bold")).pack()
    desc_entry = tk.Entry(form)
    desc_entry.insert(0, descricao_antiga)
    desc_entry.pack()

    def salvar():
        titulo = titulo_entry.get()
        valor = valor_entry.get()
        descricao = desc_entry.get()

        try:
            valor = float(valor)
        except:
            messagebox.showwarning("Erro", "Valor inválido.")
            return

        atualizar_despesa(id_editar, titulo, valor, descricao)
        carregar_despesas()
        form.destroy()

    tk.Button(form, text="Salvar Alterações", bg="#0052cc", fg="white", width=15).pack(pady=10)

def excluir():
    item = tabela.selection()
    if not item:
        messagebox.showwarning("Erro", "Selecione uma despesa para excluir.")
        return

    id_excluir = tabela.item(item)["values"][0]

    confirmar = messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir?")
    if confirmar:
        excluir_despesa(id_excluir)
        carregar_despesas()

# ------------------- JANELA PRINCIPAL ---------------------
criar_tabela()

janela = tk.Tk()
janela.title("Gerenciador de Despesas")
janela.geometry("700x500")
janela.configure(bg="#c9daf8")  # 💙 Azul claro profissional

tk.Label(janela, text="Gerenciador de Despesas",
         font=("Arial", 18, "bold"),
         bg="#c9daf8",
         fg="#003366").pack(pady=10)

tabela = ttk.Treeview(janela, columns=("ID", "Título", "Valor", "Descrição"), show="headings")
tabela.heading("ID", text="ID")
tabela.heading("Título", text="Título")
tabela.heading("Valor", text="Valor")
tabela.heading("Descrição", text="Descrição")
tabela.pack(fill="both", expand=True)

frame_botoes = tk.Frame(janela, bg="#c9daf8")
frame_botoes.pack(pady=10)

bt_cor = "#0052cc"

tk.Button(frame_botoes, text="Nova Despesa", bg=bt_cor, fg="white", width=12, command=abrir_formulario).grid(row=0, column=0, padx=10)
tk.Button(frame_botoes, text="Editar", bg=bt_cor, fg="white", width=12, command=editar).grid(row=0, column=1, padx=10)
tk.Button(frame_botoes, text="Excluir", bg=bt_cor, fg="white", width=12, command=excluir).grid(row=0, column=2, padx=10)

carregar_despesas()

janela.mainloop()
