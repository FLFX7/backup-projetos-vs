import mysql.connector
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

conexao = mysql.connector.connect(
    host= "127.0.0.1",                 # Endereço do servidor de MySql
    user="root",                    # Nome do utilizador
    password="$marf1993!",               # Senha do utilizador
    database="sistema"                 # Nome da BD
)    
 
# Criar um cursor para interagir com a BD
 
cursor = conexao.cursor()   # Semelhante a utilizar o comando USE em MYSQL
print("Conexão bem-sucedida")
 
root = tk.Tk()
root.title ("Gestão de Stock")
root.geometry ("1000x600")

lablel_nomeP = 