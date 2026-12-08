class Mascota:
    """Representa una mascota y reúne sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Atributos que describen a cada objeto Mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Imprime los datos de esta mascota."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido de acuerdo con la especie."""
        sonidos = {"perro": "guau", "gato": "miau"}
        sonido = sonidos.get(self.especie.strip().lower(), "un sonido")
        print(f"{self.nombre} hace {sonido}.")
