
intentos = 1

while intentos <= 3:
    user = input("Ingresa el usuario \n") 
    pasword = input("Ingresa la contraseña \n") 

    if user == "pepito123" and pasword == "juanito234":

        print("Acceso Exitoso")
        break
    elif user != "pepito123" and pasword == "juanito234":
        print("Usuario incorrecto")
        print("Intente de nuevo")
        continue
    elif user == "pepito123" and pasword != "juanito234":
        print("Contraseña incorrecta")
        print("Intente de nuevo")
   
    elif user != "pepito123" and pasword != "juanito234":
        print("Todo esta incorrecto")
    
    
    
    intentos = intentos+1
    
    

