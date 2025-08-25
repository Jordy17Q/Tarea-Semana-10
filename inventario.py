import os

class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    partes = linea.strip().split(",")
                    if len(partes) == 4:
                        id_p, nombre, cantidad, precio = partes
                        from producto import Producto
                        self.productos.append(Producto(id_p, nombre, int(cantidad), float(precio)))
            print("✅ Inventario cargado correctamente.")
        except FileNotFoundError:
            print("⚠️ Archivo no encontrado. Se creará uno nuevo al guardar.")
        except PermissionError:
            print("❌ No tienes permiso para leer el archivo.")
        except Exception as e:
            print(f"❌ Error inesperado al cargar el archivo: {e}")

    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                for p in self.productos:
                    f.write(f"{p.id},{p.nombre},{p.cantidad},{p.precio}\n")
            print("✅ Cambios guardados en el archivo.")
        except PermissionError:
            print("❌ No tienes permiso para escribir en el archivo.")
        except Exception as e:
            print(f"❌ Error inesperado al guardar el archivo: {e}")

    def añadir_producto(self, producto):
        self.productos.append(producto)
        print(f"✅ Producto '{producto.nombre}' añadido.")
        self.guardar_en_archivo()

    def eliminar_producto(self, id_producto):
        original = len(self.productos)
        self.productos = [p for p in self.productos if p.id != id_producto]
        if len(self.productos) < original:
            print(f"✅ Producto con ID '{id_producto}' eliminado.")
        else:
            print(f"⚠️ Producto con ID '{id_producto}' no encontrado.")
        self.guardar_en_archivo()

    def actualizar_producto(self, producto_actualizado):
        for i, p in enumerate(self.productos):
            if p.id == producto_actualizado.id:
                self.productos[i] = producto_actualizado
                print(f"✅ Producto con ID '{p.id}' actualizado.")
                self.guardar_en_archivo()
                return
        print(f"⚠️ Producto con ID '{producto_actualizado.id}' no encontrado.")

    def buscar_producto(self, nombre):
        encontrados = [p for p in self.productos if p.nombre.lower() == nombre.lower()]
        if encontrados:
            print("🔍 Productos encontrados:")
            for p in encontrados:
                print(f"- ID: {p.id}, Nombre: {p.nombre}, Cantidad: {p.cantidad}, Precio: ${p.precio:.2f}")
        else:
            print(f"⚠️ No se encontró ningún producto con el nombre '{nombre}'.")

    def mostrar_productos(self):
        if not self.productos:
            print("📦 El inventario está vacío.")
        else:
            print("\n📋 Inventario actual:")
            for p in self.productos:
                print(f"- ID: {p.id}, Nombre: {p.nombre}, Cantidad: {p.cantidad}, Precio: ${p.precio:.2f}")