import sqlite3

conexion = sqlite3.connect('BBDD_pdf.db')

cursor = conexion.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS PDF(
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    nombre TEXT NOT NULL,
    ruta TEXT NOT NULL)
''')

#insertar las rutas de los pdf
def insertar_pdf(nombre, ruta):
    conexion = sqlite3.connect('BBDD_pdf.db')
    cursor = conexion.cursor()

    #insertar el nombre y ruta del pdf
    cursor.execute('INSERT INTO PDF (nombre, ruta) VALUES (?,?)',(nombre, ruta))

    #confirmar cambios

    conexion.commit()
    conexion.close()

insertar_pdf('Relato_3.pdf', 'C:/Users/manui/OneDrive/Escritorio/High Tech Python/AÑO 2/Proyecto ciclo 1/API externa/Relato_3.pdf')


