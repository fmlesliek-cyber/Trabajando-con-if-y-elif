#12-Clasificación de números

num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))
num3 = float(input("Ingresa el tercer número: "))
if num1 == 0 or num2 == 0 or num3 == 0:
    print("Hay ceros.")
elif num1 > 0 and num2 > 0 and num3 > 0:
    print("Todos son positivos.")
elif num1 < 0 and num2 < 0 and num3 < 0:
    print("Todos son negativos.")
else:
    print("Son mixtos.")
