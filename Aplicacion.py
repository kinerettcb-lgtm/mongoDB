from pymongo import MongoClient

# Conexión a MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["prueba3"]

# Colecciones
invitados = db["invitados"]
eventos = db["eventos"]

def consultar_eventos():
    print("\n--- Consulta de eventos ---")
    for evento in eventos.find():
        print(evento)

def filtrar_invitados_por_estado(estado):
    print(f"\n--- Invitados con estado: {estado} ---")
    for invitado in invitados.find({"estado_confirmacion": estado}):
        print(invitado)

def buscar_invitados_regex(patron):
    print(f"\n--- Búsqueda con regex: {patron} ---")
    for invitado in invitados.find({"nombre": {"$regex": patron, "$options": "i"}}):
        print(invitado)

def invitados_por_evento():
    print("\n--- Invitados asociados a eventos ---")
    pipeline = [
        {
            "$lookup": {
                "from": "invitados",
                "localField": "id_evento",
                "foreignField": "evento_id",
                "as": "lista_invitados"
            }
        }
    ]
    for resultado in eventos.aggregate(pipeline):
        print(resultado)

def menu():
    while True:
        print("\nGestor de Eventos e Invitados")
        print("1. Consultar eventos")
        print("2. Filtrar invitados por estado")
        print("3. Buscar invitados con regex")
        print("4. Mostrar invitados por evento ($lookup)")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            consultar_eventos()
        elif opcion == "2":
            estado = input("Ingresa estado (Confirmado/Pendiente/Rechazado): ")
            filtrar_invitados_por_estado(estado)
        elif opcion == "3":
            patron = input("Ingresa patrón de búsqueda: ")
            buscar_invitados_regex(patron)
        elif opcion == "4":
            invitados_por_evento()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    menu()
