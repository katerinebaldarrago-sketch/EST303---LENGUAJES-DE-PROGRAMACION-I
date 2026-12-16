import tkinter as tk
from tkinter import messagebox, scrolledtext

def mostrar_array(arr):
    return "[" + ", ".join(map(str, arr)) + "]"

def ejecutar_burbuja(arr_original, texto_salida):
    arr = list(arr_original)
    n = len(arr)
    
    texto_salida.insert(tk.END, f"Números almacenados en un array = {mostrar_array(arr)}\n\n")
    texto_salida.insert(tk.END, "Prueba de escritorio\n\n")
    
    indices_str = ", ".join([f"números [{i}] = {arr[i]}" for i in range(n)])
    texto_salida.insert(tk.END, f"Índices : {indices_str}\n\n")
    
    for i in range(n - 1):
        texto_salida.insert(tk.END, f"Pasada {i + 1} (i = {i}), j varía de 0 a {n - 2 - i}:\n\n")
        
        for j in range(n - 1 - i):
            texto_salida.insert(tk.END, f"  j = {j}: {arr[j]} > {arr[j + 1]}? ")
            if arr[j] > arr[j + 1]:
                texto_salida.insert(tk.END, "Sí. Intercambio -> ")
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                texto_salida.insert(tk.END, f"{mostrar_array(arr)}\n\n")
            else:
                texto_salida.insert(tk.END, "No.\n\n")
                
        texto_salida.insert(tk.END, f"Resultado: {mostrar_array(arr)}\n\n")
        
    texto_salida.insert(tk.END, f"Resultado final: {mostrar_array(arr)}\n")

def iniciar_ordenamiento(entry_numeros, texto_salida):
    texto_salida.delete(1.0, tk.END)
    entrada = entry_numeros.get().strip()
    if not entrada:
        arr = [64, 25, 12, 22, 11]
    else:
        try:
            arr = [int(x.strip()) for x in entrada.split(",")]
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingresa solo números enteros separados por comas.")
            return
            
    ejecutar_burbuja(arr, texto_salida)

def crear_interfaz():
    ventana = tk.Tk()
    ventana.title("Simulador de Ordenamiento Burbuja")
    ventana.geometry("750x600")  # Corregido de comas a 'x'
    
    # Paleta de colores femenina y delicada (tonos pasteles, rosados y cremas)
    COLOR_FONDO = "#fdf6f9"
    COLOR_CONTENEDOR = "#ffffff"
    COLOR_BOTON = "#e8a4a4"
    COLOR_BOTON_HOVER = "#f4c2c2"
    COLOR_TEXTO = "#4a3b4c"
    
    ventana.config(bg=COLOR_FONDO)
    
    # Título principal
    titulo = tk.Label(ventana, text="Ordenamiento Burbuja - Prueba de Escritorio", 
                      font=("Helvetica", 13, "bold"), bg=COLOR_FONDO, fg=COLOR_TEXTO)
    titulo.pack(pady=15)
    
    # Contenedor de entrada
    frame_input = tk.Frame(ventana, bg=COLOR_FONDO)
    frame_input.pack(pady=5)
    
    lbl_inst = tk.Label(frame_input, text="Ingresa los números separados por comas:", 
                        font=("Helvetica", 10), bg=COLOR_FONDO, fg=COLOR_TEXTO)
    lbl_inst.pack(anchor="w", pady=2)
    
    entry_numeros = tk.Entry(frame_input, font=("Helvetica", 11), width=45, bd=2, relief="groove")
    entry_numeros.insert(0, "64, 25, 12, 22, 11")
    entry_numeros.pack(side=tk.LEFT, padx=5, pady=5)
    
    btn_ordenar = tk.Button(frame_input, text="Simular", font=("Helvetica", 10, "bold"),
                            bg=COLOR_BOTON, fg="white", activebackground=COLOR_BOTON_HOVER,
                            relief="raised", bd=2, padx=10, pady=2,
                            command=lambda: iniciar_ordenamiento(entry_numeros, area_texto))
    btn_ordenar.pack(side=tk.LEFT, padx=5, pady=5)
    
    # Área de texto desplazable para mostrar el paso a paso
    frame_texto = tk.Frame(ventana, bg=COLOR_CONTENEDOR, bd=2, relief="groove")
    frame_texto.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
    
    area_texto = scrolledtext.ScrolledText(frame_texto, wrap=tk.WORD, font=("Consolas", 10), 
                                         bg="#fffefd", fg="#3a2e3b", bd=0)
    area_texto.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
    
    ventana.mainloop()

if __name__ == "__main__":
    crear_interfaz()
