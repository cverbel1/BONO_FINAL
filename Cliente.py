from Node import Node
class Cliente(Node):
    def __init__(self, id, nombre, apellido, telefono, estatus):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.estatus = estatus

