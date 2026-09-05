lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

nombre = input("Ingrese su nombre: ")

while nombre.isalpha() == False:
    print("Error, solo letras")
    nombre = input("Ingrese su nombre: ")

while True:
    print("\n1- Reservar")
    print("2- Cancelar")
    print("3- Ver agenda")
    print("4- Resumen")
    print("5- Salir")

    opcion = input("Opcion: ")

    while opcion.isdigit() == False or int(opcion) < 1 or int(opcion) > 5:
        print("Error")
        opcion = input("Opcion: ")

    opcion = int(opcion)

    if opcion == 1:
        dia = input("Dia (1 lunes / 2 martes): ")

        while dia.isdigit() == False or (int(dia) != 1 and int(dia) != 2):
            print("Error")
            dia = input("Dia: ")

        dia = int(dia)

        paciente = input("Paciente: ")

        while paciente.isalpha() == False:
            print("Error")
            paciente = input("Paciente: ")

        if dia == 1:
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Ya tiene turno")
            elif lunes1 == "":
                lunes1 = paciente
            elif lunes2 == "":
                lunes2 = paciente
            elif lunes3 == "":
                lunes3 = paciente
            elif lunes4 == "":
                lunes4 = paciente
            else:
                print("No hay lugar")

        if dia == 2:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Ya tiene turno")
            elif martes1 == "":
                martes1 = paciente
            elif martes2 == "":
                martes2 = paciente
            elif martes3 == "":
                martes3 = paciente
            else:
                print("No hay lugar")

    elif opcion == 2:
        dia = input("Dia (1 lunes / 2 martes): ")

        while dia.isdigit() == False or (int(dia) != 1 and int(dia) != 2):
            print("Error")
            dia = input("Dia: ")

        dia = int(dia)

        paciente = input("Paciente: ")

        while paciente.isalpha() == False:
            print("Error")
            paciente = input("Paciente: ")

        encontrado = False

        if dia == 1:
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True

        if dia == 2:
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Cancelado")
        else:
            print("No existe")

    elif opcion == 3:
        dia = input("Dia (1 lunes / 2 martes): ")

        while dia.isdigit() == False or (int(dia) != 1 and int(dia) != 2):
            print("Error")
            dia = input("Dia: ")

        dia = int(dia)

        if dia == 1:
            print("Lunes")
            print("1:", lunes1 if lunes1 != "" else "libre")
            print("2:", lunes2 if lunes2 != "" else "libre")
            print("3:", lunes3 if lunes3 != "" else "libre")
            print("4:", lunes4 if lunes4 != "" else "libre")

        if dia == 2:
            print("Martes")
            print("1:", martes1 if martes1 != "" else "libre")
            print("2:", martes2 if martes2 != "" else "libre")
            print("3:", martes3 if martes3 != "" else "libre")

    elif opcion == 4:
        contL = 0
        if lunes1 != "": contL += 1
        if lunes2 != "": contL += 1
        if lunes3 != "": contL += 1
        if lunes4 != "": contL += 1

        contM = 0
        if martes1 != "": contM += 1
        if martes2 != "": contM += 1
        if martes3 != "": contM += 1

        print("Lunes:", contL, "ocupados,", 4 - contL, "libres")
        print("Martes:", contM, "ocupados,", 3 - contM, "libres")

        if contL > contM:
            print("Mas turnos lunes")
        elif contM > contL:
            print("Mas turnos martes")
        else:
            print("Iguales")

    elif opcion == 5:
        print("Fin")
        break