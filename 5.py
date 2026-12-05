asistencia = int(input("Porcentaje de asistencia: "))
nota = int(input("Nota final (0-20): "))

if asistencia >= 80:
    if nota >= 19:
        print("estatus sobresaliente")
    elif nota >= 14:
        print("aprobado")
    elif nota >= 10:
        print("en recuperacion")
    else:
        print("reprobado")
else:
    print("reprobado por inasistencia")