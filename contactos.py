import json
from pathlib import Path

RUTA = Path(__file__).parent / "data" / "contactos.json"

def cargar_contactos():
    if not RUTA.exists():
        return []
    with open(RUTA, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_contactos(contactos):
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(contactos, f, indent=4, ensure_ascii=False)

def agregar_contacto(nombre, telefono, correo):
    contactos = cargar_contactos()
    nuevo = {"nombre": nombre, "telefono": telefono, "correo": correo}
    contactos.append(nuevo)
    guardar_contactos(contactos)
    print(f"✅ Contacto '{nombre}' agregado correctamente.")

def listar_contactos():
    contactos = cargar_contactos()
    if not contactos:
        print("No hay contactos registrados.")
        return
    for i, c in enumerate(contactos, start=1):
        print(f"{i}. {c['nombre']} - {c['telefono']} - {c['correo']}")

def buscar_contacto(nombre):
    contactos = cargar_contactos()
    resultados = [c for c in contactos if nombre.lower() in c["nombre"].lower()]
    if resultados:
        for c in resultados:
            print(f"🔎 {c['nombre']} - {c['telefono']} - {c['correo']}")
    else:
        print("No se encontraron coincidencias.")

def eliminar_contacto(nombre):
    contactos = cargar_contactos()
    nuevos = [c for c in contactos if c["nombre"].lower() != nombre.lower()]
    if len(nuevos) == len(contactos):
        print("Contacto no encontrado.")
    else:
        guardar_contactos(nuevos)
        print(f"🗑️ Contacto '{nombre}' eliminado.")
