import os
import json

carpeta_actual = os.path.dirname(os.path.abspath(__file__))
ruta_archivo = os.path.join(carpeta_actual, "base_datos.json")

class Tienda:
    productos = []
    puede_cargarse = True
    ultimo_id = 0

    def __init__(self, nombre_producto, precio_producto, id_producto=None):
        self.nombre_producto = nombre_producto
        self.precio_producto = precio_producto
        Tienda.productos.append(self)

        if id_producto is None:
            Tienda.ultimo_id += 1
            self.id = Tienda.ultimo_id
        else:
            self.id = id_producto
            if id_producto > Tienda.ultimo_id:
                Tienda.ultimo_id = id_producto

    def ver_info(self):
        print(f"Nombre: {self.nombre_producto}")
        print(f"Precio: {self.precio_producto}")
        print(f"ID: {self.id}")
        print("-"*20)

    @classmethod
    def crear_productos(cls):
        nombre_producto_usuario = input("Digite el nombre de un narcotico: ")
        precio_producto_usuario = float(input("Digite el precio del narcotico: "))
        cls(nombre_producto_usuario, precio_producto_usuario)

    @classmethod
    def eliminar_productos(cls):
        id_buscar = int(input("Digite el ID del producto: "))

        for producto in cls.productos:
            if producto.id == id_buscar:
                cls.productos.remove(producto)
                print(f"Producto: {producto.nombre_producto} eliminado")
                return
        else:
            print("Producto no encontrado con ese ID")

    @classmethod
    def cambiar_precio(cls):
        id_buscar = int(input("Digite el ID del producto a cambiar el precio: "))
        
        for producto in cls.productos:
            if producto.id == id_buscar:
                precio_usuario = float(input("Digite el nuevo precio: "))
                print(f"El producto {producto.nombre_producto} tiene un nuevo precio de: {precio_usuario}")
                producto.precio_producto =precio_usuario
                return
        else:
            print("Producto no encontrado con ese ID")

    @classmethod
    def ver_infos(cls):
        for narcoticos in cls.productos:
            narcoticos.ver_info()
            

    def a_diccionario(self):
        return{
            "nombre": self.nombre_producto,
            "precio": self.precio_producto,
            "id": self.id
        }

    @classmethod
    def desde_diccionario(cls, producto):
        return cls(producto["nombre"],producto["precio"],producto.get("id"))

    @classmethod
    def desde_JSON(cls):
        if not cls.puede_cargarse:
            return
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                cls.productos.clear()
                for producto in datos:
                    cls.desde_diccionario(producto)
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
                5 para eliminar un producto: 
                6 para cambiar el precio de un producto: 
                7 para salir: 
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
                        cls.eliminar_productos()
                    case 6:
                        cls.cambiar_precio()
                    case 7:
                        print("Hasta luego!!")
                        break
                    case _:
                        print("ERROR")
            except ValueError:
                print("ERROR, use un valor numerico (1-5)")

if __name__ == "__main__":
    Tienda.desde_JSON()
    print("ADVERTENCIA: Base de datos cargada automaticamente")
    Tienda.menu()
    



