# Sistema de gestión de mascotas

**Estudiante:** Jaime Ronaldo Teanga Portilla

Este proyecto presenta dos programas en Python para registrar y mostrar el
nombre, la especie y la edad de mascotas.

## Programación tradicional

El archivo `programacion_tradicional/tradicional.py` usa variables y funciones
para solicitar y mostrar los datos de una mascota. No define clases ni crea
objetos propios.

Para ejecutarlo carpeta:

```bash
python programacion_tradicional/tradicional.py
```

## Programación Orientada a Objetos

La clase `Mascota`, definida en `programacion_poo/mascota.py`, agrupa los
atributos `nombre`, `especie` y `edad`, además de los métodos
`mostrar_informacion()` y `hacer_sonido()`. En `programacion_poo/main.py` se
registran dos mascotas, se crean sus objetos y se ejecutan ambos métodos.
Esta clase abstrae los datos y comportamientos comunes de una mascota en una
representación que el programa puede reutilizar.

Para ejecutarlo carpeta:

```bash
python programacion_poo/main.py
```

## Reflexión

En la programación tradicional, los datos se guardan en variables y las
funciones realizan operaciones sobre ellos; para este ejemplo es una solución
directa y sencilla. En la Programación Orientada a Objetos, cada mascota reúne
sus propios atributos y comportamientos en un objeto creado a partir de una
clase. Esto facilita representar varias mascotas y mantener juntas las
operaciones relacionadas con sus datos.
