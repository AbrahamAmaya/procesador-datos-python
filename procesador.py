with open('reporte_final.txt', 'w', encoding='utf-8') as archivo_reporte:
    
    archivo_reporte.write("REPORTE DE NOTAS FINALES\n")
    archivo_reporte.write("------------------------\n")

    with open('registro_estudiantes.csv', 'r', encoding='utf-8') as archivo_datos:
        next(archivo_datos) 
        
        for linea in archivo_datos:
            texto_limpio = linea.strip()
            lista_de_datos = texto_limpio.split(',')

            nombre = lista_de_datos[0]
            parcial1 = lista_de_datos[1]
            parcial2 = lista_de_datos[2]

            if parcial2 == 'error':
                parcial2 = '0'

            nota1 = int(parcial1)
            nota2 = int(parcial2)
            promedio = (nota1 + nota2) / 2

            if promedio >= 13:
                estado = "Aprobado"
            else:
                estado = "Reprobado"

            linea_resultado = f"Estudiante: {nombre} | Promedio: {promedio} | Estado: {estado}\n"
            
            archivo_reporte.write(linea_resultado)
            print(linea_resultado.strip())