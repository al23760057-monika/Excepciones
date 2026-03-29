def pedir_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("  ⚠️  Solo se aceptan números enteros. Intenta de nuevo.\n")

        except CalificacionFueraDeRangoError:
         print("  ⚠️  La calificación debe estar entre 0 y 100. Intenta de nuevo.\n")

        finally:
         print(" Estudiantes registrados: 1\n")
            

        nombre = input("Nombre del estudiante: ")
        calificacion = int(input("Calificación (0-100): "))

        print(f"\nEstudiante: {nombre}, Calificación: {calificacion}")

        prueba



