# practica con git y github

menu = [["pizza", "comida rapida", 25000 ],
["hamburguesa","comida rapida", 15000],
["perro caliente", "comida rapida", 10000],
["jugo de naranja", "bebida", 5000],
["ensalada", "comida saludable", 20000],
["verduras al vapor", "comida saludable", 15000]
["pasta", "comida italiana", 30000],
["lasagna", "comida italiana", 35000],
["sopa de pollo", "comida casera", 20000],
["arroz con pollo", "comida casera", 25000]]


def calcular_precio_final(categoria, precio_base):
    categoria_objetivo = "comida italiana"
    umbral_precio = 60000
    descuento = 0.15
    
    if categoria == categoria_objetivo and precio_base > umbral_precio:
         precio_final = precio_base - (precio_base * descuento)
    else:
         precio_final = precio_base
         return precio_final    
     
print ("menu del restaurante")
print ("-------------------------------------------------------")
for item in menu:
    nombre = item[0]
    categoria = item[1]
    precio_base = item[2]
    
    precio_final = calcular_precio_final(categoria, precio_base)
    
    print("producto: ", nombre)
    print("categoria: ", categoria)
    print ("precio base: $", precio_base)
    print("precio final: $", precio_final)
    print("-------------------------------------------------------")
    
    print(f"{nombre} - {categoria} - Precio: {precio_final}")
    