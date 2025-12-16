import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
import mysql.connector

# Conectar ao banco de dados
def conectar_banco():
    try:
        conexao = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="Smarf1993!",
            database="livrariacentral"
        )
        return conexao
    except mysql.connector.Error as erro:
        messagebox.showerror("Erro ao conectar", f"Erro: {erro}")
        return None

# Função para sair do programa
def sair():
    janela.destroy()

# Função para consultar livros por autor
def consultar_livros_por_autor():
    autor = simpledialog.askstring("Autor", "Digite o nome do autor:")
    if autor:
        conn = conectar_banco()
        if conn:
            cursor = conn.cursor()
            cursor.execute("CALL consultar_livros_por_autor(%s);", (autor,))
            livros = cursor.fetchall()
            if livros:
                resultado_text.delete(1.0, tk.END)
                for livro in livros:
                    resultado_text.insert(tk.END, f"ID Livro: {livro[0]}, Título: {livro[1]}, Preço: {livro[2]}\n")
            else:
                messagebox.showinfo("Sem Resultados", "Nenhum livro encontrado para esse autor.")
            conn.close()

# Função para cadastrar cliente
def cadastrar_cliente():
    nome = simpledialog.askstring("Nome do Cliente", "Digite o nome do cliente:")
    if nome:
        email = simpledialog.askstring("Email", "Digite o e-mail do cliente:")
        telefone = simpledialog.askstring("Telefone", "Digite o telefone do cliente:")
        conn = conectar_banco()
        if conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO clientes (nome, email, telefone) VALUES (%s, %s, %s)", 
                           (nome, email, telefone))
            conn.commit()
            messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")
            conn.close()

# Função para atualizar preço de um livro
def atualizar_preco_livro():
    id_livro = simpledialog.askinteger("ID Livro", "Digite o ID do livro que deseja atualizar o preço:")
    if id_livro:
        preco = simpledialog.askfloat("Novo Preço", "Digite o novo preço:")
        conn = conectar_banco()
        if conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE livros SET preco = %s WHERE id_livro = %s", (preco, id_livro))
            conn.commit()
            messagebox.showinfo("Sucesso", "Preço do livro atualizado com sucesso!")
            conn.close()

# Função para excluir cliente
def excluir_cliente():
    id_cliente = simpledialog.askinteger("ID Cliente", "Digite o ID do cliente que deseja excluir:")
    if id_cliente:
        conn = conectar_banco()
        if conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clientes WHERE id_cliente = %s", (id_cliente,))
            conn.commit()
            if cursor.rowcount > 0:
                messagebox.showinfo("Sucesso", "Cliente excluído com sucesso!")
            else:
                messagebox.showerror("Erro", "Cliente não encontrado.")
            conn.close()

# Configuração da janela principal
janela = tk.Tk()
janela.title("Sistema de Gestão - Livraria Central")
janela.geometry("600x400")

# Adicionar menus
menu_bar = tk.Menu(janela)

# Menu de opções
menu_opcoes = tk.Menu(menu_bar, tearoff=0)
menu_opcoes.add_command(label="Consultar Livros por Autor", command=consultar_livros_por_autor)  # Implementada
menu_opcoes.add_command(label="Cadastrar Cliente", command=cadastrar_cliente)  # Implementada
menu_opcoes.add_command(label="Atualizar Preço de um Livro", command=atualizar_preco_livro)  # Implementada
menu_opcoes.add_command(label="Excluir Cliente", command=excluir_cliente)  # Implementada
menu_opcoes.add_separator()
menu_opcoes.add_command(label="Sair", command=sair)
menu_bar.add_cascade(label="Opções", menu=menu_opcoes)

# Exibir menu na janela
janela.config(menu=menu_bar)

# Área para exibir resultados
resultado_text = tk.Text(janela, height=10, width=50)
resultado_text.grid(row=6, column=0, columnspan=2)

# Rodar a interface
janela.mainloop()


