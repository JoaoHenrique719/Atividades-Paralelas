import tkinter as tk

# def explosao():
#     nome = campo_nome.get()
#     mensagemX.config(text = f"O agente, {nome} cumpriu o seu dever!", fg="red")


# Janela = tk.Tk()
# Janela.title("Bomba á base de pólvora")
# Janela.geometry("420x300")

# titulo = tk.Label(Janela, text="Muçulmano", font=("Arial", 16, "bold"))
# botao = tk.Button(Janela, text="explodir!!", command =explosao )
# mensagemX = tk.Label(Janela, text="", font=("Arial", 12, "bold"))
# campo_nome = tk.Entry(Janela, width=30, font=("Arial", 12))

# titulo.pack(pady=15)
# campo_nome.pack(pady=10)
# botao.pack(pady=12)
# mensagemX.pack(pady=10)

# Janela.mainloop()

def juntar_textos():
    texto1 = campo_de_texto1.get()
    texto2 = campo_de_texto2.get()
    resultado = texto1 + " " + texto2

    rotulo_res_texto.config(text=f"resultado: {resultado}", fg="blue")

def somar_numero():
    num1 = int(campo_num1.get())
    num2 = int(campo_num2.get())
    soma = num1 + num2
    rotulo_res_num.config(text=f"Resultado da soma: {soma}", fg="green")

janela = tk.Tk()
janela.title("Calculadora?")
janela.geometry("420x460")

titulo_texto = tk.Label(janela, text="Juntar Dois Textos", font=("Arial", 13))

campo_de_texto1 = tk.Entry(janela, width=30, font=("Arial", 12))
campo_de_texto2 = tk.Entry(janela, width=30, font=("Arial", 12))
botao_juntar = tk.Button(janela, text="juntar", command=juntar_textos)
rotulo_res_texto = tk.Label(janela, text="resul", font=("Arial", 12, "bold"))

titulo_texto.pack(pady=(15, 5))
campo_de_texto1.pack(pady=4)
campo_de_texto2.pack(pady=4)
botao_juntar.pack(pady=8)
rotulo_res_texto.pack(pady=5)

titulo_num = tk.Label(janela, text="Somar dois números", font=("Arial", 13, "Bold"))

campo_num1 = tk.Entry(janela, width=30, font=("Arial", 12))
campo_num2 = tk.Entry(janela, width=30, font=("Arial", 12))

botao_somar = tk.Button(janela, text="+", command=somar_numeros)

rotulo_res_num = tk.Label(janela, text="Total: ", font=("Arial", 12, "bold"))

titulo_num.pack(pady=(20, 5))
campo_num1.pack(pady=4)
campo_num2.pack(pady=4)
botao_somar.pack(pady=4)
rotulo_res_sum.pack(pady=4)

janela.mainloop() 
