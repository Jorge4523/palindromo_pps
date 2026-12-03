# Actividad de Evaluación: Testing en Python 3 (`charfun`)

- **Autor:** Jorge Peña Sobrado
- **Curso:** CETI (Curso de Especialización en Tecnologías de la Información / Ciberseguridad)
- **Asignatura:** Puesta en Producción Segura (PPS)

## Descripción

Aplicación en Python 3 que solicita frases por consola de forma repetida hasta que el usuario escribe `salir`, indicando si cada texto introducido es palíndromo o no.  
Se han corregido los fallos del script original y se ha añadido una suite completa de pruebas unitarias parametrizadas con `unittest`.

## Estructura del proyecto

```text
palindromo_pps/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── charfun/
│       ├── __init__.py
│       └── charfun.py
├── tests/
│   ├── __init__.py
│   └── test_charfun.py
├── .venv/
├── .gitignore
├── requirements.txt
├── DOCUMENTACION_PPS.md
└── README.md
```

## Cómo ejecutar el proyecto

### 1. Activar el entorno virtual

En Windows (PowerShell):
```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux / macOS:
```bash
source .venv/bin/activate
```

*(Si no existe `.venv`, créalo con `python -m venv .venv`.)*

### 2. Ejecutar el programa principal

```bash
python -m src.main
```

### 3. Ejecutar las pruebas unitarias

```bash
python -m unittest discover -s tests -v
```

## Mejoras realizadas respecto al código inicial

1. **Eliminación real de tildes y diéresis:** aunque el fichero original importaba `unicodedata`, no normalizaba el texto. Se usa `unicodedata.normalize("NFD", cadena)` filtrando la categoría `"Mn"`.
2. **Bucle interactivo completo:** el enunciado pedía preguntar repetidas veces hasta escribir `salir`, pero el código inicial solo preguntaba una vez.
3. **Protección con `if __name__ == "__main__":`** para poder importar `esPalindromo` desde los tests sin bloquear la ejecución con `input()`.
4. **Validación defensiva de entradas:** si se pasa algo que no sea `str` (`None`, `int`, `list`, `bool`, etc.), se lanza `TypeError`; si la cadena queda vacía tras limpiar símbolos, devuelve `False`.
5. **Tests parametrizados con `unittest.TestCase` y `subTest`**, facilitando ampliar los casos de prueba.
