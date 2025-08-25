# 📦 Clase Producto: representa un producto en el inventario
class Producto:
    def __init__(self, id, nombre, cantidad, precio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        # Formato para guardar en archivo: id,nombre,cantidad,precio
        return f"{self.id},{self.nombre},{self.cantidad},{self.precio}"