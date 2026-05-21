# lista con nombres de 6 meses y valores de ventas
meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"]
ventas = [1000, 1500, 1200, 1300, 1100, 1400]
# limite de bono
limite_bono = 1500
# funcion para solicitar datos del vendedor

def solicitar_datos_vendedor():
    nombre = input("Ingrese el nombre del vendedor: ")
    return nombre
# solicitar cantidad nueva para el mes de julio ventas > a 0 si no informa error y vuelve a solicitar el dato
def solicitar_ventas_julio():
    while True:
        try:
            ventas_julio = float(input("Ingrese las ventas del mes de Julio: "))
            if ventas_julio > 0:
                return ventas_julio
            else:
                print("Error: Las ventas deben ser mayores a 0. Intente nuevamente.")
        except ValueError:
            print("Error: Entrada no válida. Por favor, ingrese un número.") 
            # devolver el nombre del vendedor y las ventas de julio
def main():
    nombre_vendedor = solicitar_datos_vendedor()
    ventas_julio = solicitar_ventas_julio()
    print(f"Vendedor: {nombre_vendedor}, Ventas de Julio: {ventas_julio}") 
            
# funcion para agregar las ventas de julio a la lista de ventas y diccionario de meses y ventas
    meses.append("Julio")
    ventas.append(ventas_julio) 

# funcion para bono con las ventas totales del año y el limite de bono
    ventas_totales = sum(ventas)
    if ventas_totales > limite_bono:
        print(f"El vendedor {nombre_vendedor} ha superado el límite de bono con ventas totales de {ventas_totales}.")
    else:
        print(f"El vendedor {nombre_vendedor} no ha superado el límite de bono con ventas totales de {ventas_totales}.")

1
if __name__ == "__main__":
    main()
    