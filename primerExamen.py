
cafeteria = "cafe sena"


IVA = 0.19


nombre = input("ingresa tu nombre: ")
producto = input("ingresa nombre del producto: ")
precio = float(input("ingresa el precio del producto: "))
cantidad = int(input("ingresa la cantidad: "))


if cantidad <= 0:
    print("error: la cantidad debe ser mayor a cero")
elif precio < 0:
    print ("erro: el precio no puede ser negativo")
else: 
     
    subtotal = precio * cantidad 
    valor_iva = subtotal * IVA 
    total = subtotal + valor_iva

   
    print("\n--- FACTURA ---")
    print("cliente:", nombre)
    print("cafeteria:", cafeteria)
    print("producto:", producto)
    print("cantidad:", cantidad)
    print("IVA:", valor_iva)
    print("total a pagar:", total)

    
    
    edad = int(input("\ningresa tu edad: "))
    if edad < 18:
        print("no puede comprar cafe")
    else:
        print("compr realizada")

  
    print("gracias por su compra", nombre, ", vuelva pronto a", cafeteria)