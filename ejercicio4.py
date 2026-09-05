energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

nombre = input("Ingresa tu nombre: ")

while not(nombre.isalpha()):
    nombre = input("Error, Ingresa tu nombre sin caracteres especiales: ")





opcion1 = 0


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print("\nMenu del juego.")
    print("\n1.Forzar cerradura.(costo: -20 energía, -2 tiempo)")
    print("2.Hackear panel.(costo: -10 energía, -3 tiempo)")
    print("3.Descansar.(costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)")
    print("0.Salir del juego.")

    opcion = input("\nIngrese opcion: ")

    while not(opcion.isdigit() and int(opcion) in range(0, 4)):
        opcion = input("Ingrese una opcion valida: ")
    
    opcion = int(opcion)

    if opcion == 1:
        energia -= 20
        tiempo -=2
        opcion1 += 1

        if energia < 40:
            num = input("Riesgo de alarma, elige un numero entre 1 y 3")
            while not(num.isdigit() and int(num) in range(1, 4)):
                num = input("ingresa un numero valido:")
            num = int(num)

            if num == 3:
                print("\nActivaste la alarma.")
                alarma = True
        
    #valida si ingreso 3 veces consecutivas la opcion 1.
        if opcion1 == 3:
            energia -= 20
            tiempo -= 2
            alarma = True
            opcion1 = 0
            print("Se activo la alarma")

        elif not alarma:
            cerraduras_abiertas += 1
            print("Abriste una cerradura!")
        
    if opcion == 2:
        energia -= 10
        tiempo -=3
        opcion1 = 0
        
        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso del codigo: {codigo_parcial}")
        
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            codigo_parcial = ""
            print("Cerradura abierta")
            


    if opcion == 3:
        energia += 15

        if energia > 100:
                energia = 100
            
        if alarma:
                energia -= 10
                
        tiempo -= 1

        opcion1 = 0

    if opcion == 0:
        break

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("\nEl sistema se bloqueó por la alarma!")
        break

    print(f"\n-Energia: {energia} -Tiempo: {tiempo} -Cerradura: {cerraduras_abiertas} - Alarma: {alarma}")

print("Fin del juego.")

if alarma:
    print("Perdiste, la alarma fue activada.")
elif energia <= 0:
    print("Perdiste te quedaste sin energia")
elif tiempo <= 0:
    print("Perdiste te quedaste sin tiempo")
elif cerraduras_abiertas >= 3:
    print("\nFelicidades lograste abrir la boveda y ganar!")