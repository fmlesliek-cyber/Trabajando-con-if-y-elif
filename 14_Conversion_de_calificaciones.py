#14-Conversión de calificaciones

calificacion = float(input("Ingresa la calificación (0-100): "))
if 90 <= calificacion <= 100:
    letra = "A"
elif 80 <= calificacion < 90:
    letra = "B"
elif 70 <= calificacion < 80:
    letra = "C"
elif 60 <= calificacion < 70:
    letra = "D"
else:
    letra = "F"
print(f"La calificación en letra es: {letra}.")
