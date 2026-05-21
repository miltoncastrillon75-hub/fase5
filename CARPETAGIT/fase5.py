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
    umbral_precio = 60000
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
    mostrar_menu = input("¿Desea ver el menú del restaurante? (si/no): ")
    if mostrar_menu.lower() == "si":
     print("-------------------------------------------------------")
    
    
print("producto: ", nombre)
print("categoria: ", categoria)
print ("precio base: $", precio_base)
print("precio final: $", precio_final)    
     
    

for i in range(len(menu)):
    print(i + 1, ".", menu[i][0],
          "-categoria: ", menu[i][1],
          "-precio: $", menu[i][2])
    
print("digitte t para terminar la compra")
    
opcion = int(input("Seleccione un producto por su numero: "))

producto= menu[opcion - 1]
nombre = producto[0]
categoria = producto[1]
precio_base = producto[2]

precio_final, aplica_descuento = calcular_precio_final(categoria, precio_base)

print("-------------------------------------------------------")
    
    
print("producto: ", nombre)
print("categoria: ", categoria)
print ("precio base: $", precio_base)
print("precio final: $", precio_final)
print("-------------------------------------------------------")
    
print(f"{nombre} - {categoria} - Precio: {precio_final}")
if aplica_descuento:
    print("¡Felicidades! Has obtenido un descuento.")