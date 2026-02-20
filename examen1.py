class Producto:
    def __init__(self,nombre,precio,cantidad):
        self.nombre=nombre
        self.precio=precio
        self.cantidad=cantidad

    def mostrar_info(self):
        print(f"producto: {self.nombre}")
        print(f"precio: {self.precio}")
        print(f"cantidad: {self.cantidad}")

    def valor_total(self):
        valor=self.precio * self.cantidad
        print(f"el valor total es: {valor}")
        
productos=[]
def agregar_producto():
    nombre = input ("nombre del producto: ")
    cantidad = int(input("cantidad: "))
    precio = int(input("precio: "))

    producto = Producto(nombre, precio, cantidad)
    productos.append(producto)
    print(f"producto: {nombre}, agregado exitosamente")

def mostrar_productos():
    if not productos:
        print("no hay productos en la lista")
        return
    print("\n Inventario:")

    for i, prod in enumerate(productos,1):
        print(f"{i}. {prod.mostrar_info()}")

print(f"===== MENÚ =====")
print(f"1. Agregar producto ")
print(f"2. Mostrar productos")
print(f"3. Salir")
opcion = int(input("elija una opcion:"))
if opcion == 1:
    agregar_producto()

elif opcion == 2:
    mostrar_productos()
elif opcion == 3:
    print("Hasta pronto")
else:
    print("Opcion invalida")