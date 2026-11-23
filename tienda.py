import os
import json

carpeta_actual = os.path.dirname(os.path.abspath(__file__))
ruta_archivo = os.path.join(carpeta_actual, "base_datos.json")

class Tienda:
    productos = []
    puede_cargarse = True

    def __init__(self, nombre_producto, precio_producto):
        self.nombre_producto = nombre_producto
        self.precio_producto = precio_producto
        Tienda.productos.append(self)

    def ver_info(self):
        print(f"Nombre: {self.nombre_producto}")
        print(f"Precio: {self.precio_producto}")
        print("-"*20)

    @classmethod
    def crear_productos(cls):
        nombre_producto_usuario = input("Digite el nombre de un narcotico: ")
        precio_producto_usuario = int(input("Digite el precio del narcotico: "))
        cls(nombre_producto_usuario, precio_producto_usuario)

    @classmethod
    def ver_infos(cls):
        for narcoticos in cls.productos:
            narcoticos.ver_info()
            

    def a_diccionario(self):
        return{
            "nombre": self.nombre_producto,
            "precio": self.precio_producto
        }

    @classmethod
    def desde_diccionario(cls, producto):
        return cls(producto["nombre"],producto["precio"])

    @classmethod
    def desde_JSON(cls):
        if not cls.puede_cargarse:
            return
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                cls.productos.clear()
                for producto in datos:
                    cls(producto["nombre"],producto["precio"])
                cls.puede_cargarse = False
        except (FileNotFoundError, json.JSONDecodeError):
            cls.productos = []

    @classmethod
    def a_JSON(cls):
        lista_guardado = []
        for producto in cls.productos:
            lista_guardado.append(producto.a_diccionario())
        
        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            json.dump(lista_guardado, archivo, indent=4, ensure_ascii=False)
            cls.puede_cargarse = True

    @classmethod
    def menu(cls):
        while True:
            try:
                opcion = int(input("""
                Bienvenido a narcoticos el chamo elija:
                1 para agregar un producto: 
                2 para ver informacion de los productos: 
                3 para guardar en la base de datos: 
                4 para cargar los productos:
                5 para salir: 
                elija :D :   """))

                match opcion:
                    case 1:
                        cls.crear_productos()
                    case 2:
                        cls.ver_infos()
                    case 3:
                        cls.a_JSON()
                    case 4:
                        cls.desde_JSON()
                    case 5:
                        print("Hasta luego!")
                        break
                    case _:
                        print("ERROR")
            except ValueError:
                print("ERROR, use un valor numerico (1-5)")

if __name__ == "__main__":
    Tienda.desde_JSON()
    print("ADVERTENCIA: Base de datos cargada automaticamente")
    Tienda.menu()
    



