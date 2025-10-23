from Node import Node
from Cliente import Cliente
id = 0
class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def agregar_cliente(self, nombre, apellido, telefono,id, estatus):
        # cliente = {
        #     "id" : id,
        #     "nombre": nombre,
        #     "apellido": apellido,
        #     "telefono" : telefono,
        #     "activo": True
        # }
        nuevo = Cliente(id, nombre, apellido, telefono, estatus)
        
        if not self.head:
            self.tail = nuevo
            self.head = self.tail
        else:
            self.tail.next = nuevo
            nuevo.prev = self.tail
            self.tail = nuevo
        
        print("El cliente se ha registrado")


    def listar_clientes(self):

        if not self.head:
            print("No hay clientes registrados")
            return
        
        curr = self.head
        print("Lista de clientes:")
        while curr:
            if not curr.estatus:
                curr.estado = "inactivo"
            print(f"ID: {curr.id} \nNombre: {curr.nombre} \nApellido: {curr.apellido} \nTelefono: {curr.telefono} \nEstado: {curr.estatus}")
            curr = curr.next

    def eliminar_cliente(self, id):
        curr = self.head
        while curr:
            if curr.data["id"] == int(id):
                curr.data["activo"] = False
                print(f"Cliente con id {id} marcado como inactivo.")
                return
            curr = curr.next
        print("No se encontró un cliente con ese número de id.")
    

lista = DoublyLinkedList()

while True:
        print("--- MENu PRINCIPAL ---")
        print("1. Registrar cliente")
        print("2. Listar clientes")
        print("3. Eliminar (marcar inactivo)")
        print("4. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            telefono = input("Teléfono: ")
            estatus = "activo"
            lista.agregar_cliente(nombre, apellido, telefono,id,estatus)
            id = id + 1

        elif opcion == "2":
            lista.listar_clientes()

        elif opcion == "3":
            i_d= input("id del cliente a eliminar: ")
            lista.eliminar_cliente(i_d)

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida.")