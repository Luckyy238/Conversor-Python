import tkinter as tk
from conversor import celsius_para_fahrenheit, fahrenheit_para_celsius

janela = tk.Tk()
janela.title("Conversor de Temperatura")

# ---------------- CAMPOS ---------------- #

label_temp = tk.Label(janela, text="Temperatura:")
label_temp.grid(row=0, column=0, padx=5, pady=5)

entrada_temp = tk.Entry(janela)
entrada_temp.grid(row=0, column=1, padx=5, pady=5)

# ---------------- RESULTADO ---------------- #

label_resultado = tk.Label(janela, text="Resultado:")
label_resultado.grid(row=2, column=0, padx=5, pady=5)

resultado = tk.Label(janela, text="")
resultado.grid(row=2, column=1, padx=5, pady=5)


# ---------------- FUNÇÕES ---------------- #

def converter_c_f():
    try:
        valor = float(entrada_temp.get())
        resultado["text"] = f"{celsius_para_fahrenheit(valor):.2f} °F"
    except ValueError:
        resultado["text"] = "Valor inválido!"


def converter_f_c():
    try:
        valor = float(entrada_temp.get())
        resultado["text"] = f"{fahrenheit_para_celsius(valor):.2f} °C"
    except ValueError:
        resultado["text"] = "Valor inválido!"


# ---------------- BOTÕES ---------------- #

botao_cf = tk.Button(janela, text="C → F", command=converter_c_f)
botao_cf.grid(row=1, column=0, padx=5, pady=5)

botao_fc = tk.Button(janela, text="F → C", command=converter_f_c)
botao_fc.grid(row=1, column=1, padx=5, pady=5)

janela.mainloop()
