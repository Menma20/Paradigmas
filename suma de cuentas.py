print("\nBienvenido a la suma de cuentas de ginBar\n")

cuenta1 = float(input("Ingrese el monto de la primera cuenta: \n"))
cuenta2 = float(input("Ingrese el monto de la segunda cuenta: \n"))

iva = 0.16
cuenta1_con_iva = cuenta1 * (1 + iva)
cuenta2_con_iva = cuenta2 * (1 + iva)

print(f"El monto de la primera cuenta con IVA es: {cuenta1_con_iva}\n")
print(f"El monto de la segunda cuenta con IVA es: {cuenta2_con_iva}\n")

def suma_cuentas(cuenta1, cuenta2):
    return cuenta1 + cuenta2
total = suma_cuentas(cuenta1_con_iva, cuenta2_con_iva)

print(f"El total de las cuentas con IVA es: {total}\n")