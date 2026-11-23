#  Sistema de Gestión de Inventario (POO + JSON)

¡Hola! :D Este es un proyecto práctico en **Python** enfocado en aplicar **Programación Orientada a Objetos (POO)** y persistencia de datos mediante archivos **JSON**.

*(Nota: Los datos de ejemplo son puramente ficticios y humorísticos para fines de aprendizaje; el enfoque del repositorio es 100% técnico).*

##  Conceptos técnicos aplicados
* **POO:** Uso de atributos de clase, métodos de instancia (`self`), `@classmethod` y `@staticmethod`.
* **Serialización y Persistencia:** Lectura y escritura dinámica en archivos `.json` (`json.load` / `json.dump`).
* **Control de Estado e Integridad:** Implementación de banderas de estado (`puede_cargarse`) y autocarga inicial para evitar sobrescrituras accidentales o duplicación de registros.
* **Manejo de Rutas y Excepciones:** Uso de rutas relativas dinámicas y bloques `try / except` (`FileNotFoundError`, `JSONDecodeError`).

## ▶ Cómo ejecutarlo
1. Clona este repositorio o descarga los archivos.
2. Ejecuta el archivo principal en tu terminal:
   ```bash
   python tienda.py
   ```
GRACIAS :D!!!!