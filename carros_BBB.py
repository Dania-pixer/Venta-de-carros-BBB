# Programa de gestión para "Carros Buenos, Bonitos y Baratos"

class Carro:
    def __init__(self, marca, modelo, precio):
        self.marca = marca
        self.modelo = modelo
        self.precio = precio

    def __str__(self):
        return f"{self.marca} {self.modelo} - ${self.precio}"

def mostrar_menu():
    print("\n===== Carros Buenos, Bonitos y Baratos =====")
    print("1. Ver inventario")
    print("2. Agregar carro")
    print("3. Vender carro")
    print("4. Salir")

def ver_inventario(inventario):
    print("\n--- Inventario Actual ---")
    if not inventario:
        print("No hay carros disponibles.")
    else:
        for i, carro in enumerate(inventario, start=1):
            print(f"{i}. {carro}")

def agregar_carro(inventario):
    marca = input("Ingrese la marca: ")
    modelo = input("Ingrese el modelo: ")
    precio = float(input("Ingrese el precio: "))
    inventario.append(Carro(marca, modelo, precio))
    print("✅ Carro agregado exitosamente.")

def vender_carro(inventario):
    ver_inventario(inventario)
    if inventario:
        opcion = int(input("Seleccione el número del carro a vender: "))
        if 1 <= opcion <= len(inventario):
            print(f"🚗 Carro vendido: {inventario[opcion - 1]}")
            inventario.pop(opcion - 1)
        else:
            print("❌ Opción inválida.")

def main():
    inventario = [
        Carro("Toyota", "Corolla", 35000),
        Carro("Chevrolet", "Spark", 18000),
        Carro("Mazda", "3", 40000)
    ]

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ver_inventario(inventario)
        elif opcion == "2":
            agregar_carro(inventario)
        elif opcion == "3":
            vender_carro(inventario)
        elif opcion == "4":
            print("👋 ¡Gracias por visitar Carros Buenos, Bonitos y Baratos!")
            break
        else:
            print("⚠️ Opción no válida.")

if __name__ == "__main__":
    main()
