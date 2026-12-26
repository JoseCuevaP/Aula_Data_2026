"""Servicios y Reglas de Negocio"""

from models import Estudiante
from validators import validar_codigo, validar_nombre, validar_nota

class RegistroAcademico:
    """Clase que representa el registro académico de estudiantes"""
        
    def __init__(self):
        self.estudiantes = {}
        
    def registrar_estudiante(self, codigo, nombre, nota):
        """Agrega un nuevo estudiante al registro académico"""
        codigo = validar_codigo(codigo)
        nombre = validar_nombre(nombre)
        nota = validar_nota(nota)
        if codigo in self.estudiantes:
            raise ValueError(f"El estudiante con código {codigo} ya está registrado.")
        estudiante = Estudiante(codigo, nombre, nota)
        self.estudiantes[codigo] = estudiante
        return estudiante
        
    def obtener_estudiante(self):
        """Devuelve la información de un estudiante específico"""
        return self.estudiantes
    
    def buscar_estudiante(self, codigo):
        """Busca un estudiante por su código"""
        codigo = validar_codigo(codigo)
        estudiante = self.estudiantes.get(codigo)
        if estudiante is None:
            raise ValueError(f"No se encontró estudiante con código {codigo}")
        return estudiante
    
    def listar_estudiantes(self):
        """Devuelve una lista de todos los estudiantes registrados"""
        return sorted(self.estudiantes.values(), key=lambda e: e.nombre)
    
    def calcular_promedio(self):
        """Calcula el promedio de notas de los estudiantes registrados"""
        if not self.estudiantes:
            return 0.0
        total_notas = sum(estudiante.nota for estudiante in self.estudiantes.values())
        return total_notas / len(self.estudiantes)
    
    def contar_por_estado(self):
        """Cuenta cuántos estudiantes tienen un estado específico (Aprobado o En Proceso)"""
        conteo = {"Aprobado": 0, "En Proceso": 0}
        for estudiante in self.estudiantes.values():
            estado = estudiante.obtener_estado()
            conteo[estado] += 1
        return conteo
    
    def cantidad_estudiantes(self):
        """Devuelve la cantidad total de estudiantes registrados"""
        return len(self.estudiantes)
    