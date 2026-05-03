empleados = []

def registrar_empleado():
    print("\n📝 --- Registrar Empleado ---")
    nombre = input("Nombre: ").strip()
    try:
        salario = float(input("Salario base: $"))
        dias = int(input("Días trabajados (1-30): "))
        empleados.append({"nombre": nombre, "salario_base": salario, "dias_trabajados": dias})
        print("✅ Registrado.")
    except ValueError:
        print("⚠️ Ingrese solo números válidos.")

def calcular_nomina():
    pass 

def main():
    while True:
        print("\n🏢 MENÚ NÓMINA\n1. Registrar\n2. Calcular Nómina\n3. Salir")
        op = input("Opción: ")
        if op == "1": registrar_empleado()
        elif op == "2": calcular_nomina()
        elif op == "3": break
        else: print("❌ Opción inválida")

if __name__ == "__main__":
    main()