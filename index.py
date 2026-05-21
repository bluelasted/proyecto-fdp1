productos = [
  "Martillo", "Destornillador", "Taladro", "Llave Inglesa", "Cemento", "Pintura", 
  "Tornillos", "Clavos", "Sierra", "Cinta Métrica"
]
stocks = [15, 30, 20, 10, 5, 12, 25, 18, 8, 40]
ventas = [5, 12, 8, 3, 1, 6, 10, 7, 2, 20]

def reporte_productos():
  print("")
  print("LISTADO DE PRODUCTOS:") 
  print("")
  
  contador = 0
  for i in range(len(productos)):
    contador += 1
    print(contador, "-", productos[i], "| Stock:", stocks[i], "| Ventas:", ventas[i])    
                 
def reporte_stock_bajo():
  print("")
  print("PRODUCTOS CON BAJO STOCK: ")
  print("")
  
  contador = 0
  for i in range(len(productos)):
    
    if stocks[i] < 15:
      contador += 1
      print(contador, "-", productos[i], "| Stock:", stocks[i])
      
def reporte_top_ventas():
  print("")
  print("PRODUCTOS TOP 5 MÁS VENDIDOS:")
  print("")
  
  top = []
  
  for r in range(5):
    mayor = 0
    ranking = 0
    
    for i in range(len(productos)):
      if i not in top and ventas[i] > mayor:
        mayor = ventas[i]
        ranking = i
    
    top.append(ranking)

    print(r + 1, "-", productos[ranking], "| Ventas:", ventas[ranking])
    
def reporte_menos_ventas():
  print("")
  print("PRODUCTOS TOP 5 MENOS VENDIDOS: ")
  print("")
  
  top = []

  for r in range(5):
    menor = 999
    ranking = -1

    for i in range(len(productos)):
      if i not in top and ventas[i] < menor:
        menor = ventas[i]
        ranking = i

    top.append(ranking)

    print(r + 1, "-", productos[ranking], "| Ventas:", ventas[ranking])
      
def menu_principal():
  opcion = -1
  
  while opcion != 0: 
    print("")
    print("*------ MENÚ DE OPCIONES ------*")
    print("1 ----> Ver productos")
    print("2 ----> Ver productos con bajo stock")
    print("3 ----> Top 5 de productos más vendidos")
    print("4 ----> Top 5 de productos menos vendidos")
    print("0 ----> Salir del sistema")
    print("")

    opcion = input("➜ Ingrese una opción: ")

    if opcion == "1":
      reporte_productos()
    elif opcion == "2":
      reporte_stock_bajo()
    elif opcion == "3":
      reporte_top_ventas()
    elif opcion == "4":
      reporte_menos_ventas()
    elif opcion == "0":
      print("")
      print("Saliendo del sistema...")
      break
    else: 
      print("")
      print("Opción inválida, por favor ingrese una opción válida.")
      
    print("")
    regresar = input("¿Desea volver al menú? (s/n): ")

    if regresar == "n":
      print("")
      print("Saliendo del sistema.")
      break

menu_principal()