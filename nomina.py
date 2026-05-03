empleados = []

def registrar_empleado():
    print("\n --- Registrar Empleado ---")
    nombre = input("Nombre: ").strip()
    try:
        salario = float(input("Salario base: $"))
        dias = int(input("Días trabajados (1-30): "))
        empleados.append({"nombre": nombre, "salario_base": salario, "dias_trabajados": dias})
        print("✅ Registrado.")
    except ValueError:
        print("⚠️ Ingrese solo números válidos.")

def calcular_nomina():
    print("\n --- Cálculo de Nómina ---")
    if not empleados:
        print("⚠️ No hay empleados registrados.")
        return
    for emp in empleados:
        sal_prop = (emp["salario_base"] / 30) * emp["dias_trabajados"]
        aux = (160000 / 30) * emp["dias_trabajados"] if emp["salario_base"] < 2600000 else 0
        total = sal_prop + aux
        ded = total * 0.08
        neto = total - ded
        print(f"\n {emp['nombre']} | Devengado: ${total:,.0f} | Deducción 8%: -${ded:,.0f} | 💰 Neto: ${neto:,.0f}")

def main():
    while True:
        print("\n MENÚ NÓMINA\n1. Registrar\n2. Calcular Nómina\n3. Salir")
        op = input("Opción: ")
        if op == "1": registrar_empleado()
        elif op == "2": calcular_nomina()
        elif op == "3": break
        else: print("❌ Opción inválida")

if __name__ == "__main__":
    main()