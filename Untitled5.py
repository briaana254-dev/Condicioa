edad = int(input("Ingrese su edad: "))
hora= int(input("Ingrese la hora del viaje (0-23): "))

if edad <= 0:
    print("Error")
elif edad < 5:
    print("Es gratis")
elif edad >= 5 and edad <= 17:
    if hora >= 15 and hora <= 20:
        print("Paga $2000")
    else:
        print("Paga $1500")
elif edad >= 18 and edad <= 64:
    if hora >= 15 and hora <= 20:
        print("$3200")
    else:
        print("$2500")
elif edad >= 65:
    if hora >= 15 and hora <= 20:
        print("$1500")
    else:
        print("$1000")