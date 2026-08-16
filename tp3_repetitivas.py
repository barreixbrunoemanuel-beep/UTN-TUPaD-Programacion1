#1: Caja de kiosko

nombre_cliente = input("Ingrese su nombre por favor: ")
while not nombre_cliente.isalpha():
    print("Por favor, ingrese un nombre válido.")
    nombre_cliente = input("Ingrese su nombre por favor: ")
cantidad = input("Ingrese la cantidad de productos que desea comprar: ")
while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Por favor, ingrese una cantidad válida.")
    cantidad = input("Ingrese la cantidad de productos que desea comprar: ")
cantidad_productos = int(cantidad)
total_sin_descuento = 0.0
total_con_descuento = 0.0
for i in range(1, cantidad_productos + 1):
    print(f"\n--- Producto {i} ---")
    precio_producto = input(f"Ingrese el precio del producto {i}: ")
    while not precio_producto.isdigit() or int(precio_producto) <= 0:
        print("Por favor, ingrese un precio válido.")
        precio_producto = input(f"Ingrese el precio del producto {i}: ")
    precio = int(precio_producto)
    total_sin_descuento += precio
    tiene_descuento = input("¿El producto tiene descuento? (s/n): ").strip().lower()
    while tiene_descuento not in ["s", "n"]:
        print("Por favor, ingrese 's' para sí o 'n' para no.")
        tiene_descuento = input("¿El producto tiene descuento? (s/n): ").strip().lower()
    if tiene_descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio
    total_con_descuento += precio_final
ahorro_total = total_sin_descuento - total_con_descuento
promedio_por_producto = total_con_descuento / cantidad_productos
print(f"Resumen de compra para {nombre_cliente}:")
print(f"Total sin descuento: ${total_sin_descuento:.2f}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")

#2: Acceso al Campus y Menú Seguro

Usuario_correcto = "alumno"
clave_correcta = "python123"
intentos_restantes = 3
login_exitoso = False
while intentos_restantes > 0:
    usuario_ingresado = input("Ingrese su usuario: ")
    clave_ingresada = input("Ingrese su clave: ")
    if usuario_ingresado == Usuario_correcto and clave_ingresada == clave_correcta:
        login_exitoso = True
        print("\n¡Inicio de sesión exitoso!")
        break
    else:
        intentos_restantes -= 1
        print(f"Usuario o clave incorrectos. Intentos restantes: {intentos_restantes}")
if not login_exitoso:
    print("\nCuenta bloqueada")
else:
    opcion = 0
    while opcion != 4:
        print("\n--- Menú de Opciones ---")
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mostrar mensaje motivacional")
        print("4. Salir")
        entrada = input("Seleccione una opción (1-4): ")
        if not entrada.isdigit():
            print("Por favor, ingrese un número válido.")
            continue
        opcion = int(entrada)
        if opcion < 1 or opcion > 4:
            print("Por favor, seleccione una opción válida (1-4).")
            continue
        if opcion == 1:
            print("\nEstado de inscripción: Activo")
        elif opcion == 2:
            nueva_clave = input("\nIngrese su nueva clave: ")
            confirmacion_clave = input("Confirme su nueva clave: ")
            if nueva_clave == confirmacion_clave:
                clave_correcta = nueva_clave
                print("Clave cambiada exitosamente.")
            else:
                print("Las claves no coinciden. Intente nuevamente.")
        elif opcion == 3:
            print("\n¡Sigue adelante! Cada paso que das te acerca a tus metas.")
        elif opcion == 4:
            print("\n¡Hasta luego! Gracias por usar el sistema.")

#3: Agenda de Turnos con Nombres (sin listas)

turno_lunes1 = ""
turno_lunes2 = ""
turno_lunes3 = ""
turno_lunes4 = ""
turno_martes1 = ""
turno_martes2 = ""
turno_martes3 = ""
nombre_operador = input("Ingrese el nombre del operador: ")
while not nombre_operador.isalpha():
    print("Por favor, ingrese un nombre válido.")
    nombre_operador = input("Ingrese el nombre del operador: ")
