
cuentaNegativo = 0
cuentaPositivo = 0
flag = True

while flag:
    edad = int(input("Ingrese su edad\n"))

    if edad <= 0:
        flag = False
        continue

    liked = input("¿Te gusta programar? (si/no)\n").lower()

    if liked == "":
        print("Respuesta vacía, intente de nuevo")
        continue

    if liked == "si":
        cuentaPositivo += 1
    elif liked == "no":
        cuentaNegativo += 1
    else:
        print("Respuesta inválida, use 'si' o 'no'")
        continue

print(f"Total de respuestas positivas: {cuentaPositivo}")
print(f"Total de respuestas negativas: {cuentaNegativo}")
