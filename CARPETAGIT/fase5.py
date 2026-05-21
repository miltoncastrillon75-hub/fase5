# practica con git y github

menu = [["pizza", "comida rapida", 25000 ],
["hamburguesa","comida rapida", 15000],
["perro caliente", "comida rapida", 10000],
["jugo de naranja", "bebida", 5000],
["ensalada", "comida saludable", 20000],
["verduras al vapor","comida saludable", 15000],
["pasta","comida italiana", 30000],
["lasagna", "comida italiana", 35000],
["sopa de pollo", "comida casera", 20000],
["arroz con pollo", "comida casera", 25000]]


def calcular_precio_final(categoria, precio_base):
    categoria_objetivo = "comida italiana"
    umbral_precio = 25000
    descuento = 0.15
    
    if categoria == categoria_objetivo and precio_base > umbral_precio:
         precio_final = precio_base - (precio_base * descuento)
         aplica_descuento = True
    else:
         precio_final = precio_base
         aplica_descuento = False
         
    return precio_final, aplica_descuento

total_compras = 0

while True:
   print("\n Bienvenido a nuestro restaurante. Aquí está nuestro menú:")
   
   
   for i in range(len(menu)):
       print(i + 1, ".", menu[i][0],
          "-categoria: ", menu[i][1],
          "-precio: $", menu[i][2])
       
   print("\nDigite t para terminar la compra")
   opcion = input("\nSeleccione un producto por su numero: ")
   if opcion.lower() == "t" :
       break
   
   if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(menu):
        print("Opción inválida. Por favor, seleccione un producto válido.")
        continue
   producto = menu[int(opcion)- 1]
   nombre = producto[0]
   categoria = producto[1]
   precio_base = producto[2]  
   
   
   precio_final, aplica_descuento = calcular_precio_final(categoria, precio_base)
   total_compras += precio_final
   
   print("\n---------------producto seleccionado----------------")
   print("producto:", nombre)
   print("precio base: $", precio_base)
   

   if aplica_descuento:
       print("aplica descuento: $", precio_base * 0.15) 
       
   else:
       print("no aplica descuento")
       
       print("precio final: $", precio_final)
       
print(("\n------factura final-------"))
print("total a pagar: $", total_compras)
print("¡Gracias por su compra!")
       
             

       
       

   
   
   
   

    

    
     
