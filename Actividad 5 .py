# Nombre del Programa: Registro de Notas de Estudiantes
# Autores: Belmontes Leonel 2024200147 Lopez Aimer 2024200174
# Versión: 1.0
# Descripción: Programa para registrar estudiantes,
# modificar su nota y listar los registros
# =====================================================


# INICIALIZANDO LAS VARIABLES 
expediente = ''
nombre = ''
materia = ''
nota = 0

# Lista que almacenará todos los estudiantes registrados
estudiantes = []

print("======================================================================")
print(" Bienvenidos al Sistema de Registro de Notas de Estudiantes UNEXPO ")
print("======================================================================")

while True:

    # menú principal del programa
    print("A continuación indique la operación a realizar:")
    print("Escriba 1 para Registrar un Estudiante.")
    print("Escriba 2 para Modificar la Nota de un Estudiante.")
    print("Escriba 3 para Listar todos los Estudiantes.")
    print("Escriba 4 para Salir del sistema.")


    # Solicitud al usuario que seleccione una opción
    try:
        operacion = int(input("Seleccione una opción: "))
    except ValueError:
        print("Debe ingresar un numero válido")
        continue

    # Opción 1: registra estudiante
    if operacion == 1:
        print("Indique el número de expediente del estudiante: ")
        expediente = input()

        print("Indique el nombre completo del estudiante: ")
        nombre = str(input())

        print("Indique la materia: ")
        materia = str(input())

        print("Indique la nota (1 a 9): ")
        try:
            nota = int(input())

            # Validación de la nota 
            if nota < 1 or nota > 9:
                print("La nota debe estar entre 1 y 9.")
            else:
                # Se crea el arreglo asociativo (diccionario)
                # con los datos del estudiante

                estudiante = {
                    "Expediente": expediente,
                    "Nombre": nombre,
                    "Materia": materia,
                    "Nota": nota
                }

                # Se agrega el estudiante a la lista de estudiantes con la funcion .append
                estudiantes.append(estudiante)

                print("======================================================================")
                print("El estudiante ha sido registrado correctamente:")
                print("======================================================================")
                print("Expediente | Nombre | Materia | Nota")
                print(
                    estudiante["Expediente"] + " | " +
                    estudiante["Nombre"] + " | " +
                    estudiante["Materia"] + " | " +
                    str(estudiante["Nota"])
                )
        except ValueError:
            print("La nota debe ser un numero entero")

    # Opción 2: modificar solo la nota del estudiante
    elif operacion == 2:
        print("Indique el expediente del estudiante a modificar: ")
        buscar = input()

        # Variable para saber si el estudiante existe
        encontrado = False

        for est in estudiantes:
            if est["Expediente"] == buscar:
                print("Estudiante encontrado: ", est["Nombre"])
                print("Indique la nueva nota (1 a 9): ")
                try: 
                    nueva_nota = int(input())

                    # Validación de la nueva nota
                    if nueva_nota < 1 or nueva_nota > 9:
                        print("La nota debe estar entre 1 y 9.")
                    else:
                        est["Nota"] = nueva_nota
                    print("La nota fue modificada correctamente.")
                except ValueError:
                    print("Debe ingresar un numero válido")

                encontrado = True

        # Si no se encontró el estudiante se muestra el mensaje
        if encontrado == False:
            print("No se encontró ningún estudiante con ese expediente.")

    # Opción 3: listar estudiantes
    elif operacion == 3:
        print("======================================================================")
        print("LISTADO DE ESTUDIANTES REGISTRADOS")
        print("======================================================================")

        if len(estudiantes) == 0:
            print("No hay estudiantes registrados.")
        else:
            print("Expediente | Nombre | Materia | Nota")
            for est in estudiantes:
                print(
                    est["Expediente"] + " | " +
                    est["Nombre"] + " | " +
                    est["Materia"] + " | " +
                    str(est["Nota"])
                )

    # Opción 4: salir
    elif operacion == 4:
        print("Gracias por utilizar el sistema.")
        break

    else:
        print("Opción inválida. Intente nuevamente.")

