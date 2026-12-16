import tkinter as tk
from tkinter import messagebox

def agregar_numero(num):
    """Agrega un dígito al campo de texto enfocado actualmente."""
    campo_actual = ventana.focus_get()
    if campo_actual in (entry1, entry2):
        campo_actual.insert(tk.END, str(num))

def borrar_campo():
    """Limpia el campo de texto activo o ambos si ninguno está seleccionado."""
    campo_actual = ventana.focus_get()
    if campo_actual in (entry1, entry2):
        campo_actual.delete(0, tk.END)
    else:
        entry1.delete(0, tk.END)
        entry2.delete(0, tk.END)

def calcular(operacion):
    """Realiza el cálculo indicado."""
    try:
        val1 = float(entry1.get())
        val2 = float(entry2.get())

        if operacion == '+':
            res = val1 + val2
        elif operacion == '-':
            res = val1 - val2
        elif operacion == '*':
            res = val1 * val2
        elif operacion == '/':
            if val2 == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero ")
                return
            res = val1 / val2

        if res.is_integer():
            lbl_resultado.config(text=f"Resultado: {int(res)}")
        else:
            lbl_resultado.config(text=f"Resultado: {res:.2f}")

    except ValueError:
        messagebox.showwarning("Atención", "Por favor ingresa números en ambos campos ")

ventana = tk.Tk()
ventana.title("Calculadora Estética ")
ventana.geometry("360x520")
ventana.configure(bg="#FFF0F5")
ventana.resizable(False, False)

COLOR_BOTON_NUM = "#FFE4E1"  
COLOR_BOTON_OP = "#FADADD" 
COLOR_TEXTO = "#6B4226"   
COLOR_ACCENTO = "#D8BFD8"    

lbl_titulo = tk.Label(
    ventana, text=" Calculadora ", 
    font=("Comic Sans MS", 18, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
lbl_titulo.pack(pady=10)

frame_entradas = tk.Frame(ventana, bg="#FFF0F5")
frame_entradas.pack(pady=5)

tk.Label(frame_entradas, text="Número 1:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=0, column=0, padx=5, pady=5)
entry1 = tk.Entry(frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
entry1.grid(row=0, column=1, padx=5, pady=5)
entry1.focus_set()  

tk.Label(frame_entradas, text="Número 2:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=1, column=0, padx=5, pady=5)
entry2 = tk.Entry(frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
entry2.grid(row=1, column=1, padx=5, pady=5)

lbl_resultado = tk.Label(
    ventana, text="Resultado: -", 
    font=("Segoe UI", 14, "bold"), 
    bg="#FFF0F5", fg="#8B008B"
)
lbl_resultado.pack(pady=15)

# Teclado Numérico
frame_teclado = tk.Frame(ventana, bg="#FFF0F5")
frame_teclado.pack()

botones = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
    ('0', 3, 1)
]

for (texto, fila, col) in botones:
    btn = tk.Button(
        frame_teclado, text=texto, font=("Segoe UI", 12, "bold"),
        width=5, height=1, bg=COLOR_BOTON_NUM, fg=COLOR_TEXTO,
        activebackground="#FFC0CB", bd=0, relief="flat",
        command=lambda t=texto: agregar_numero(t)
    )
    btn.grid(row=fila, column=col, padx=4, pady=4)

btn_borrar = tk.Button(
    frame_teclado, text="C ", font=("Segoe UI", 11, "bold"),
    width=5, height=1, bg="#FFB6C1", fg="white",
    activebackground="#FF69B4", bd=0, relief="flat",
    command=borrar_campo
)
btn_borrar.grid(row=3, column=0, padx=4, pady=4)

btn_punto = tk.Button(
    frame_teclado, text=".", font=("Segoe UI", 12, "bold"),
    width=5, height=1, bg=COLOR_BOTON_NUM, fg=COLOR_TEXTO,
    activebackground="#FFC0CB", bd=0, relief="flat",
    command=lambda: agregar_numero('.')
)
btn_punto.grid(row=3, column=2, padx=4, pady=4)

frame_operaciones = tk.Frame(ventana, bg="#FFF0F5")
frame_operaciones.pack(pady=15)

ops = [('＋', '+'), ('－', '-'), ('×', '*'), ('÷', '/')]
for text_sym, symbol in ops:
    btn_op = tk.Button(
        frame_operaciones, text=text_sym, font=("Segoe UI", 14, "bold"),
        width=4, height=1, bg=COLOR_ACCENTO, fg="white",
        activebackground="#DA70D6", bd=0, relief="flat",
        command=lambda s=symbol: calcular(s)
    )
    btn_op.pack(side="left", padx=5)

ventana.mainloop()
