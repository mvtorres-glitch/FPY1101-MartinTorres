def registrar_usuario():
    print("Registro de Usuario")
    nombre = input("Ingrese su nombre: ")
    carrera = input("Ingrese su carrera: ")
    return nombre, carrera

def reservar_libro():
    libro = input("Ingrese el título del libro que desea reservar: ")
    while True:
        try:
            dias = int(input("Ingrese la cantidad de dias que desea reservar el libro: "))
            if dias > 0:
                return libro, dias
            print("La cantidad de dias debe ser mayor a 0.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número válido.")

def generar_resumen(nombre, carrera, libro, dias):
    print("\n --- Resumen de Reserva ---")
    print(f"Nombre del usuario: {nombre}")
    print(f"Carrera: {carrera}")
    print(f"Libro reservado: {libro}")
    print(f"Días de reserva: {dias}")

    if dias > 14:
        dias_atraso = dias - 14
        multa_total = dias_atraso * 500 
        print("\n Alerta: La cantidad de dias excede el limite permitido de 14 dias")
        print(f"Multa acumulada por retraso: ${multa_total} CLP.")
    else:
        print("\n Reserva realizada dentro del plazo permitido sin multas.")

print("--- Sistema de reserva de biblioteca ---")
nombre, carrera = registrar_usuario()
libro, dias = reservar_libro()
generar_resumen(nombre, carrera, libro, dias)