print(f"\nBienvenido al sistema, {nombre_operador}.")
opcion = ""
while opcion != "5":
    print("--- Menú de opciones ---")
    print("1. Reservar turno")
    print("2. Cancelar turno (por nombre)")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    opcion = input("Seleccione una opción (1-5): ")
    if opcion == "1":
        print("\n--- Reservar turno ---")
        dia = input("Elegir día (1=lunes, 2=martes): ")
        while dia != "1" and dia != "2":
            print("Por favor, ingrese un día válido (1 o 2).")
            dia = input("Elegir día (1=lunes, 2=martes): ")
        paciente = input("Ingrese el nombre del paciente: ")
        while not paciente.isalpha():
            print("Por favor, ingrese un nombre válido.")
            paciente = input("Ingrese el nombre del paciente: ")
        if dia == "1": 
            if paciente == turno_lunes1 or paciente == turno_lunes2 or paciente == turno_lunes3 or paciente == turno_lunes4:
                print("El paciente ya tiene un turno reservado para el lunes.")
            elif turno_lunes1 == "":
                turno_lunes1 = paciente
                print(f"Turno reservado para {paciente} el lunes en el primer horario.")
            elif turno_lunes2 == "":
                turno_lunes2 = paciente
                print(f"Turno reservado para {paciente} el lunes en el segundo horario.")
            elif turno_lunes3 == "":
                turno_lunes3 = paciente
                print(f"Turno reservado para {paciente} el lunes en el tercer horario.")
            elif turno_lunes4 == "":
                turno_lunes4 = paciente
                print(f"Turno reservado para {paciente} el lunes en el cuarto horario.")
            else:
                print("No hay turnos disponibles para el lunes.")
        elif dia == "2":
            if paciente == turno_martes1 or paciente == turno_martes2 or paciente == turno_martes3:
                print("El paciente ya tiene un turno reservado para el martes.")
            elif turno_martes1 == "":
                turno_martes1 = paciente
                print(f"Turno reservado para {paciente} el martes en el primer horario.")
            elif turno_martes2 == "":
                turno_martes2 = paciente
                print(f"Turno reservado para {paciente} el martes en el segundo horario.")
            elif turno_martes3 == "":
                turno_martes3 = paciente
                print(f"Turno reservado para {paciente} el martes en el tercer horario.")
            else:
                print("No hay turnos disponibles para el martes.")
    elif opcion == "2":
        print("\n--- Cancelar turno ---")
        dia = input("Elegir día (1=lunes, 2=martes): ")
        while dia != "1" and dia != "2":
            print("Por favor, ingrese un día válido (1 o 2).")
            dia = input("Elegir día (1=lunes, 2=martes): ")
        paciente = input("Ingrese el nombre del paciente: ")
        while not paciente.isalpha():
            print("Por favor, ingrese un nombre válido.")
            paciente = input("Ingrese el nombre del paciente: ")
        cancelado = False
        if dia == "1":
            if paciente == turno_lunes1:
                turno_lunes1 = ""
                cancelado = True
            elif paciente == turno_lunes2:
                turno_lunes2 = ""
                cancelado = True
            elif paciente == turno_lunes3:
                turno_lunes3 = ""
                cancelado = True
            elif paciente == turno_lunes4:
                turno_lunes4 = ""
                cancelado = True
        elif dia == "2":
            if paciente == turno_martes1:
                turno_martes1 = ""
                cancelado = True
            elif paciente == turno_martes2:
                turno_martes2 = ""
                cancelado = True
            elif paciente == turno_martes3:
                turno_martes3 = ""
                cancelado = True
        if cancelado:
            print(f"Turno de {paciente} cancelado exitosamente.")
        else:
            print(f"No se encontró un turno para {paciente} en el día seleccionado.")
    elif opcion == "3":
        print("\n--- Agenda del día ---")
        dia = input("Elegir día (1=lunes, 2=martes): ")
        while dia != "1" and dia != "2":
            print("Por favor, ingrese un día válido (1 o 2).")
            dia = input("Elegir día (1=lunes, 2=martes): ")
        if dia == "1":
            print(f"\nAgenda del lunes:")
            print(f"Primer horario: {turno_lunes1 if turno_lunes1 else 'Disponible'}")
            print(f"Segundo horario: {turno_lunes2 if turno_lunes2 else 'Disponible'}")
            print(f"Tercer horario: {turno_lunes3 if turno_lunes3 else 'Disponible'}")
            print(f"Cuarto horario: {turno_lunes4 if turno_lunes4 else 'Disponible'}")
        elif dia == "2":
            print(f"\nAgenda del martes:")
            print(f"Primer horario: {turno_martes1 if turno_martes1 else 'Disponible'}")
            print(f"Segundo horario: {turno_martes2 if turno_martes2 else 'Disponible'}")
            print(f"Tercer horario: {turno_martes3 if turno_martes3 else 'Disponible'}")
    elif opcion == "4":
        print("\n--- Resumen general ---")
        ocupados_lunes = 0
        if turno_lunes1: ocupados_lunes += 1
        if turno_lunes2: ocupados_lunes += 1
        if turno_lunes3: ocupados_lunes += 1
        if turno_lunes4: ocupados_lunes += 1
        libres_lunes = 4 - ocupados_lunes
        ocupados_martes = 0
        if turno_martes1: ocupados_martes += 1
        if turno_martes2: ocupados_martes += 1
        if turno_martes3: ocupados_martes += 1
        libres_martes = 3 - ocupados_martes
        print(f"Lunes -> Ocupados: {ocupados_lunes}, Libres: {libres_lunes}")
        print(f"Martes -> Ocupados: {ocupados_martes}, Libres: {libres_martes}")
        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos ocupados: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos ocupados: Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos ocupados.")
    elif opcion == "5":
        print("\nCerrando sistema. ¡Hasta luego!")

