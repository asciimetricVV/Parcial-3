print("Buen dia")
while True:
    try:
        pilcan=int(input("Cuantos pilotos desea registrar?: "))
        if pilcan<0:
            print("¡Número inválido! Ingresa un entero positivo para continuar el entrenamiento")
        elif pilcan>0:
            break    
    except ValueError :
        print("¡Número inválido! Ingresa un entero positivo para continuar el entrenamiento")
pilcuen=0        
while pilcan!=pilcuen:
    pilnom=input("Ingrese nombre de usuario, sin espacios: ")
    if len(pilnom)<6:
        print("Nombre invalido, menor a 6 caracteres")
    elif (" ") in pilnom:
        print("Sin espacios")
    else:
        print("Nombre de usuario registrado")
        pilcuen=pilcuen+1
pilcuen1=0
cadest=0
comgal=0
while pilcan!=pilcuen1:
    try:
        pilniv=int(input(f"Ingrese nivel de vuelo {pilcuen1+1}: "))
        if pilniv<=0:
            print("¡Error de calibración! Ingresa un número entero positivo para el nivel de vuelo")
        elif pilniv>0 and pilniv<=40:
            print ("Datos registrados correctamente, Cadete Estelar ingresado")
            pilcuen1=pilcuen1+1
            cadest=cadest+1
        elif pilniv>=41:
            print("Datos registrados correctamente, Comandante Galactico ingresado")    
            pilcuen1=pilcuen1+1
            comgal=comgal+1
    except ValueError :
        print("¡Error de calibración! Ingresa un número entero positivo para el nivel de vuelo")

print(f"¡La flota estelar cuenta con {comgal} Comandantes Galácticos y {cadest} Cadetes Estelares! ¡Prepárense para despegar!")
