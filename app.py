import json
from pymongo import MongoClient

# ─────────────────────────────────────────
#  CONEXIÓN
# ─────────────────────────────────────────
try:
    cliente = MongoClient("localhost", 27017)
    db = cliente["prueba3"]
    col_invitados = db["invitados"]
    col_eventos   = db["eventos"]
except Exception as ex:
    print(f"Error al conectar: {ex}")
    exit()


# ─────────────────────────────────────────
#  CARGA DE DATOS (solo si las colecciones están vacías)
# ─────────────────────────────────────────
def cargar_datos():
    if col_invitados.count_documents({}) == 0:
        with open("invitados.json", encoding="utf-8") as f:
            col_invitados.insert_many(json.load(f))
        print("✔ invitados.json cargado.")
    if col_eventos.count_documents({}) == 0:
        with open("eventos.json", encoding="utf-8") as f:
            col_eventos.insert_many(json.load(f))
        print("✔ eventos.json cargado.")


# ═════════════════════════════════════════
#  ACTIVIDAD 1 – Filtros básicos
# ═════════════════════════════════════════

def listar_eventos():
    print("\n── Todos los eventos ──")
    for e in col_eventos.find({}, {"_id": 0, "invitados": 0}):
        print(f"  [{e['codigo']}] {e['nombre']} | {e['fecha'][:10]} | {e['lugar']} | {e['categoria']}")


def invitados_activos():
    print("\n── Invitados con estado ACTIVO ──")
    for i in col_invitados.find({"estado": "activo"}, {"_id": 0}):
        print(f"  {i['nombre']} | {i['empresa']} | {i['correo']}")


def invitados_bloqueados():
    print("\n── Invitados BLOQUEADOS ──")
    for i in col_invitados.find({"estado": "bloqueado"}, {"_id": 0}):
        print(f"  {i['nombre']} | {i['empresa']} | {i['correo']}")


def eventos_por_categoria():
    cat = input("Categoría (charla / workshop / meetup): ").strip().lower()
    print(f"\n── Eventos de categoría: {cat} ──")
    for e in col_eventos.find({"categoria": cat}, {"_id": 0, "invitados": 0}):
        print(f"  [{e['codigo']}] {e['nombre']} | {e['fecha'][:10]} | {e['lugar']}")


def invitados_por_empresa():
    empresa = input("Nombre de empresa: ").strip()
    print(f"\n── Invitados de: {empresa} ──")
    for i in col_invitados.find({"empresa": empresa}, {"_id": 0}):
        print(f"  {i['nombre']} | {i['estado']} | {i['correo']}")


# ═════════════════════════════════════════
#  ACTIVIDAD 2 – Expresiones regulares
# ═════════════════════════════════════════

def buscar_por_nombre():
    texto = input("Texto a buscar en nombre (parcial): ").strip()
    regex = {"$regex": texto, "$options": "i"}
    print(f"\n── Invitados con '{texto}' en el nombre ──")
    for i in col_invitados.find({"nombre": regex}, {"_id": 0}):
        print(f"  {i['nombre']} | {i['empresa']}")


def buscar_por_dominio_correo():
    dominio = input("Dominio de correo (ej: empresa.cl): ").strip()
    regex = {"$regex": f"@{dominio}$", "$options": "i"}
    print(f"\n── Invitados con correo @{dominio} ──")
    for i in col_invitados.find({"correo": regex}, {"_id": 0}):
        print(f"  {i['nombre']} | {i['correo']}")


def buscar_eventos_por_nombre():
    texto = input("Texto en nombre del evento: ").strip()
    regex = {"$regex": texto, "$options": "i"}
    print(f"\n── Eventos con '{texto}' en el nombre ──")
    for e in col_eventos.find({"nombre": regex}, {"_id": 0, "invitados": 0}):
        print(f"  [{e['codigo']}] {e['nombre']} | {e['lugar']}")


# ─────────────────────────────────────────
#  MENÚ PRINCIPAL
# ─────────────────────────────────────────
def menu():
    opciones = {
        "1": ("Listar todos los eventos",             listar_eventos),
        "2": ("Invitados activos",                    invitados_activos),
        "3": ("Invitados bloqueados",                 invitados_bloqueados),
        "4": ("Eventos por categoría",                eventos_por_categoria),
        "5": ("Invitados por empresa",                invitados_por_empresa),
        "6": ("Buscar invitado por nombre (regex)",   buscar_por_nombre),
        "7": ("Buscar por dominio de correo (regex)", buscar_por_dominio_correo),
        "8": ("Buscar evento por nombre (regex)",     buscar_eventos_por_nombre),
        "0": ("Salir", None),
    }

    while True:
        print("\n" + "═" * 45)
        print("   GESTOR DE EVENTOS – prueba3")
        print("═" * 45)
        print("  ── Actividad 1: Filtros básicos ──")
        for k in ["1", "2", "3", "4", "5"]:
            print(f"  {k}. {opciones[k][0]}")
        print("  ── Actividad 2: Expresiones regulares ──")
        for k in ["6", "7", "8"]:
            print(f"  {k}. {opciones[k][0]}")
        print("  0. Salir")
        print("─" * 45)

        op = input("Selecciona una opción: ").strip()
        if op == "0":
            print("Hasta luego.")
            break
        elif op in opciones:
            try:
                opciones[op][1]()
            except Exception as ex:
                print(f"  Error: {ex}")
        else:
            print("  Opción no válida.")


# ─────────────────────────────────────────
#  INICIO
# ─────────────────────────────────────────
if __name__ == "__main__":
    cargar_datos()
    menu()