#4: Escape Room: La Boveda
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
nombre_agente = input("Ingrese su nombre de agente: ")
while not nombre_agente.isalpha():
    print("Por favor, ingrese un nombre válido.")
    nombre_agente = input("Ingrese su nombre de agente: ")
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <=3):
    print("\n" + "="*30)
    print(f"Estado del agente {nombre_agente.upper()}:")
    print(f"Energia restante: {energia}")
    print(f"Tiempo restante: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
    print(f"Alarma activada: {'Sí' if alarma else 'No'}")
    print(f"Código parcial: '{codigo_parcial}'")
    print("="*30)
    print("Menú de opciones:")
    print("1. Forzar cerradura (Costo: -20 energía, -2 tiempo)")
    print("2. Hackear panel (Costo: -10 energía, -3 tiempo)")
    print("3. Descansar (Costo: +15 energía, -1 tiempo)")
    opcion = input("Seleccione una opción (1-3): ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Por favor, ingrese una opción válida.")
        opcion = input("Seleccione una opción (1-3): ")
    opcion = int(opcion)
    if opcion == 1:
        forzar_seguidas += 1
        energia -= 20
        tiempo -= 2
        if forzar_seguidas == 3:
            print("¡Alerta! Has forzado tantas veces la cerradura que la alarma se ha activado.")
            alarma = True
        else:
            if energia <40:
                print("¡Cuidado! Tu energía es baja, forzar la cerradura podría ser riesgoso.")
                numero_alarma = input("Ingrese un número del 1 al 3 para intentar evadirla.")
                while not numero_alarma.isdigit() or numero_alarma not in ["1", "2", "3"]:
                    print("Por favor, ingrese un número válido (1-3).")
                    numero_alarma = input("Ingrese un número del 1 al 3 para intentar evadirla.")
                if int(numero_alarma) == 3:
                    alarma = True
                    print("¡La alarma se ha activado!" )
            if alarma:
                print("No se abre la cerradura debido a la alarma.")
            else:
                cerraduras_abiertas += 1
                print("¡Has abierto una cerradura!")
    elif opcion == 2:
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3
        print("Hackeando el panel...")
        for paso in range(1, 5):
            print(f"Progreso: {paso * 25}%...")
            letra = input("Ingrese una letra: ")
            while not letra.isalpha() or len(letra) != 1:
                print("Por favor, ingrese una letra válida.")
                letra = input("Ingrese una letra: ")
            codigo_parcial += letra.upper()
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            codigo_parcial = ""
            print("¡Has abierto una cerradura con el código parcial!")
    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
            print("\nDescansas, pero el estrés de la alarma te hace perder energía.")
        else:
            print("\nDescansas y recuperas energía.")
print("\n" + "="*30)
print("--- Fin del juego ---")
print("="*30)
if cerraduras_abiertas >= 3:
    print(f"¡Felicidades, agente {nombre_agente.upper()}! Has abierto todas las cerraduras y escapaste con éxito.")
elif alarma and tiempo <= 3:
    print(f"¡Agente {nombre_agente.upper()}! La alarma se activó y no lograste escapar a tiempo.")
elif energia <= 0 or tiempo <= 0:
    print(f"¡Agente {nombre_agente.upper()}! Te has quedado sin energía o tiempo y no lograste escapar.")

#5 Escape Room: La Arena del Gladiador

while True:
    nombre_jugador = input("Ingresa el nombre del Gladiador: ")
    if nombre_jugador.isalpha():
        break
    print("Por favor, ingrese un nombre válido.")
vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3
daño_base_pesado = 15
daño_base_enemigo = 12
turno_gladiador = True
while vida_gladiador >0 and vida_enemigo > 0:
    if turno_gladiador:
        print(f"\n--- Turno de {nombre_jugador} ---")
        print(f"Tu Vida: {vida_gladiador} | Pociones restantes: {pociones_vida}")
        print(f"Vida del Enemigo: {vida_enemigo}")
        print("Menú de opciones:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")
        while True:
            opcion_input = input("Elige una opción (1-3): ")
            if opcion_input.isdigit():
                opcion = int(opcion_input)
                if opcion in (1, 2, 3):
                    break
            print("Por favor, ingrese una opción válida.")
        if opcion == 1:
            if vida_enemigo <20:
                daño_final = float(daño_base_pesado * 1.5)
            else:
                daño_final = float(daño_base_pesado)
            vida_enemigo -= int(daño_final)
            print(f"¡Atacaste al enemigo! {int(daño_final)} puntos de daño.")
        elif opcion == 2:
            print("¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("Golpe conectado por 5 de daño.")
        elif opcion == 3:
            if pociones_vida > 0:
                vida_gladiador += 30
                pociones_vida -= 1
                print("¡Te has curado! +30 vida.")
            else:
                print("¡No quedan pociones! El enemigo aprovecha la oportunidad y ataca.")
        turno_gladiador = False
    else:
        print("\n--- Turno del enemigo ---")
        vida_gladiador -= daño_base_enemigo
        print(f"¡El enemigo ataca! {daño_base_enemigo} puntos de daño.")
        turno_gladiador = True
print("\n=======================")
print("   FIN DE LA BATALLA   ")
print("=======================")
if vida_gladiador <= 0:
    print(f"DERROTA. Has caído en combate.")
elif vida_enemigo <= 0:
    print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla.")