MiniSQL-U

Proyecto académico que implementa un mini-lenguaje de consultas para gestionar **estudiantes** y **cursos**.  
El compilador valida instrucciones tipo `INSERT` y `SHOW` con análisis léxico, sintáctico y semántico.

---

Requisitos

- Python 3.12+
[Descargar aquí](https://www.python.org/downloads/windows/)  
- pip (se instala junto con Python normalmente).

Durante la instalación, marca la casilla:  
"Add Python to PATH"

---

Archivos del proyecto

- `minisqlu.py` → Código fuente principal.  
- `programa.txt` → Archivo con las instrucciones a procesar.  
- `README.md` → Este documento.  

---

Ejemplo de entrada (`programa.txt`)

```txt
INSERT estudiante Juan 2025-12345;
INSERT curso Compiladores SIS305;
SHOW estudiante Juan;
SHOW curso MAT101;
INSERT curso BasesDeDatos MATH01; # Error en formato
