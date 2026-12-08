from mascota import Mascota


def registrar_mascota(numero):
    """Solicita los datos y crea un objeto Mascota."""
    print(f"\nRegistro de la mascota {numero}")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")

    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese la edad como un número entero.")

    return Mascota(nombre, especie, edad)


# Se crean dos objetos de la clase Mascota con datos ingresados por teclado.
mascota_1 = registrar_mascota(1)
mascota_2 = registrar_mascota(2)

# Cada objeto ejecuta los métodos definidos en la clase.
for mascota in (mascota_1, mascota_2):
    mascota.mostrar_informacion()
    mascota.hacer_sonido()
    
