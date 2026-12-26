"""Generación de reportes"""

def generar_reporte(registro):
    """Genera un reporte de estudiantes con sus notas y estados"""
    estudiantes = registro.listar_estudiantes()
    conteo = registro.contar_por_estado()
    lineas = ["Reporte de Estudiantes:\n",
              f"Total de Estudiantes: {registro.cantidad_estudiantes()}\n",
              f"Aprobados: {conteo['Aprobado']}\n",
              f"En Proceso: {conteo['En Proceso']}\n",
              f"Promedio de Notas: {registro.calcular_promedio():.2f}\n",
              "Detalle de Estudiantes:\n"]     
    lineas.extend(str(e) for e in estudiantes) if estudiantes else lineas.append("No hay estudiantes registrados.\n")       
    return "\n".join(lineas)



#   Son las mismas líneas que las comentadas, pero más legibles y fáciles de entender.   
#   if estudiantes:    
#      lineas.extend(str(e) for e in estudiantes)
#   else:
#      lineas.append("No hay estudiantes registrados.\n")

    