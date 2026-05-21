# Estudiante Milton German Castrillon
# Grupo 213022
# Programa Ingenieria de Sistemas
# Codigo Fuente: Autoria propia

dinero = float(input("ingrese la cantidad de dinero disponible: "))
precios = [2500, 2000, 3800, 4500, 1800]
cantidad_por_tipo = [0, 0, 0, 0, 0]
total_helados = 0
total_gastado = 0

while True:
    print("\ntipos de helados disponibles: ")
    print("1. vaso de helado - $2500")
    print("2. choco cono - 2000")
    print("3. paleta dracula $3800")
    print("4. polet - $4500")
    print("5. platillo - $1800")
    print("dinero disponible:", dinero)
    
    if dinero < min(precios):
        print ("\nNO alcanza el dinero para comprar ningun helado.")
        break
    
    opcion = input("seleccione el tipo de helado (1-5) o 'N' para salir: ")
    if  opcion.lower() == 'N':
        break
    
    opcion = int (opcion) - 1
    
    if 0 < opcion < len(precios):
        if dinero >= precios [opcion]:
            dinero -= precios [opcion]
            cantidad_por_tipo [opcion] += 1
            total_helados += 1
            total_gastado += precios[opcion]
            print (f"compra realizada. dinero restante: {dinero}")
        else:
            print("no tiene dinero suficiente para este helado. ")
    else:
        print ("opcion invalida")
        
print ("\n---RESULTADOS---")
print (f"cantidad total de helados comprados: {total_helados}")
print ("cantidad por tipo de helado:")
print (f"vaso de helado: {cantidad_por_tipo [0]}")
print (f"choco cono: {cantidad_por_tipo [1]}" )
print (f"paleta dracula: {cantidad_por_tipo [2]}")
print (f"polet: {cantidad_por_tipo [3]}")
print (f"platillo: {cantidad_por_tipo [4]}")
print (f"valor total gastado: ${total_gastado}")
if total_helados > 0:
    promedio = total_gastado/total_helados
    print (f"valor promedio helados: ${promedio:.2f}")
   
else:
    print ("no se compraron helados, no hay promedio. ")
print (f"dinero sobrante: $ {dinero}")
    