temp = float(input("Ingrese su temperatura: "))

if temp >= 37.5: 
    if temp > 39:
       print("Fiebre detectada - Fiebre alta")
    else: 
       print("Fiebre detectada")
else: 
    print("Temperatura normal")