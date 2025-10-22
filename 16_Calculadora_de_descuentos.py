#16-Calculadora de descuentos

precio = float(input("Ingresa el precio del producto: "))
if precio < 50:
    descuento = 0
elif 50 <= precio <= 100:
    descuento = precio * 0.05
else:
    descuento = precio * 0.10
precio_final = precio - descuento
print(f"El precio final es: ${precio_final:.2f}.")
