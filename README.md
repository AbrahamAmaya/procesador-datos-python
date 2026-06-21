Procesador de Datos de Estudiantes

Este es un script en Python diseñado para procesar registros de calificaciones en formato CSV, aplicar validaciones lógicas (manejo de errores de tipeo) y generar un reporte final automatizado.

🚀 Características

Lectura de archivos .csv descartando cabeceras.

Limpieza y formateo de datos (.strip(), .split()).

Manejo de excepciones básicas (conversión de texto erróneo a valores numéricos seguros).

Cálculo de promedios y evaluación lógica (Aprobado/Reprobado).

Generación automática de un reporte en .txt.

🛠️ Tecnologías utilizadas

Python 3.x

Manejo de I/O nativo (sin librerías externas).

📂 Estructura del Proyecto

procesador.py: El script principal con toda la lógica.

registro_estudiantes.csv: El archivo de origen con los datos crudos.

reporte_final.txt: El archivo autogenerado con los resultados limpios.

💡 Cómo ejecutarlo

Clona este repositorio o descarga los archivos.

Abre una terminal en la carpeta del proyecto.

Ejecuta el comando:

python procesador.py


Revisa el nuevo archivo reporte_final.txt generado en la misma carpeta.
