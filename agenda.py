import tkinter as tk
import sqlite3

conexao = sqlite3.connect("agenda.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contatos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    email TEXT,
    telefone TEXT
)
""")

conexao.commit()

def salvar_contato():
    nome = entrada_nome.get()
    email = entrada_email.get()
    telefone = entrada_telefone.get()

    cursor.execute("""
    INSERT INTO contatos (nome, email, telefone)
    VALUES (?, ?, ?)
    """, (nome, email, telefone))

    conexao.commit()

def listar_contatos():

    lista_contatos.delete(0, tk.END)

    cursor.execute("SELECT id, nome, email, telefone FROM contatos")
    resultados = cursor.fetchall()

    for contato in resultados:
        lista_contatos.insert(tk.END, f"{contato[0]} | {contato[1]} | {contato[2]} | {contato[3]}")

def excluir_contato():

    selecionado = lista_contatos.curselection()

    if selecionado:

        item = lista_contatos.get(selecionado)

        id_contato = item.split("|")[0].strip()

        cursor.execute("DELETE FROM contatos WHERE id = ?", (id_contato,))

        conexao.commit()

        listar_contatos()

janela = tk.Tk()
janela.title("Agenda de Contatos")

largura = 300
altura = 450
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
pos_x = int(largura_tela / 2 - largura / 2)
pos_y = int(altura_tela / 2 - altura / 2)
janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

label_nome = tk.Label(janela, text="Nome")
label_nome.pack()
entrada_nome = tk.Entry(janela)
entrada_nome.pack()

label_email = tk.Label(janela, text="Email")
label_email.pack()
entrada_email = tk.Entry(janela)
entrada_email.pack()

label_telefone = tk.Label(janela, text="Telefone")
label_telefone.pack()
entrada_telefone = tk.Entry(janela)
entrada_telefone.pack()

lista_contatos = tk.Listbox(janela, width=40)
lista_contatos.pack(pady=10)

botao_salvar = tk.Button(janela, text="Salvar Contato", command=salvar_contato)
botao_salvar.pack(pady=10)

botao_listar = tk.Button(janela, text="Mostrar Contatos", command=listar_contatos)
botao_listar.pack()

botao_excluir = tk.Button(janela, text="Excluir Contato", command=excluir_contato)
botao_excluir.pack(pady=5)

janela.mainloop()