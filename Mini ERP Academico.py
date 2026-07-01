def validar_nota(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 1.0 <= nota <= 7.0:
                return nota
            print("La nota debe estar entre 1.0 y 7.0.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número decimal válido.")

def calcular_promedio(lista_notas):
    if not lista_notas:
        return 0.0
    return sum(lista_notas) / len(lista_notas)

def mostrar_estado_academico(nombre, promedio):
    print("\n --- Estado Academico ---")
    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    
    if promedio >= 4.0:
        print("Estado: Aprobado")
    else:
        print("Estado: Reprobado")

nombre_alumno = ""
notas_alumno = []

while True:
    print("\n--- Mini ERP Academico ---")
    print("1. Registrar Alumno y Notas")
    print("2. Calcular promedio y mostrar estado academico")
    print("3. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        nombre_alumno = input("Ingrese el nombre del alumno: ")
        notas_alumno = []
        while True:
            try:
                cantidad_notas = int(input("Ingrese la cantidad de notas que desea registrar: "))
                if cantidad_notas > 0:
                    break
                print("Debe ingresar al menos 1 nota")
            except ValueError:
                print("Ingrese un numero valido")
        
        for i in range(1, cantidad_notas + 1):
            nota_validada = validar_nota(f"Ingrese la nota {i} (entre 1.0 y 7.0): ")
            notas_alumno.append(nota_validada)
        print("Alumno y notas registrados exitosamente")
    elif opcion == "2":
        if nombre_alumno == "":
            print("Primero debe registrar un alumno y sus notas")
        else:
            promedio = calcular_promedio(notas_alumno)
            mostrar_estado_academico(nombre_alumno, promedio)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print("Opcion invalida. Por favor, seleccione una opcion valida")
