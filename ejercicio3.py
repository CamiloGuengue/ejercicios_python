

parar = True

while parar:
    restringuida = ["carlos", "diego", "felipe"]

    nombre = input("ingrese su nombre (en minuscula): ")
    numero = int(input("Ingrese un numero: "))
    final = str(numero)[-1]

    multiplo = (numero % 2 == 0)
    termina_en_7 = (final == "7")

    if nombre in restringuida:
        print("No entra")
    elif multiplo or termina_en_7:
        print("Registrado con exito!")
        parar = False
    else:
        print("Acceso denegado: el número no cumple las condiciones")

    
    