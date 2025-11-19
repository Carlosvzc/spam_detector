import tkinter as tk
from tkinter import messagebox

def moatrar_mensaje():
    messagebox.showinfo("aviso","Boton presionado")
ventana = tk.Tk()
ventana.title("mi primera ventana ")

label = tk.Label(ventana, text="Hola mundo")
label.pack()

label = tk.Label(ventana, text="Presiona el boton para ver el mensaje")
label.pack(pady=10)

boton = tk.Button(ventana, text= "Haz click aqui", command=moatrar_mensaje)
boton.pack()
ventana.mainloop()