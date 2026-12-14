# ==========================================
# SISTEMA DE RESERVAS - CINEMAX RD
# ==========================================

FILAS = ["A", "B", "C", "D", "E"]
COLUMNAS = 6  # 5 filas x 6 columnas = 30 asientos por sala

DIAS_VALIDOS = {
    "lunes": "Lunes",
    "martes": "Martes",
    "miercoles": "Miércoles",
    "miércoles": "Miércoles",
    "jueves": "Jueves",
    "viernes": "Viernes",
    "sabado": "Sábado",
    "sábado": "Sábado",
    "domingo": "Domingo",
}

cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
}


# ------------------------------------------
# RESERVAS Y ASIENTOS
# ------------------------------------------


def inicializar_asientos(datos_cartelera):
    """Agrega una matriz 5x6 de asientos libres (.) y un registro de clientes a cada función."""
    for dia in datos_cartelera:
        for funcion in datos_cartelera[dia]:
            # Matriz de 5 filas x 6 columnas
            matriz = []
            for _ in range(len(FILAS)):
                fila = ["."] * COLUMNAS
                matriz.append(fila)
            funcion["asientos"] = matriz
            funcion["reservas"] = {}  # Guarda {"C3": "Nombre del cliente"}


def pedir_dia():
    """Solicita un día válido al usuario (acepta mayúsculas, minúsculas o sin tildes)."""
    entrada = input("Ingrese el día de la semana (Lunes a Domingo): ").strip().lower()
    if entrada in DIAS_VALIDOS:
        return DIAS_VALIDOS[entrada]
    print("Error: Día no válido. Intente nuevamente.")
    return None


def imprimir_funciones_dia(dia):
    """Muestra en pantalla las 5 funciones programadas para un día específico."""
    print(f"\n--- CARTELERA DEL {dia.upper()} ---")
    print(f"{'Sala':<6} | {'Horario':<10} | {'Formato':<8} | {'Película'}")
    print("-" * 68)
    for f in cartelera[dia]:
        print(f"{f['sala']:<6} | {f['horario']:<10} | {f['formato']:<8} | {f['pelicula']}")
    print("-" * 68)


def seleccionar_funcion():
    """Pide día, sala y horario, y retorna la función correspondiente si existe."""
    dia = pedir_dia()
    if not dia:
        return None, None

    # Mostramos la cartelera del día como guía rápida para el usuario
    imprimir_funciones_dia(dia)

    try:
        sala = int(input("Ingrese el número de sala (1-5): ").strip())
    except ValueError:
        print("Error: El número de sala debe ser un valor numérico.")
        return None, None

    horario = input("Ingrese el horario exacto (ej. 2:00 pm): ").strip().lower()

    for funcion in cartelera[dia]:
        if funcion["sala"] == sala and funcion["horario"].lower() == horario:
            return dia, funcion

    print(f"Error: No existe una función en la Sala {sala} a las '{horario}' el día {dia}.")
    return None, None


def convertir_asiento(codigo):
    """Convierte un código como 'C3' a índices (fila=2, col=2). Retorna None si es inválido."""
    codigo = codigo.strip().upper()
    if len(codigo) < 2:
        return None

    letra_fila = codigo[0]
    numero_col = codigo[1:]

    if letra_fila not in FILAS or not numero_col.isdigit():
        return None

    col = int(numero_col)
    if col < 1 or col > COLUMNAS:
        return None

    fila_idx = FILAS.index(letra_fila)
    col_idx = col - 1
    return fila_idx, col_idx


def dibujar_mapa_asientos(dia, funcion):
    """Imprime la matriz de asientos con encabezados de filas y columnas."""
    print(f"\nFunción: {funcion['pelicula']} ({funcion['formato']})")
    print(f"Día: {dia} | Sala: {funcion['sala']} | Horario: {funcion['horario']}")
    print("\n       [ P A N T A L L A ]")
    print("      1  2  3  4  5  6")
    print("    +------------------+")

    matriz = funcion["asientos"]
    for i in range(len(FILAS)):
        fila_texto = "  ".join(matriz[i])
        print(f"  {FILAS[i]} | {fila_texto} |")

    print("    +------------------+")
    print("  Leyenda: [.] Libre   [X] Ocupado\n")


# ------------------------------------------
# FUNCIONES  PRINCIPALES
# ------------------------------------------

def ver_cartelera_dia():
    """ Ver cartelera de un día."""
    dia = pedir_dia()
    if dia:
        imprimir_funciones_dia(dia)


def mostrar_asientos():
    """ Mostrar asientos de una función."""
    dia, funcion = seleccionar_funcion()
    if funcion:
        dibujar_mapa_asientos(dia, funcion)


