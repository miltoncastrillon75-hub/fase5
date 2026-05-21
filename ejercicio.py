iva = 0.19
producto = input ("ingrese nombre de producto: ")
precio = float (input ("ingrese precio del producto: "))
print ("categorias disponibles: ")
print ("11 - basico(sin iva)")
print ("22 - estandar(iva 19%)")
print ("33 - lujo (iva + recargo 5%)")
if precio <= 0:
   print ("ERROR el precio debe ser mayor a cero")
   exit ()
categoria = input ("ingrese el codigo de categoria (11/22/33): ")
if categoria == "11":
      valor_final = precio
elif categoria == "22":
      valor_final = precio + (precio * iva)
elif categoria == "33": 
      valor_final = precio + (precio * iva) + (precio * 0.05)
else:
    print ("error categoria invalida.")
    exit()
print (f"producto: {producto}")
print (f"valor final: ${valor_final}")
   
      
           
          