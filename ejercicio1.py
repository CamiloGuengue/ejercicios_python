 #ejercicio 1

edad = int(input("Ingrese su edad: "))

nivelEducativo = input("¿Nivel educativo actual? ¿Estudia, trabaja, nada o  Jubilado?: ")

if edad < 6 and edad > 0:
    print(f"Infante")
elif edad >= 6 and edad <= 17 and nivelEducativo == "estudia":
    print("Estudiante Escolar")
elif edad >= 18 and edad <= 25 and nivelEducativo == "estudia":
    print("Universitario")
elif edad > 25 and edad <= 60 and nivelEducativo == "trabaja":
    print("Adulto activo")
elif edad > 60 and nivelEducativo == "jubilado":
    print("Adulto mayor jubilado")
else:
    print("No determinado")
