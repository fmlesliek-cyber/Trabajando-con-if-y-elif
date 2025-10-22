#11-Calculo de impuestos

salario = float(input("Ingresa tu salario mensual: "))
if salario < 10000:
    impuesto = 0
elif 10000 <= salario <= 30000:
    impuesto = salario * 0.10
else:
    impuesto = salario * 0.20
print(f"El impuesto a pagar es: ${impuesto:.2f}.")
