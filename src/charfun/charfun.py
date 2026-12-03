r"""
charfun.py
Programa que determina si una cadena proporcionada por el usuario es palíndroma.
Para ello se preguntará por teclado al usuario tantas veces como quiera hasta
que escriba la palabra "salir".

Última modificación: 03/12/2026
Autor: Jorge Peña Sobrado (CETI - PPS)
Dependencias: unicodedata (librería estándar de Python)
"""

import unicodedata


def esPalindromo(cadena):
    """
    Función que verifica si una cadena de texto es palíndroma.

    Ignora espacios, signos de puntuación, mayúsculas/minúsculas,
    tildes y diéresis.

    Args:
        cadena (str): Cadena de texto a evaluar.

    Returns:
        bool: True si la cadena es palíndroma, False en caso contrario.

    Raises:
        TypeError: Si el argumento recibido no es de tipo str.
    """
    # Validación defensiva: no asumimos que el llamador pase siempre un str.
    # Tipos como None, int, float, list, dict o bool lanzan TypeError.
    if not isinstance(cadena, str):
        raise TypeError(
            f"Se esperaba una cadena de texto (str), pero se recibió {type(cadena).__name__}."
        )

    # Normalizamos a NFD para descomponer caracteres acentuados (ej. 'á' -> 'a' + '´')
    # y eliminamos las marcas diacríticas (categoría Unicode 'Mn') para ignorar
    # tildes y diéresis antes de filtrar los caracteres alfanuméricos.
    cadena_sin_tildes = "".join(
        char
        for char in unicodedata.normalize("NFD", cadena)
        if unicodedata.category(char) != "Mn"
    )

    # Convertimos a minúsculas con casefold() (más robusto que lower() en Unicode)
    # y nos quedamos únicamente con los caracteres alfanuméricos.
    cadena_limpia = "".join(
        char.casefold() for char in cadena_sin_tildes if char.isalnum()
    )

    # Particularidad: una cadena vacía o compuesta solo por espacios/signos de
    # puntuación no contiene caracteres evaluables, por lo que devolvemos False.
    if not cadena_limpia:
        return False

    # Comparamos la cadena limpia con su inverso.
    return cadena_limpia == cadena_limpia[::-1]


def ejecutar_programa():
    """
    Ejecuta el bucle interactivo por consola solicitando frases al usuario
    hasta que introduzca la palabra 'salir' (sin importar mayúsculas o espacios).
    """
    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")

        if frase.strip().lower() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


# Protegemos la ejecución interactiva para poder importar esPalindromo desde
# los tests unitarios sin que el programa se quede bloqueado esperando input().
if __name__ == "__main__":
    ejecutar_programa()
