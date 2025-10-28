from flask import Flask, jsonify, send_from_directory, request
import sqlite3
import os

app = Flask(__name__)
 
#ruta de almacenamiento de los PDF

UPLOAD_FOLDER = 'archivos'
app.config['archivos_subidos'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER): #crea la carpeta si no existe para almacenar los pdfs
    os.makedirs(UPLOAD_FOLDER) 

#ruta que almacena la lista de pdfs almacenados en la BBDD
@app.route('/files', methods=['GET'])
def get_files():
    conexion = sqlite3.connect('BBDD_pdf.db')
    cursor = conexion.cursor()

    cursor.execute('SELECT id, nombre, ruta FROM PDF')  
    files = []

    for i in cursor.fetchall():
        file_dict = {
            "id":i[0],
            "nombre":i[1],
            "ruta": i[2]
        }
        files.append(file_dict)
    conexion.close()
    return jsonify(files) #devuelve la lista en formato json

#ruta para descargar un archivo pdf
@app.route('/download/<nombre>', methods=['GET'])
def download_file(nombre):
    return send_from_directory(app.config['archivos_subidos'], nombre, as_attachment = True)

@app.route('/delete/<nombre>', methods=['DELETE'])
def eliminar_archivo(nombre):
    ruta = os.path.join(app.config['archivos_subidos'], nombre)

    if not os.path.exists(ruta):
        return jsonify({"error": "El archivo no existe"}), 404

    try:
        os.remove(ruta)  # Eliminar archivo físico

        # Eliminar de la base de datos
        conexion = sqlite3.connect('BBDD_pdf.db')
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM PDF WHERE nombre = ?", (nombre,))
        conexion.commit()
        conexion.close()

        return jsonify({"mensaje": "Archivo eliminado con éxito"})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
@app.route('/update/<nombre>', methods=['PUT'])
def actualizar_archivo(nombre):

    data = request.get_json()

    nuevo_nombre = data.get('nuevo_nombre')

    if not nuevo_nombre:
        return jsonify({"error": "Nuevo nombre es requerido"}), 400
    
    ruta = os.path.join(app.config['archivos_subidos'], nombre)
    ruta_nueva = os.path.join(app.config['archivos_subidos'], nuevo_nombre)

    if not os.path.exists(ruta):
        return jsonify({"error": "El archivo no existe"}), 404
    
    try:
        os.rename(ruta, ruta_nueva)

        conexion = sqlite3.connect('BBDD_pdf.db')
        cursor = conexion.cursor()
        cursor.execute('UPDATE PDF SET nombre = ?, ruta = ? WHERE nombre = ?', (nuevo_nombre, ruta_nueva, nombre))
        conexion.commit()
        conexion.close()

        return jsonify({"mensaje": "Archivo actualizado con éxito"})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    

if __name__ == '__main__':
    app.run(port=5001, debug=True)




