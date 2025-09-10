import re

# ==============================
# Expresiones regulares (semántica)
# ==============================
regex_estudiante = re.compile(r"^202[0-9]-[0-9]{5}$")
regex_curso = re.compile(r"^[A-Z]{3}[0-9]{3}$")
regex_nombre = re.compile(r"^[A-Za-z]+$")

# ==============================
# Función principal de análisis
# ==============================
def procesar_instruccion(linea):
    linea = linea.strip()

    # Verificar ;
    if not linea.endswith(";"):
        return "Error: instrucción sin punto y coma"

    # Quitar el ;
    tokens = linea[:-1].split()

    if not tokens:
        return "Error: instrucción vacía"

    # ==============================
    # INSERT
    # ==============================
    if tokens[0] == "INSERT":
        if len(tokens) != 4:
            return "Error: sintaxis inválida en INSERT"

        tipo, nombre, codigo = tokens[1], tokens[2], tokens[3]

        if tipo == "estudiante":
            if not regex_nombre.match(nombre):
                return f"Error: nombre de estudiante inválido ({nombre})"
            if not regex_estudiante.match(codigo):
                return f"Error: código de estudiante inválido ({codigo})"
            return "Instrucción válida: ejecutada"

        elif tipo == "curso":
            if not regex_nombre.match(nombre):
                return f"Error: nombre de curso inválido ({nombre})"
            if not regex_curso.match(codigo):
                return f"Error: código de curso inválido ({codigo})"
            return "Instrucción válida: ejecutada"

        else:
            return f"Error: tipo desconocido en INSERT ({tipo})"

    # ==============================
    # SHOW
    # ==============================
    elif tokens[0] == "SHOW":
        if len(tokens) != 3:
            return "Error: sintaxis inválida en SHOW"

        tipo, valor = tokens[1], tokens[2]

        if tipo == "estudiante":
            if not regex_nombre.match(valor):
                return f"Error: nombre de estudiante inválido ({valor})"
            return "Instrucción válida: ejecutada"

        elif tipo == "curso":
            if not regex_curso.match(valor):
                return f"Error: código de curso inválido ({valor})"
            return "Instrucción válida: ejecutada"

        else:
            return f"Error: tipo desconocido en SHOW ({tipo})"

    else:
        return f"Error: instrucción desconocida ({tokens[0]})"

# ==============================
# Programa principal
# ==============================
def main():
    try:
        with open("programa.txt", "r", encoding="utf-8") as f:
            lineas = f.readlines()

        for linea in lineas:
            linea = linea.strip()
            # Ignorar líneas vacías o comentarios
            if not linea or linea.startswith("#"):
                continue
            print(procesar_instruccion(linea))

    except FileNotFoundError:
        print("Error: no se encontró el archivo programa.txt")


if __name__ == "__main__":
    main()
