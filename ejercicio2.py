#ejercicio 2


edad = int(input("Ingrese su edad: "))
licencia = input("¿Tiene licencia de conducion? S/N: ")
vehiculo = input("¿TIene vehiculo propio? S/N : ")

if edad >= 18 and licencia == "S" and vehiculo == "S":
    print("Es apto ")
elif edad < 18 and licencia == "S" or licencia == "N" and vehiculo == "S" or vehiculo == "N":
    print("No apto")

else: 
    print("vuelve a intentar")