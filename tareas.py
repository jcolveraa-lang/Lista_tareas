import tkinter as tk

# Función para añadir tarea
def añadir_tarea():
    tarea = entrada_tarea.get()
    if tarea != "":
        lista_tareas.insert(tk.END, tarea)
        entrada_tarea.delete(0, tk.END)

# Función para eliminar tarea
def eliminar_tarea():
    seleccion = lista_tareas.curselection()
    if seleccion:
        lista_tareas.delete(seleccion)

# Función para marcar como completada
def completar_tarea():
    seleccion = lista_tareas.curselection()
    if seleccion:
        tarea = lista_tareas.get(seleccion)
        lista_tareas.delete(seleccion)
        lista_tareas.insert(seleccion, "✔ " + tarea)

# Crear ventana
ventana = tk.Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x400")

# Campo de entrada
entrada_tarea = tk.Entry(ventana, width=30)
entrada_tarea.pack(pady=10)

# Lista de tareas
lista_tareas = tk.Listbox(ventana, width=40, height=10)
lista_tareas.pack(pady=10)

# Botón añadir
boton_añadir = tk.Button(ventana, text="Añadir Tarea", command=añadir_tarea)
boton_añadir.pack(pady=5)

# Botón completar
boton_completar = tk.Button(ventana, text="Marcar como Completada", command=completar_tarea)
boton_completar.pack(pady=5)

# Botón eliminar
boton_eliminar = tk.Button(ventana, text="Eliminar Tarea", command=eliminar_tarea)
boton_eliminar.pack(pady=5)

# Ejecutar aplicación
ventana.mainloop()