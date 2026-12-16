import tkinter as tk
from tkinter import messagebox

def calcular_tabla():
    """Genera la tabla de multiplicar del número ingresado."""
    try:
        n = int(entry_n.get())
        txt_resultado.config(state=tk.NORMAL)
        txt_resultado.delete("1.0", tk.END)
        
        txt_resultado.insert(tk.END, f"--- Tabla del {n} ---\n")
        for i in range(1, 11):
            txt_resultado.insert(tk.END, f"{n} x {i} = {n * i}\n")
            
        txt_resultado.config(state=tk.DISABLED)
        
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número entero válido ")

ventana = tk.Tk()
ventana.title("Tabla de Multiplicar ")
ventana.geometry("325x420")
ventana.configure(bg="#FFF0F5")  
ventana.resizable(False, False)

lbl_titulo = tk.Label(
    ventana, text=" Tablas Mágicas ", 
    font=("Comic Sans MS", 16, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
lbl_titulo.pack(pady=12)

frame_input = tk.Frame(ventana, bg="#FFF0F5")
frame_input.pack(pady=5)

lbl_num = tk.Label(
    frame_input, text="Número:", 
    font=("Segoe UI", 11, "bold"), 
    bg="#FFF0F5", fg="#6B4226"
)
lbl_num.pack(side="left", padx=5)

entry_n = tk.Entry(
    frame_input, font=("Segoe UI", 12), 
    width=8, justify="center", bd=0, 
    relief="flat", highlightbackground="#D8BFD8", highlightthickness=2
)
entry_n.pack(side="left", padx=5)
entry_n.focus_set()

btn_calcular = tk.Button(
    ventana, text="Calcular ", 
    font=("Segoe UI", 11, "bold"), 
    bg="#D8BFD8", fg="white", 
    activebackground="#DA70D6", 
    bd=0, relief="flat", padx=10, pady=3,
    command=calcular_tabla
)
btn_calcular.pack(pady=10)

txt_resultado = tk.Text(
    ventana, font=("Segoe UI", 11), 
    width=26, height=12, 
    bg="#FFF8F8", fg="#6B4226", 
    bd=0, relief="flat",
    state=tk.DISABLED
)
txt_resultado.pack(pady=5)

ventana.mainloop()
