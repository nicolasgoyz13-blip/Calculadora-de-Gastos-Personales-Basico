#Calculadora de Gastos Personal
from datetime import datetime

gastos = []


def agregar_gastos():
   print(
    "AGREGAR  GASTOS ")
   nombreproducto = input("INGRESE NOMBRE DEL PRODUCTO O SERVICIO : ")
   precioproducto = float(input("INGRESE PRECIO DEL PRODUCTO O SERVICIO : "))

   fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
   
   gasto = {
      "Nombre":nombreproducto,
      "Precio":precioproducto,
      "Fecha" :fecha_hora 
   }
   gastos.append(gasto)


def mostrar_total():
      print(
    "MOSTRAR TOTAL GASTADO ")
      total = 0
      for i, gasto in enumerate(gastos, start=1):
          print(f"\nGasto {i}")
          print(f"Nombre: {gasto['Nombre']}")
          print(f"Precio: {gasto['Precio']}")
          print(f"Fecha: {gasto['Fecha']}")
          total += gasto["Precio"]
          print("\nTotal Gastado: ",total)


def buscar_gasto():
    
    buscar = input("INGRESE BUSQUEDA : ")

    for gasto in gastos:
        if gasto["Nombre"].lower() == buscar.lower():
            for i, gasto in enumerate(gastos, start=1):
                print(f"Nombre: {gasto['Nombre']}")
                print(f"Precio: {gasto['Precio']}")
                print(f"Fecha: {gasto['Fecha']}")


    

while True:

   print("""
     CALCULADORA  DE  GASTOS   PERSONALES
      
      1. AGREGAR GASTOS
      
      2. MOSTRAR TOTAL GASTADO
      
      3. BUSCAR GASTOS POR CATEGORIA
    
      0. SALIR""")
   
   opcion = input("INGRESE OPCION : ")

   if opcion == "1":
       agregar_gastos()
   elif opcion == "2":
       mostrar_total()
   elif opcion == "3":
       buscar_gasto() 
   elif opcion == "0":
       break
   else:
       print("ERROR")
   