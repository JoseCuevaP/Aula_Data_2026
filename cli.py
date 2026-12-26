from reports import generar_reporte     
from services import RegistroAcademico

def mostrar_menu():
    print("=== Registro Académico ===")
    print("1. Registar Estudiante")
    print("2. Buscar Estudiante por Codigo")
    print("3. Listar_estudiantes")
    print("4. Generar reporte")
    print("0. Salir")
    
def registrar(registro):
    codigo = input("Ingrese el código del estudiante (5 dígitos): ")
    nombre = input("Ingrese el nombre del estudiante: ")
    nota = float(input("Ingrese la nota del estudiante (0-20): "))
    try:
        estudiante = registro.registrar_estudiante(codigo, nombre, nota)
        print(f"Estudiante registrado: {estudiante}")
    except ValueError as e:
        print(f"Error al registrar estudiante: {e}")


def buscar(registro):
    codigo = input("Ingrese el código del estudiante a buscar: ")
    try:
        estudiante = registro.buscar_estudiante(codigo)
        if estudiante:
            print(f"Estudiante encontrado: {estudiante}")
        else:
            print("Estudiante no encontrado.")
    except ValueError as e: 
        print(f"Error al buscar estudiante: {e}")
        

def listar(registro):
    estudiantes = registro.listar_estudiantes()
    if estudiantes:
        print("Estudiantes Registrados:")
        for estudiante in estudiantes:
            print(f" - {estudiante}")
    else:
        print("No hay estudiantes registrados.")
        
        
def contar_por_estado(registro):
    conteo = registro.contar_por_estado()
    print("Conteo de Estudiantes por Estado:")
    for estado, cantidad in conteo.items():
        print(f" - {estado}: {cantidad}")

def ejecutar_menu():
    registro = RegistroAcademico()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            registrar(registro)
        elif opcion == "2":
            buscar(registro)
        elif opcion == "3":
            listar(registro)
        elif opcion == "4":
            reporte = generar_reporte(registro)
            print(reporte)
        elif opcion == "0":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")        

