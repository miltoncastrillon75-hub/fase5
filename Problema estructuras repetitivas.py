# Estudiante Milton German Castrillon
# Grupo 213022
# Programa Ingenieria de Sistemas
# Codigo Fuente: Autoria propia

numero_residentes = int (input("ingrese la cantidad de vecinos: "))
cutota = float (input ("ingrese el valor de la cuota mensual: "))

al_dia = 0
morosos = 0
total_adeudado = 0

for i in range(1, numero_residentes + 1):
    print (f"\nresidente {i}:")
    pago = input("¿vecino efectuo pago? (si/no): ").lower ()
    if pago == "si":
      al_dia += 1
    else:
        morosos += 1
        total_adeudado += cutota
        
print ("\n---RESULTADOS---")
print (f"vecinos al dia: {al_dia} ")
print (f"vecinos morosos: {morosos} ")     
print (f"valor total adeudado: $ {total_adeudado} ") 
   