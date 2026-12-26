""" Modelo del Dominio Académico """
""" @Property: Permite consulta un método como atributo """

from datetime import datetime

class Estudiante:
    """ Representa a un estudiante y su nota """
    NOTA_MINIMA = 13.0  # Nota mínima para aprobar
    
    def __init__(self, codigo, nombre, nota):
        self.codigo = codigo    
        self.nombre = nombre
        self._nota = 0.0
        self.actualizar_nota(nota)  # Validación al inicializar
        self.fecha_registro = datetime.now()
        
    def obtener_nota(self):
        return self.nota
    
    @property
    def nota(self):
#   Devuelve nota actual del estudiante
        return self._nota
    
    def obtener_estado(self):
        if self.nota >= self.NOTA_MINIMA:
            return "Aprobado"
        else:
            return "En Proceso"
        
    def actualizar_nota(self, nueva_nota):
        """ Actualiza la nota del estudiante con validación """
        if isinstance(nueva_nota, str):
            raise ValueError("La nota debe ser un número válido")
        if nueva_nota < 0 or nueva_nota > 20:
            raise ValueError("La nota debe estar entre 0 y 20")
        self._nota = nueva_nota
        
    def __str__(self):
        return f"Estudiante: {self.nombre}, Codigo: {self.codigo}, Nota: {self.nota:.2f}, Estado: {self.obtener_estado()}, Fecha de Registro: {self.fecha_registro.strftime('%Y-%m-%d %H:%M:%S')}"

# estudiante = Estudiante("12345", "Juan Perez", 15)
# print(estudiante)  # Acceso al método __str__()
    
# print(estudiante.obtener_nota())  # Acceso al método obtener_nota()
    
# print(estudiante.nota)  # Acceso a la propiedad nota
    