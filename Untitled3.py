salario = int(input("Ingrese su salario: "))
deuda = input("Tiene deudas Si/No: ")
if salario < 1500000:
    print("No aplica para el credito")
else:
    if deuda == "Si":
        print("En revision por deudas")
    else:
        if salario >= 3000000: 
            print("credito aprobado - Cupo Alto")
        else:
            print("Credito aprobado - Cupo estandar")