def reservar_asiento():
    """ Reservar asiento con validaciones y nombre del cliente."""
    dia, funcion = seleccionar_funcion()
    if not funcion:
        return

    dibujar_mapa_asientos(dia, funcion)

    codigo_asiento = input("Ingrese el asiento que desea reservar (ej. C3): ").strip().upper()
    coordenadas = convertir_asiento(codigo_asiento)

    if not coordenadas:
        print("Error: Asiento inválido. Use una letra (A-E) y un número (1-6), por ejemplo B4.")
        return

    fila, col = coordenadas
    if funcion["asientos"][fila][col] == "X":
        titular = funcion["reservas"].get(codigo_asiento, "otro cliente")
        print(f"Error: El asiento {codigo_asiento} ya está ocupado (reservado por {titular}).")
        return

    nombre = input("Ingrese el nombre del cliente para la reserva: ").strip()
    if not nombre:
        nombre = "Cliente General"

    # Registrar ocupación y nombre
    funcion["asientos"][fila][col] = "X"
    funcion["reservas"][codigo_asiento] = nombre

    print("\n==========================================")
    print("        RESERVA CONFIRMADA - CINEMAX      ")
    print("==========================================")
    print(f"Cliente : {nombre}")
    print(f"Película: {funcion['pelicula']} ({funcion['formato']})")
    print(f"Día/Hora: {dia} - {funcion['horario']}")
    print(f"Sala    : {funcion['sala']} | Asiento: {codigo_asiento}")
    print("==========================================\n")


def cancelar_reserva():
    """ Cancelar una reserva existente."""
    dia, funcion = seleccionar_funcion()
    if not funcion:
        return

    dibujar_mapa_asientos(dia, funcion)

    codigo_asiento = input("Ingrese el asiento cuya reserva desea cancelar (ej. C3): ").strip().upper()
    coordenadas = convertir_asiento(codigo_asiento)

    if not coordenadas:
        print("Error: Código de asiento inválido.")
        return

    fila, col = coordenadas
    if funcion["asientos"][fila][col] == ".":
        print(f"Error: El asiento {codigo_asiento} ya se encuentra libre; no tiene reserva activa.")
        return

    # Liberar asiento y eliminar registro del cliente
    cliente_anterior = funcion["reservas"].pop(codigo_asiento, "Desconocido")
    funcion["asientos"][fila][col] = "."

    print(f"\nReserva cancelada exitosamente. El asiento {codigo_asiento} (de {cliente_anterior}) vuelve a estar libre.")


def ver_disponibilidad():
    """ Ver disponibilidad general de las 5 funciones de un día."""
    dia = pedir_dia()
    if not dia:
        return

    total_asientos = len(FILAS) * COLUMNAS  # 30 asientos

    print(f"\n--- DISPONIBILIDAD GENERAL: {dia.upper()} ---")
    print(f"{'Sala':<6} | {'Horario':<9} | {'Libres':<7} | {'Ocupados':<9} | {'Ocupación':<10} | {'Película'}")
    print("-" * 82)

    for funcion in cartelera[dia]:
        ocupados = 0
        for fila in funcion["asientos"]:
            ocupados += fila.count("X")

        libres = total_asientos - ocupados
        porcentaje = (ocupados / total_asientos) * 100

        print(
            f"{funcion['sala']:<6} | "
            f"{funcion['horario']:<9} | "
            f"{libres:<7} | "
            f"{ocupados:<9} | "
            f"{porcentaje:>6.1f}%   | "
            f"{funcion['pelicula']} ({funcion['formato']})"
        )
    print("-" * 82)


# ------------------------------------------
# MENÚ PRINCIPAL
# ------------------------------------------

def ejecutar_sistema():
    inicializar_asientos(cartelera)

    while True:
        print("\n==========================================")
        print("       BIENVENIDO A CINEMAX RD            ")
        print("==========================================")
        print("1. Ver cartelera de un día")
        print("2. Mostrar mapa de asientos de una función")
        print("3. Reservar un asiento")
        print("4. Cancelar una reserva")
        print("5. Ver disponibilidad del día")
        print("6. Salir")
        print("==========================================")

        opcion = input("Seleccione una opción (1-6): ").strip()

        if opcion == "1":
            ver_cartelera_dia()
        elif opcion == "2":
            mostrar_asientos()
        elif opcion == "3":
            reservar_asiento()
        elif opcion == "4":
            cancelar_reserva()
        elif opcion == "5":
            ver_disponibilidad()
        elif opcion == "6":
            print("Gracias por usar el sistema de CineMax. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor, elija un número del 1 al 6.")


if __name__ == "__main__":
    ejecutar_sistema()
