from tkinter import *
from tkinter import messagebox, simpledialog
import pickle
import sqlite3

# crear clase tarea

class Tarea:
    def __init__(self, descripcion, id=None):
        self.descripcion = descripcion
        self.completada = False
        self.id = id

    def completar(self):
        self.completada = True

    def __str__(self):
        if self.completada:
            estado = 'Completada'
        else:
            estado = 'Pendiente'
        return f'{self.descripcion} - {estado}'

# gestor tareas

class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.db_name = 'tareas.db'
        self.crear_tabla()

    def crear_tabla(self):
        try:
            conexion = sqlite3.connect(self.db_name)
            cursor = conexion.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS tareas(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            descripcion TEXT NOT NULL,
                            estado TEXT NOT NULL)'''
                                )
            conexion.commit()
            conexion.close()
        except Exception as e:
            print(f'Error al crear la tabla: {e}')
    
    def agregar_tarea(self, descripcion):
        nueva_tarea = Tarea(descripcion)
        self.tareas.append(nueva_tarea)
        print(f'Tarea {descripcion} agregada')

        try:
            conexion = sqlite3.connect(self.db_name)
            cursor = conexion.cursor()
            cursor.execute('INSERT INTO tareas (descripcion, estado) VALUES (?, ?)', (descripcion, nueva_tarea.completada))
            conexion.commit()
            conexion.close()
            print(f'Tarea {descripcion} agregada a la base de datos')
        except Exception as e:
             print(f'Error al agregar la tarea a la base de datos: {e}')

    def mostrar_tareas(self):
        if not self.tareas:
            print('No hay tareas')
        else:
            contador = 1
            for i in self.tareas:
                print(f'{contador}. {i}')
                contador += 1
    
    def guardar_tarea(self):
        try:
            archivo = open('tareas.pkl', 'wb')
            pickle.dump(self.tareas, archivo)
            archivo.close()
            print('Tareas guardadas correctamente')
        except Exception as e:
             print(f'Error al guardar la tarea: {e}')    

        try:
            conexion = sqlite3.connect(self.db_name)
            cursor = conexion.cursor()
            for i in self.tareas:
                estados = 'Completada' if i.completada else 'Pendiente'
                cursor.execute('''
                                REPLACE INTO tareas (id, descripcion, estado)
                                VALUES ((SELECT id FROM tareas WHERE descripcion = ?), ?,?)''',
                                (i.descripcion, i.descripcion, estados)
                )
            conexion.commit()
            conexion.close()
            print(f'Tareas guardadas en la base de datos')
        except Exception as e:
             print(f'Error al guardar las tareas en la base de datos: {e}') 

    def cargar_tareas(self):
        try:
            archivo = open('tareas.pkl', 'rb')
            self.tareas = pickle.load(archivo)
            archivo.close()
            print('Tareas cargadas correctamente')
            self.mostrar_tareas()
        except FileNotFoundError:
            print('No se encontró el archivo')
        except pickle.UnpicklingError:
            print('Error al cargar las tareas')
        except Exception as e:
            print(f'Error inesperado al cargar las tareas: {e}')
    
    def eliminar_tarea(self, descripcion):
        try:
            tarea = None
            for i in self.tareas:
                if i.descripcion.lower() == descripcion.lower().strip():
                    tarea = i
                    break
            if tarea is not None:
                self.tareas.remove(tarea) 
                #eliminar de la BBDD
                conexion = sqlite3.connect(self.db_name)
                cursor = conexion.cursor()
                cursor.execute('DELETE FROM  tareas WHERE descripcion = ?', (tarea.descripcion,))
                conexion.commit()
                conexion.close()
                print(f'Tarea {descripcion} eliminada con éxito de la base de datos')
            else:
                print('No se encontró la tarea')
                messagebox.showinfo('Error', 'No se encontró la tarea')
        except Exception as e:
             print(f'Error al eliminar la tarea en la base de datos: {e}') 

class AplicacionTareas:
    def __init__(self):
        self.gestor = GestorTareas()
        self.ventana = Tk()

        self.ventana.title('TAREAS') 
        self.ventana.config(bg='lightskyblue')
        self.ventana.geometry('400x600')
        self.ventana.iconbitmap('icono2.ico')

        self.menu = Menu(self.ventana)
        self.ventana.config(menu=self.menu)

        self.imagen = PhotoImage (file='tareaa.png').subsample(x=3, y=3)
        self.label_imagen = Label(self.ventana, image=self.imagen).place(x=170, y= 350)


        def confirmar_salida():
            respuesta = messagebox.askyesno('Confirmación', '¿Está seguro que desea salir?')
            if respuesta:   
                self.ventana.destroy()
        
        def mostrar_acerca_de():
            messagebox.showinfo('Acerca de', 'Este programa es una aplicación para gestionar tareas. Hecha por Manuela Vargas')

        #menu archivo
        self.menu_archivo = Menu(self.menu, tearoff=0)
        self.menu.add_cascade(label='Archivo', menu=self.menu_archivo)
        self.menu_archivo.add_command(label='Nuevo')
        self.menu_archivo.add_command(label='Abrir')
        self.menu_archivo.add_command(label='Guardar')
        self.menu_archivo.add_command(label='Guardar como')
        self.menu_archivo.add_separator()
        self.menu_archivo.add_command(label='Salir', command=confirmar_salida)

        #menú ayuda
        self.menu_ayuda = Menu(self.menu, tearoff=0)
        self.menu_ayuda.add_command(label='Acerca de', command=mostrar_acerca_de)
        self.menu.add_cascade(label='Ayuda', menu=self.menu_ayuda)

        #area de texto para mostrar las tareas
        self.area_texto = Text(self.ventana, width=50, height=20, bg= 'powderblue')
        self.area_texto.pack(padx=10, pady=10)

        #BOTONES
        self.boton_cargar = Button(self.ventana, text= 'Cargar tareas', bg='cadetblue', command=self.cargar_tareas).place(x=20, y=350)

        self.boton_ver = Button(self.ventana, text= 'Ver tareas', bg='cadetblue', command=self.ver_tareas).place(x=20, y=385)

        self.boton_agregar = Button(self.ventana, text= 'Agregar tarea', bg='cadetblue', command=self.agregar_tarea).place(x=20, y=420)

        self.boton_eliminar = Button(self.ventana, text= 'Eliminar tarea', bg='cadetblue', command=self.eliminar_tarea).place(x=20, y=455)

        self.boton_completar = Button(self.ventana, text= 'Completar tarea', bg='cadetblue', command=self.completar_tarea).place(x=20, y=490)

        self.boton_guardar = Button(self.ventana, text= 'Guardar y salir', bg='cadetblue', command=self.guardar_y_salir).place(x=20, y=525)

        self.ventana.mainloop()

    def cargar_tareas(self):
        self.gestor.cargar_tareas()
        self.mostrar_tareas()

    def ver_tareas(self):
        self.mostrar_tareas()

    def mostrar_tareas(self):
        self.area_texto.delete(1.0, END)
        if self.gestor.tareas:
            for i in self.gestor.tareas:
                self.area_texto.insert(END, f'{i}\n')
        else:
            self.area_texto.insert(END, 'No hay tareas disponibles')

    def agregar_tarea(self):
        tarea = simpledialog.askstring('Agregar tarea', 'Ingrese la tarea')
        if tarea:
            self.gestor.agregar_tarea(tarea)
            self.mostrar_tareas()

    def completar_tarea(self):
        descripcion = simpledialog.askstring('Completar tarea', 'Ingrese la tarea que desea completar')
        if descripcion:
            for i in self.gestor.tareas:
                if i.descripcion.lower() == descripcion.lower():
                    i.completar()
                    break
            else: 
                messagebox.showinfo('Error', 'No se encontró la tarea a completar')
            self.mostrar_tareas()
    
    def eliminar_tarea(self):
        descripcion = simpledialog.askstring('Eliminar tarea', 'Ingrese la tarea que desea eliminar')
        if descripcion:
            self.gestor.eliminar_tarea(descripcion)
            self.mostrar_tareas()

    def guardar_y_salir(self):
        self.gestor.guardar_tarea()
        messagebox.showinfo('Guardar', 'Tareas guardadas correctamente')
        self.ventana.quit()

app = AplicacionTareas()
