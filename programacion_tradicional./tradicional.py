# Programa tradicional: los datos se manejan con variables y funciones.
nombre = ""
especie = ""
edad = 0


def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota."""
    global nombre, especie, edad

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese la edad como un número entero.")


def mostrar_informacion():
    """Muestra de forma organizada los datos registrados."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")


# Flujo principal del programa.
registrar_mascota()
mostrar_informacion()
