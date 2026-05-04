cantidad = int(input("Cantidad: "))
precio = float(input("Precio unitario: "))

total = cantidad * precio

if cantidad > 10:
    total_desc = total * 0.85
    print("Tiene descuento: ", total_desc)
else:
    print("No tiene descuento: ", total)
    
    