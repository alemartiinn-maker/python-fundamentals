#1.
#Carga de Datos:
#Crea una lista de diccionarios llamada ventas, donde cada diccionario represente una venta. Cada venta debe incluir las siguientes claves:
#«fecha»: una cadena de texto que represente la fecha de la venta (por ejemplo, «2024-01-01»).
#«producto»: una cadena de texto que represente el nombre del producto vendido.
#«cantidad»: un número entero que represente la cantidad de productos vendidos.
#«precio»: un número flotante que represente el precio unitario del producto.


ventas = [
  {
  "fecha": "01-01-2024" , 
  "producto" : "Computadoras" ,
  "cantidad" : 5 , 
  "precio": 1000.00
  }, 
     
  {
  "fecha": "01-02-2024" , 
  "producto" : "Lavarropas" ,
  "cantidad" : 3 , 
  "precio": 1500.50
  },
  {
  "fecha": "01-03-2024" , 
  "producto" : "Licuadora" ,
  "cantidad" : 9 , 
  "precio": 575.50
  }, 
  {
  "fecha": "01-04-2024" , 
  "producto" : "Heladera" ,
  "cantidad" : 7 , 
  "precio": 1700.75
  }
     
]

print("========== BASE DE DATOS ============")

#2. Cálculo de Ingresos Totales:
#Utiliza un bucle para iterar sobre la lista ventas y calcular los ingresos totales generados por todas las ventas. 
#Los ingresos totales se calculan multiplicando la cantidad vendida por el precio unitario para cada venta y sumando los resultados.

print("\n")
ingresos_totales = 0

for x in ventas: 
  operacion = x["cantidad"] * x["precio"]
  ingresos_totales+= operacion 
  
print(f"Los ingresos totales fueron de: {ingresos_totales}")

print("-" * 50)


#3.
# Análisis del Producto Más Vendido:
#Crea un diccionario llamado ventas_por_producto donde las claves sean los nombres de los productos y los valores sean la cantidad total vendida de cada producto.
#Utiliza este diccionario para identificar el producto que tuvo la mayor cantidad total vendida.

venta_maxima = 0
producto_mas_vendido = None

ventas_por_producto = {"computadoras": 5 , "lavarropas" : 5 , "licuadora" : 3 , "heladera" : 7 }

for producto , vendidos in ventas_por_producto.items():
  
  if vendidos > venta_maxima:
    venta_maxima = vendidos
    producto_mas_vendido = producto
    
print(f"El producto que mas se vendió fue {producto_mas_vendido} : {venta_maxima} unidades")
print("-"*50)


#4.Promedio de Precio por Producto:

precios_por_producto = {}

for v in ventas:
    nombre = v["producto"]
    cantidad = v["cantidad"]
    precio_u = v["precio"]
    ingreso_venta = cantidad * precio_u
    
    if nombre in precios_por_producto:
        suma_dinero, total_cant = precios_por_producto[nombre]
        precios_por_producto[nombre] = (suma_dinero + ingreso_venta, total_cant + cantidad)
    else:
        precios_por_producto[nombre] = (ingreso_venta, cantidad)

print("===Precio Promedio de Venta ==")
for producto, datos in precios_por_producto.items():
    dinero_total, unidades_totales = datos
    promedio = dinero_total / unidades_totales
    print(f"{producto}: ${promedio:,.2f}")
    


# 5. Ventas por Día
ingresos_por_dia = {}

for v in ventas:
    fecha = v["fecha"]
    cantidad = v["cantidad"]
    precio = v["precio"]
    total_venta = cantidad * precio
    
    if fecha in ingresos_por_dia:
        ingresos_por_dia[fecha] += total_venta
    else:
        ingresos_por_dia[fecha] = total_venta

print("--- Ingresos Totales por Día ---")
for fecha, total in ingresos_por_dia.items():
    print(f"Fecha: {fecha} - Ingreso Total: ${total}")


