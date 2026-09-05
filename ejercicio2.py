usuarioCorrecto = "alumno"
claveCorrecta = "python123"

usuario = input("Ingrese su usuario: ")
clave = input("Ingrese su clave: ")

intento = 1

while intento < 3 and not (usuario == usuarioCorrecto and clave == claveCorrecta):
    print(f"\nIntento: {intento} usuario: {usuario}")
    print(f"Clave: {clave}")
    print(f"Error: credencial invalidas.\n\n")
    intento += 1

    usuario = input("Ingrese su usuario nuevamente: ")
    clave = input("Ingrese su clave: ")

if intento == 3 and not (usuario == usuarioCorrecto and clave == claveCorrecta):
    print("Cuenta bloqueada.")

while (usuario == usuarioCorrecto and clave == claveCorrecta):
    print("Menu de opciones:\n")
    print("\n1. Ver estado de inscripción:")
    print("\n2. Cambiar clave: ")
    print("\n3. Mostrar mensaje motivacional")
    print("\n4. Salir")

    opcion = input("\n\nIngresa tu opcion: ")

    while not(opcion.isdigit and int(opcion) in range(1,5)):
        opcion = input("Error, debes ingresar una opcion del menu: ")

    opcion = int(opcion)

    if opcion == 1:
        print("\nInscripto. ")
    elif opcion == 2:
        claveNueva = input("\nIngrese su nueva clave: ")
        confirmarClave = input("\nConfirme su nueva clave: ")

        while not((claveNueva == confirmarClave) and len(claveNueva) >= 6):
            print("\n\nError, la clave debe poseer mas de 6 caracteres y deben coincidir.\n")
            claveNueva = input("Ingrese su nueva clave: ")
            confirmarClave = input("Confirme su nueva clave: ")
        
        print(f"\nSu clave nueva es: {claveNueva}")

    elif opcion == 3:
        print("\nNAunque hoy avances poquito, seguís estando más cerca que ayer. No pares.")
    elif opcion == 4:
        print("\n\nUsted salio de su cuenta.")
        break
