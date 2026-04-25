import tkinter as tk
from tkinter import messagebox
import csv
import os

ARCHIVO = "pedidos.csv"

# FUNCIONES
def guardar_pedido():
    cliente = entry_cliente.get()
    producto = entry_producto.get()

    try:
        cantidad = int(entry_cantidad.get())
        precio = float(entry_precio.get())
    except:
        messagebox.showerror("Error", "Cantidad y precio deben ser números")
        return

    total = cantidad * precio

    pedido = [cliente, producto, cantidad, precio, total]

    archivo_existe = os.path.exists(ARCHIVO)

    with open(ARCHIVO, mode="a", newline="") as archivo:
        writer = csv.writer(archivo)

        if not archivo_existe:
            writer.writerow(["cliente", "producto", "cantidad", "precio", "total"])

        writer.writerow(pedido)

    messagebox.showinfo("Éxito", f"Pedido guardado. Total: ${total}")
    limpiar_campos()
    cargar_pedidos()

def cargar_pedidos():
    lista.delete(0, tk.END)

    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, mode="r") as archivo:
            reader = csv.reader(archivo)
            next(reader, None)  # saltar encabezado

            for fila in reader:
                lista.insert(tk.END, f"{fila[0]} - {fila[1]} x{fila[2]} | ${fila[4]}")

def limpiar_campos():
    entry_cliente.delete(0, tk.END)
    entry_producto.delete(0, tk.END)
    entry_cantidad.delete(0, tk.END)
    entry_precio.delete(0, tk.END)

# INTERFAZ
ventana = tk.Tk()
ventana.title("Sistema de Pedidos PRO")
ventana.geometry("400x500")

tk.Label(ventana, text="Cliente").pack()
entry_cliente = tk.Entry(ventana)
entry_cliente.pack()

tk.Label(ventana, text="Producto").pack()
entry_producto = tk.Entry(ventana)
entry_producto.pack()

tk.Label(ventana, text="Cantidad").pack()
entry_cantidad = tk.Entry(ventana)
entry_cantidad.pack()

tk.Label(ventana, text="Precio").pack()
entry_precio = tk.Entry(ventana)
entry_precio.pack()

tk.Button(ventana, text="Registrar Pedido", command=guardar_pedido).pack(pady=10)

lista = tk.Listbox(ventana, width=50)
lista.pack(pady=10)

cargar_pedidos()

ventana.mainloop()