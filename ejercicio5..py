print("--- BIENVENIDO A LA ARENA ---")

# Paso 1: Nombre del jugador
nombre = input("Nombre del Gladiador: ")

while not(nombre.isalpha()):
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# Paso 2: Inicialización
vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_pesado = 15
daño_enemigo = 12
turno_jugador = True

print("=== INICIO DEL COMBATE ===")

# Paso 3: Combate
while vida_jugador > 0 and vida_enemigo > 0:

    print("\n" + nombre + " (HP:", vida_jugador, ") vs Enemigo (HP:", vida_enemigo, ") | Pociones:", pociones)
    
    # Turno del jugador
    if turno_jugador:

        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        # Validación
        while not(opcion.isdigit()) or not(int(opcion) in [1,2,3]):
            if not(opcion.isdigit()):
                print("Error: Ingrese un número válido.")
            else:
                print("Error: Opción fuera de rango.")
            opcion = input("Opción: ")

        opcion = int(opcion)

        # Acción 1: Ataque pesado
        if opcion == 1:
            if vida_enemigo < 20:
                daño = daño_pesado * 1.5
                print("¡Golpe Crítico!")
            else:
                daño = daño_pesado

            vida_enemigo -= int(daño)
            print("¡Atacaste al enemigo por", int(daño), "puntos de daño!")

        # Acción 2: Ráfaga veloz
        elif opcion == 2:
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        # Acción 3: Curar
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print("¡Te curaste 30 puntos de vida!")
            else:
                print("¡No quedan pociones!")

        turno_jugador = False

    # Turno del enemigo
    else:
        if vida_enemigo > 0:
            vida_jugador -= daño_enemigo
            print("¡El enemigo te atacó por", daño_enemigo, "puntos de daño!")
        
        turno_jugador = True
        print("=== NUEVO TURNO ===")

# Paso 4: Resultado
print("\n=== FIN DEL COMBATE ===")
if vida_jugador > 0:
    print("¡VICTORIA!", nombre, "ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")