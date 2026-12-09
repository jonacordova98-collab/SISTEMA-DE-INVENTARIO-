import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "inventario.json"


def cargar_inventario():
    """Carga los productos desde el archivo JSON."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
            return datos if isinstance(datos, list) else []
    except (json.JSONDecodeError, OSError):
        print("No se pudo cargar el inventario. Se iniciará con una lista vacía.")
        return []


def guardar_inventario(inventario):
    """Guarda los productos en el archivo JSON."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as archivo:
        json.dump(inventario, archivo, ensure_ascii=False, indent=4)


def pedir_entero(mensaje):
    """Solicita un número entero sin permitir valores negativos."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("El valor no puede ser negativo.")
                continue
            return valor
        except ValueError:
            print("Ingrese un número entero válido.")


def buscar_por_id(inventario, codigo):
    """Busca un producto por su código."""
    for producto in inventario:
        if producto["codigo"] == codigo:
            return producto
    return None


def registrar_producto(inventario):
    """Agrega un producto nuevo al inventario."""
    codigo = input("Código del producto: ").strip()

    if buscar_por_id(inventario, codigo):
        print("Ya existe un producto con ese código.")
        return

    nombre = input("Nombre del producto: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    cantidad = pedir_entero("Cantidad disponible: ")
    precio = pedir_entero("Precio unitario: ")

    inventario.append({
        "codigo": codigo,
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio,
    })
    guardar_inventario(inventario)
    print("Producto registrado correctamente.")


def listar_productos(inventario):
    """Muestra todos los productos registrados."""
    if not inventario:
        print("No hay productos registrados.")
        return

    print("\n--- INVENTARIO ---")
    for producto in inventario:
        estado = "STOCK BAJO" if producto["cantidad"] < 5 else "Disponible"
        print(
            f"Código: {producto['codigo']} | "
            f"Nombre: {producto['nombre']} | "
            f"Cantidad: {producto['cantidad']} | "
            f"Precio: ${producto['precio']} | "
            f"Estado: {estado}"
        )


def actualizar_producto(inventario):
    """Actualiza el nombre, cantidad o precio de un producto."""
    codigo = input("Ingrese el código del producto: ").strip()
    producto = buscar_por_id(inventario, codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    nuevo_nombre = input("Nuevo nombre (Enter para conservar): ").strip()
    if nuevo_nombre:
        producto["nombre"] = nuevo_nombre

    respuesta = input("¿Actualizar cantidad? (s/n): ").lower()
    if respuesta == "s":
        producto["cantidad"] = pedir_entero("Nueva cantidad: ")

    respuesta = input("¿Actualizar precio? (s/n): ").lower()
    if respuesta == "s":
        producto["precio"] = pedir_entero("Nuevo precio: ")

    guardar_inventario(inventario)
    print("Producto actualizado correctamente.")


def eliminar_producto(inventario):
    """Elimina un producto después de confirmar la acción."""
    codigo = input("Ingrese el código del producto: ").strip()
    producto = buscar_por_id(inventario, codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    confirmar = input(f"¿Eliminar '{producto['nombre']}'? (s/n): ").lower()
    if confirmar == "s":
        inventario.remove(producto)
        guardar_inventario(inventario)
        print("Producto eliminado correctamente.")
    else:
        print("Operación cancelada.")


def buscar_producto(inventario):
    """Busca coincidencias por código o nombre."""
    termino = input("Ingrese código o nombre: ").strip().lower()

    resultados = [
        producto for producto in inventario
        if termino in producto["codigo"].lower()
        or termino in producto["nombre"].lower()
    ]

    if not resultados:
        print("No se encontraron coincidencias.")
        return

    for producto in resultados:
        print(
            f"Código: {producto['codigo']} | "
            f"Nombre: {producto['nombre']} | "
            f"Cantidad: {producto['cantidad']} | "
            f"Precio: ${producto['precio']}"
        )


def mover_stock(inventario, tipo):
    """Registra una entrada o salida de stock."""
    codigo = input("Ingrese el código del producto: ").strip()
    producto = buscar_por_id(inventario, codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    cantidad = pedir_entero("Cantidad: ")

    if tipo == "entrada":
        producto["cantidad"] += cantidad
        accion = "Entrada"
    else:
        if cantidad > producto["cantidad"]:
            print("Stock insuficiente para realizar la salida.")
            return
        producto["cantidad"] -= cantidad
        accion = "Salida"

    guardar_inventario(inventario)
    print(f"{accion} registrada correctamente.")


def mostrar_menu():
    print("\n===== SISTEMA DE INVENTARIO =====")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Registrar entrada")
    print("7. Registrar salida")
    print("8. Mostrar stock bajo")
    print("0. Salir")


def main():
    inventario = cargar_inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(inventario)
        elif opcion == "2":
            listar_productos(inventario)
        elif opcion == "3":
            buscar_producto(inventario)
        elif opcion == "4":
            actualizar_producto(inventario)
        elif opcion == "5":
            eliminar_producto(inventario)
        elif opcion == "6":
            mover_stock(inventario, "entrada")
        elif opcion == "7":
            mover_stock(inventario, "salida")
        elif opcion == "8":
            bajos = [p for p in inventario if p["cantidad"] < 5]
            if bajos:
                for producto in bajos:
                    print(
                        f"Código: {producto['codigo']} | "
                        f"Nombre: {producto['nombre']} | "
                        f"Cantidad: {producto['cantidad']}"
                    )
            else:
                print("No existen productos con stock bajo.")
        elif opcion == "0":
            print("Gracias por usar el sistema.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
