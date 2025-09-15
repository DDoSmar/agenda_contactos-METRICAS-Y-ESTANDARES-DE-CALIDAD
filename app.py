from contactos import (
    agregar_contacto,
    listar_contactos,
    buscar_contacto,
    eliminar_contacto
)

def menu():
    while True:
        print("\n===== AGENDA DE CONTACTOS =====")
        print("1. Agregar contacto")
        print("2. Listar contactos")
        print("3. Buscar contacto")
        print("4. Eliminar contacto")
        print("5. Salir")
        opcion = input("Elija una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            telefono = input("Teléfono: ")
            correo = input("Correo: ")
            agregar_contacto(nombre, telefono, correo)

        elif opcion == "2":
            listar_contactos()

        elif opcion == "3":
            nombre = input("Nombre a buscar: ")
            buscar_contacto(nombre)

        elif opcion == "4":
            nombre = input("Nombre a eliminar: ")
            eliminar_contacto(nombre)

        elif opcion == "5":
            print("Hasta pronto 👋")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    menu()
