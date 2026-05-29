print("¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan!")
cupos=75
while True:
    try:
        menu=int(input("\n **MENU PRINCIPAL** \n 1.- Cupos disponibles. \n 2.- Realizar reserva. \n 3.- Cancelar reserva. \n 4.- Historial de reservas. \n 5.- Salir \n"))
        if menu!=1 and menu!= 2 and menu!=3 and menu!= 4 and menu!= 5:
            print("Seleccionar opcion valida")
        elif menu==1:
            print(f"Cantidad de cupos disponibles: {cupos}")
        elif menu==2:
            cont=0
            while cont!=1:
                try:
                    reg=int(input("Cuantos cupos desea matricular?: "))
                    if reg<=0:
                        print("Cupos deben ser mayor a cero")
                    elif reg>cupos:
                        print("Error, no hay suficientes cupos")
                    else:
                        print("Registrado")
                        cupos=cupos-reg
                        cont=1
                except ValueError:
                    print("Numero invalido")
        elif menu==3:
            cont1=0
            while cont1!=1:
                try:
                    canc=int(input("Cuantas matriculas desea cancelar?: ")) 
                    if canc<=0:
                        print("Cupos deben ser mayor a cero")
                    elif canc+cupos>75:
                        print("Error, supera limite de cupos")
                    else:
                        print("Registrado")
                        cupos=cupos+canc
                        cont1=1
                except ValueError:
                    print("Numero invalido")    
        elif menu==4:
            total=75-cupos
            print(f"Cantidad de cupos registrados: {total}")    
        elif menu==5:
            print("Gracias por utilizar nuestro software, hasta la próxima")        
            break         
    except ValueError:
        print("Seleccionar opcion valida")
