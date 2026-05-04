dinero = input("Tiene dinero? (Si/No): ")
bus = input("Se encuentra lleno el bus? (Si/No): ")
adulto = int(input("Ingrese la edad del adulto: "))
if dinero == "No":
    print("No puede abordar, saldo insuficiente ")
else:
    if bus == "Si":
        print("No puede abordar, bus lleno")
    else:
        if adulto > 60:
            print("Aborda gratis por ser adulto")
        else:
            print("Aborda normalmente")