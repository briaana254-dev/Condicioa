usuario = input("Ingrese su tipo de usuario (Estudiante), (Docente) (Externo): ")
libros = int(input("Ingrese la cantidad de libros prestados: "))
multa = input("Tiene multas (Si/No): ")

if multa == "Si":
    print("No puede pedir prestado, tiene multas pendientes ")
else:
    if usuario == "Estudiante":
        if libros >= 3:
            print("Cupo lleno")
        else:
            print("Prestamo aprobado")
    if usuario == "Docente":
        if libros >= 6:
            print("Cupo lleno")
        else:
            print("Prestamo aprobado")
    if usuario == "Externo":
        if libros >= 1:
            print("Cupo lleno")
        else:
            print("Prestamo aprobado")
    else:
        print("Tipo de usuario no valido")
