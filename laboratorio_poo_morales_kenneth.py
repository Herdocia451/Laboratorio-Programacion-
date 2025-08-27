import tkinter as tk
from tkinter import ttk

# Lista global para guardar los objetos creados
objetos_creados = []

# Clase Persona
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self._edad = edad  # atributo privado

    def mostrar_info(self):
        return f"Nombre: {self.nombre}, Edad: {self._edad}"

    def presentarse(self):
        return f"Hola, soy {self.nombre}."

# Clase Estudiante (hereda de Persona)
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)  # Llama al constructor de la clase base
        self.carrera = carrera

    def mostrar_info(self):
        return f"Nombre: {self.nombre}, Edad: {self._edad}, Carrera: {self.carrera}"

    def presentarse(self):
        return f"Hola, soy {self.nombre} y estudio {self.carrera}."

# Clase Profesor (hereda de Persona)
class Profesor(Persona):
    def __init__(self, nombre, edad, materia):
        super().__init__(nombre, edad)  # Llama al constructor de la clase base
        self.materia = materia

    def mostrar_info(self):
        return f"Nombre: {self.nombre}, Edad: {self._edad}, Materia: {self.materia}"

    def presentarse(self):
        return f"Hola, soy {self.nombre} y enseño {self.materia}."

# --- Funciones de la interfaz gráfica ---
def mostrar_campos_adicionales(event=None):
    """Muestra u oculta los campos de entrada según el tipo seleccionado."""
    tipo = combo_tipo.get()  # Obtiene el tipo seleccionado en el combobox
    
    if tipo == "Estudiante":
        label_carrera.pack()  # Muestra el campo de carrera
        entry_carrera.pack()
        label_materia.pack_forget()  # Oculta el campo de materia
        entry_materia.pack_forget()
    elif tipo == "Profesor":
        label_materia.pack()  # Muestra el campo de materia
        entry_materia.pack()
        label_carrera.pack_forget()  # Oculta el campo de carrera
        entry_carrera.pack_forget()
    else:
        label_carrera.pack_forget()  # Oculta ambos campos si es "Persona"
        entry_carrera.pack_forget()
        label_materia.pack_forget()
        entry_materia.pack_forget()

def crear_objeto():
    """Crea el objeto según el tipo seleccionado y lo guarda en la lista."""
    nombre = entry_nombre.get()  # Obtiene el nombre del campo de entrada
    edad = entry_edad.get()  # Obtiene la edad del campo de entrada
    tipo = combo_tipo.get()  # Obtiene el tipo seleccionado en el combobox
    
    # Crea el objeto correspondiente según el tipo seleccionado
    if tipo == "Persona":
        objeto = Persona(nombre, edad)
    elif tipo == "Estudiante":
        carrera = entry_carrera.get()  # Obtiene la carrera del campo de entrada
        objeto = Estudiante(nombre, edad, carrera)
    elif tipo == "Profesor":
        materia = entry_materia.get()  # Obtiene la materia del campo de entrada
        objeto = Profesor(nombre, edad, materia)
    else:
        label_resultado.config(text="Por favor, selecciona un tipo de objeto válido.")
        return
        
    objetos_creados.append(objeto)  # Agrega el objeto a la lista
    label_resultado.config(text=objeto.mostrar_info() + "\n" + objeto.presentarse())  # Muestra la información del objeto creado

def mostrar_lista():
    """Muestra la información de todos los objetos en la lista."""
    if not objetos_creados:
        label_resultado.config(text="La lista de objetos está vacía.")
        return
        
    texto_lista = "Objetos en la lista:\n"
    for obj in objetos_creados:
        texto_lista += "- " + obj.mostrar_info() + "\n"  # Agrega la información de cada objeto a la lista
        
    label_resultado.config(text=texto_lista)  # Muestra la lista de objetos

def limpiar_pantalla():
    """Limpia los campos de entrada y el resultado."""
    entry_nombre.delete(0, tk.END)  # Limpia el campo de nombre
    entry_edad.delete(0, tk.END)  # Limpia el campo de edad
    entry_carrera.delete(0, tk.END)  # Limpia el campo de carrera
    entry_materia.delete(0, tk.END)  # Limpia el campo de materia
    label_resultado.config(text="")  # Limpia el resultado mostrado

# --- Interfaz con Tkinter ---
root = tk.Tk()  # Crea la ventana principal
root.title("Laboratorio PCC")  # Establece el título de la ventana

# Campos de entrada para nombre y edad
tk.Label(root, text="Nombre:").pack()
entry_nombre = tk.Entry(root)
entry_nombre.pack()

tk.Label(root, text="Edad:").pack()
entry_edad = tk.Entry(root)
entry_edad.pack()

# Combobox para seleccionar el tipo
tk.Label(root, text="Tipo de Objeto:").pack()
combo_tipo = ttk.Combobox(root, values=["Persona", "Estudiante", "Profesor"])
combo_tipo.pack()
combo_tipo.set("Persona")  # Establece el valor por defecto
combo_tipo.bind("<<ComboboxSelected>>", mostrar_campos_adicionales)  # Llama a la función al seleccionar un tipo

# Campos de entrada adicionales (inicialmente ocultos)
label_carrera = tk.Label(root, text="Carrera:")
entry_carrera = tk.Entry(root)

label_materia = tk.Label(root, text="Materia:")
entry_materia = tk.Entry(root)

# Botones de acción
tk.Button(root, text="Crear Objeto", command=crear_objeto).pack(pady=5)  # Botón para crear objeto
tk.Button(root, text="Mostrar Lista", command=mostrar_lista).pack(pady=5)  # Botón para mostrar lista
tk.Button(root, text="Limpiar Pantalla", command=limpiar_pantalla).pack(pady=5)  # Botón para limpiar pantalla

# Se cambia el color del texto a rojo
label_resultado = tk.Label(root, text="", fg="red")
label_resultado.pack()  # Muestra el resultado de las operaciones

root.mainloop()  # Inicia el bucle principal de la interfaz gráfica