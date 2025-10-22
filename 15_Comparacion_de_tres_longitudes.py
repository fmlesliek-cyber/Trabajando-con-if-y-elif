#15-Comparación de tres longitudes

a = float(input("Ingresa la longitud del primer lado: "))
b = float(input("Ingresa la longitud del segundo lado: "))
c = float(input("Ingresa la longitud del tercer lado: "))
if a + b > c and a + c > b and b + c > a:
    print("Pueden formar un triángulo.")
else:
    print("No pueden formar un triángulo.")
