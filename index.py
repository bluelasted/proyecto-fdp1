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
  print("PRODUCTOS CON BAJO STOCK:")
  print("")

  contador = 0

  for i in range(len(productos)):

    if stocks[i] < 15:
      contador += 1

      print(contador, "-", productos[i], "| Stock:", stocks[i])
      
def reporte_sobre_stock():
  print("")
  print("PRODUCTOS CON ALTO VOLUMEN EN ALMACÉN (SOBRE-STOCK):")
  print("")
  
  contador = 0
  
  for i in range(len(productos)):
    
    if stocks[i] > 25:
      contador += 1
      
      print(contador, "-", productos[i], "| Stock acumulado:", stocks[i])
      
  if contador == 0:
      
    print("No hay productos con sobre-stock actualmente.")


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
  print("PRODUCTOS TOP 5 MENOS VENDIDOS:")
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


def modificar_stock():
  print("")
  print("MODIFICAR STOCK:")
  print("")

  nombre = input("Ingrese el nombre del producto: ")

  contador = 0

  for i in range(len(productos)):

    if productos[i] == nombre:

      contador += 1

      print("")
      print(contador, "-", productos[i], "| Stock actual:", stocks[i])

      nuevo_stock = int(input("Ingrese el nuevo stock: "))

      stocks[i] = nuevo_stock

      print("")
      print("Stock actualizado correctamente.")
      print(productos[i], "| Nuevo stock:", stocks[i])

  if contador == 0:
    print("")
    print("Producto no encontrado.")
    
def eliminar_producto():
  print("")
  print("ELIMINAR PRODUCTO")
  print("")

  for i in range(len(productos)):
    print(i + 1, "-", productos[i])

  opcion = int(input("-> Seleccione el número del producto a eliminar: "))

  if opcion >= 1 and opcion <= len(productos):

    indice = opcion - 1

    eliminado = productos[indice]

    productos[indice] = ""
    stocks[indice] = 0
    ventas[indice] = 0

    print("")
    print("Producto eliminado:", eliminado)

  else:
    print("")
    print("Opción inválida.")

def iniciar_sesion():
  print("*--------------------------------------*")
  print("  BIENVENIDO AL SISTEMA DE INVENTARIO   ")
  print("*--------------------------------------*")
  
  usuario_correcto = "admin"
  clave_correcta = "1234"
  
  ingreso = True
  
  while ingreso:
    print("")
    usuario_ingresado = input("----> Usuario: ")
    clave_ingresada = input("----> Contraseña: ")
    
    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
      print("")
      print("¡Acceso concedido! Ingresando al sistema...")
      ingreso = False
      
    else:
      print("")
      print("Usuario o contraseña incorrectos. Intente de nuevo.")

def menu_principal():

  opcion = -1

  while opcion != 0:

    print("")
    print("*------ MENÚ DE OPCIONES ------*")
    print("1 ----> Ver productos")
    print("2 ----> Ver productos con bajo stock")
    print("3 ----> Ver productos con sobre stock")
    print("4 ----> Top 5 de productos más vendidos")
    print("5 ----> Top 5 de productos menos vendidos")
    print("6 ----> Modificar stock")
    print("7 ----> Eliminar producto")
    print("0 ----> Salir del sistema")
    print("")

    opcion = input("-> Ingrese una opción: ")

    if opcion == "1":
      reporte_productos()

    elif opcion == "2":
      reporte_stock_bajo()
      
    elif opcion == "3":
      reporte_sobre_stock()

    elif opcion == "4":
      reporte_top_ventas()

    elif opcion == "5":
      reporte_menos_ventas()

    elif opcion == "6":
      modificar_stock()
      
    elif opcion == "7":
      eliminar_producto()

    elif opcion == "0":
      print("")
      print("")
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
    
iniciar_sesion()

menu_principal()
