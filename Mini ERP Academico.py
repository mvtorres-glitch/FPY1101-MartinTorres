def validar_nota(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 1.0 <= nota <= 7.0:
                return nota
            print("Error: La nota debe estar entre 1.0 y 7.0.")
        except ValueError:
            print("Error: Ingrese un número decimal válido.")

def calcular_promedio(lista_notas):
    if not lista_notas:
        return 0.0
    return sum(lista_notas) / len(lista_notas)

def mostrar_estado_academico(nombre, promedio, asistencia):
    print(f"Alumno:     {nombre}")
    print(f"Promedio:   {promedio:.2f}")
    print(f"Asistencia: {asistencia}%")
    
    # MEJORA REAL: Validación combinada de aprobación institucional (Nota + Asistencia)
    if asistencia < 75:
        print("Estado: REPROBADO POR ASISTENCIA (Mínimo 75%)")
    elif promedio >= 4.0:
        print("Estado: APROBADO")
    else:
        print("Estado: REPROBADO POR NOTA")

# Flujo principal con menú interactivo
nombre_alumno = ""
notas_alumno = []
asistencia_alumno = 0

while True:
    print("\n--- MINI ERP ACADÉMICO ---")
    print("1. Registrar Alumno, Notas y Asistencia")
    print("2. Calcular Promedio y Mostrar Estado Académico")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ").strip()
    
    if opcion == "1":
        nombre_alumno = input("Ingrese el nombre del alumno: ").strip()
        notas_alumno = []
        
        # Solicitar asistencia
        while True:
            try:
                asistencia_alumno = int(input("Ingrese el porcentaje de asistencia (0-100): "))
                if 0 <= asistencia_alumno <= 100:
                    break
                print("La asistencia debe estar entre 0 y 100.")
            except ValueError:
                print("Ingrese un número entero válido.")
                
        while True:
            try:
                cant = int(input("¿Cuántas notas desea ingresar?: "))
                if cant > 0:
                    break
                print("Debe ingresar al menos 1 nota.")
            except ValueError:
                print("Ingrese un número entero válido.")
                
        for i in range(1, cant + 1):
            nota_validada = validar_nota(f"Ingrese la nota {i} (1.0 a 7.0): ")
            notas_alumno.append(nota_validada)
        print("Datos registrados correctamente.")
        
    elif opcion == "2":
        if nombre_alumno == "":
            print("Primero debe registrar un alumno en la Opción 1.")
        else:
            prom = calcular_promedio(notas_alumno)
            mostrar_estado_academico(nombre_alumno, prom, asistencia_alumno)
            
    elif opcion == "3":
        print("Saliendo del sistema ERP. ¡Éxito!")
        break
    else:
        print("Opción inválida. Intente de nuevo.")
