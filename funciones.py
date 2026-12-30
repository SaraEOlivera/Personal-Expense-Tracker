import sqlite3
from datetime import date
from datetime import datetime
import validaciones
import db

def ver_gastos():
    try:
        print("GASTOS REGISTRADOS")
        lista = db.ver_gastos()
        if not lista:
            print("No hay gastos registrados")
        else:
            print("**********************************")
            print("Estos son los gastos registrados:")
            for gasto in lista:
                numero, detalle, importe, categoria, fecha = gasto
                print(f"{numero}. {detalle}: ${importe} categoria: {categoria} - {fecha}")
    except sqlite3.Error as e:
        print(f"Hay un error en la base de datos: {e}")

def buscar_gastos():
    salir = False
    try:
        while salir == False:
            try:
                print("BUSCAR GASTOS")
                print("*********************")
                print("1. Buscar gastos por fechas")
                print("2. Buscar gastos por detalles")
                print("3. Buscar gastos por categorías")
                print("0. Volver al menú anterior")

                opcion = int(input("Ingrese una opcion para buscar gastos: "))
                if opcion == 1:
                    try:
                        mes_ingresado = input("Ingrese el mes del gasto: ").strip()
                        mes_formateado = mes_ingresado.zfill(2)
                        if int(mes_formateado) < 1 or int(mes_formateado) > 12:
                            print(f"No ingresó el mes correcto: {mes_formateado}")
                            return
                        anio = input("Ingrese el año del gasto: ").strip()
                        if int(anio) < 2025 or int(anio) > 2026:
                            print(f"No ingresó el año correcto: {anio}")
                            return
                        if not mes_formateado or not anio:
                            print(f"{mes_formateado} no es un dato correcto")
                            return
                        else:
                            lista = db.buscar_gasto_mes(mes_formateado, anio)
                            if not lista:
                                print(f"No hay gastos registrados el mes {mes_formateado} de {anio}")
                            else:
                                print("**********************************")
                                print(f"Gastos registrados el {mes_formateado} de {anio}:")
                                for gasto in lista:
                                    detalle, importe, fecha = gasto
                                    print(f"{detalle}: ${importe} - {fecha}")
                    except ValueError:
                        print(f"El mes ingresado y el año deben ser numéricos")

                elif opcion == 2:
                    detalle = input("Ingrese el detalle de los gastos que busca: ").strip()
                    lista = db.buscar_gasto_detalle(detalle)
                    if not lista:
                        print(f"No hay gastos registrados con el detalle {detalle}")
                    else:
                        print("**********************************")
                        print(f"Estos son los gastos registrados con detalle {detalle}:")
                        for gasto in lista:
                            item, detalle, importe, fecha = gasto
                            print(f"{item}. {detalle}: ${importe} - {fecha}")

                elif opcion == 3:
                    categoria = input("Ingrese la categoria de los gastos que busca: ").strip()
                    lista = db.buscar_gasto_categoria(categoria)
                    if not lista:
                        print(f"No hay gastos registrados bajo la categoría {categoria}")
                    else:
                        print("**********************************")
                        print(f"Estos son los gastos registrados con categoría {categoria}:")
                        for gasto in lista:
                            detalle, importe, fecha = gasto
                            print(f"{detalle}: ${importe} - {fecha}")

                elif opcion == 0:
                    salir = True
                else:
                    salir = True
            except ValueError:
                print("Elegir una opción para buscar gastos.")
            except sqlite3.Error as e:
                print(f"Hay un error en la base de datos: {e}")
            except Exception as e:
                print(f"{e}. Error.")
    except KeyboardInterrupt:
        print("Interrupió las opciones")
    finally:
        print("Vuelve al menu anterior")

def agregar_gasto(anio_min:int, anio_max:int)-> str:
    print("AGREGAR UN GASTO:")
    try:
        detalle = input("Ingrese el detalle del gasto: ").strip()
        if not validaciones.tiene_letras(detalle):
            print(f"El detalle '{detalle}' debe contener letras")
            return
        categoria = input("Ingrese categoria del gasto: ").strip()
        if not validaciones.tiene_letras(categoria):
            print(f"La categoría '{categoria}' debe contener letras")
            return

        if not detalle or not categoria:
            print(f"Ingresó campo vacío")
            return

        importe = float(input("Ingrese el importe del gasto: "))
        if validaciones.importe_invalido(importe): #True
            print(f"{importe} debe corresponder con el importe del gasto y ser un número mayor a 0")
            return
        
        fecha = input(f"Ingrese la fecha del gasto (DD-MM-YYYY) entre {anio_min} y {anio_max}: ").strip()
        try:
            fecha_ingresada = datetime.strptime(fecha, "%d-%m-%Y")
            if not (anio_min <= fecha_ingresada.year <= anio_max):
                print(f"El año debe ser entre {anio_min} y {anio_max}")
                return
            fecha_modificada = fecha_ingresada.strftime("%Y-%m-%d")
        except ValueError:
            print("Ingrese fecha con formato DD-MM-YYYY")
            return
        
        db.insertar_gasto(detalle, importe, categoria, fecha_modificada)
        print(f"Gasto {detalle} registrado")

    except ValueError:
        print("Escribir los gastos de forma numérica y mayores a 0.")
    except sqlite3.Error as e:
        print(f"EL gasto no fue agregado por un error en la base de datos: {e}")
    except Exception as e:
        print(f"{e}. Error.")

def actualizar_gastos():
    print("MODIFICAR UN GASTO")
    try:
        detalle = input("Que gasto queres modificar? ")
        if not detalle.strip():
            print(f"Ingresó campo vacío")
            return
        
        print(f"Gastos correspondientes al detalle {detalle}: ")
        lista = db.buscar_gasto_detalle(detalle)
        if not lista:
            print(f"No hay gastos registrados con el detalle {detalle}")
            return
        else:
            print("**********************************")
            print(f"Estos son los gastos registrados con detalle {detalle}:")
            for gasto in lista:
                numero, detalle, importe, fecha = gasto
                print(f"{numero}. {detalle}: ${importe}  - {fecha}")

            item = int(input("Seleccione el numero de gasto que quiere modificar: "))
            ids = []
            for gasto in lista:
                numero = ids.append(gasto[0])
            if item not in ids:
                print(f"El número {item} no está dentro de los registrados")
                return
            
            nuevo_detalle = input("Ingrese o reescriba el detalle: ")
            nueva_categoria = input("Ingrese o reescriba la categoria: ")
            if not nuevo_detalle.strip() or not nueva_categoria.strip():
                print(f"Ingresó campo vacío")
                return
            if not validaciones.tiene_letras(nuevo_detalle):
                print(f"{nuevo_detalle} debe contener letras")
                return                  
            if not validaciones.tiene_letras(nueva_categoria):
                print(f"{nueva_categoria} debe contener letras")
                return
            
            nuevo_importe = float(input("Ingrese el nuevo importe: "))
            if validaciones.importe_invalido(nuevo_importe):
                print(f"{nuevo_importe} debe corresponder con el importe del gasto y ser un número mayor a 0")
                return

            nueva_fecha = input("Ingrese la fecha del gasto (YYYY-MM-DD): ").strip()
            try:
                fecha_ingresada = date.fromisoformat(nueva_fecha)
            except ValueError:
                print("Ingrese fecha con formato YYYY-MM-DD")                        
                
            db.actualizar_gasto(nuevo_detalle, nuevo_importe, nueva_categoria, fecha_ingresada, item)
        

    except ValueError:
        print("Escribir los datos de forma numérica y mayores a 0.")
    except sqlite3.Error as e:
        print(f"Hay un error en la base de datos: {e}")
    except Exception as e:
        print(f"{e}. Error.")

def eliminar_gastos():
    print("ELIMINAR UN GASTO")
    try:
        detalle_ingresado = input("Qué gasto quiere eliminar: ").strip()
        if not detalle_ingresado.strip():
            print(f"Ingresó campo vacío")
            return
        if detalle_ingresado.isnumeric():
            print("Debe ingresar texto")
            return
        
        print(f"Gastos correspondientes al detalle {detalle_ingresado}:")
        lista = db.buscar_gasto_detalle(detalle_ingresado)
        if not lista:
            print(f"No hay gastos registrados bajo el detalle {detalle_ingresado}")
            return
        else:
            print("****************************************")
            print(f"Estos son los gastos registrados de {detalle_ingresado}:")
            for gasto in lista:
                numero, detalle, importe, fecha = gasto
                print(f"{numero}. {detalle} ${importe} - {fecha}")

            item = int(input("Ingrese el numero de gasto a eliminar: "))
            lista_id = []
            for gasto in lista:
                numero = lista_id.append(gasto[0])

            if item in lista_id:
                for gasto in lista:
                    numero, detalle, importe, fecha = gasto
                    if numero == item:
                        print(f"{numero}. {detalle} ${importe} - {fecha}")
                respuesta = input("Confirma que desea eliminar este gasto? S/N ").strip().lower()
                if respuesta == "s":
                    db.eliminar_gasto(item)
                else:
                    print("No se eliminó el elemento")
                    return
            else:
                print(f"{item} no corresponde a un elemento registrado")
                return
    except ValueError:
        print("Escribir los números en forma numérica")
    except sqlite3.Error as e:
        print(f"Hay un error en la base de datos: {e}")
    except Exception as e:
        print(f"{e}. Error.")

def calcular_total():
    try:
        print("CALCULAR TOTAL DE GASTOS INGRESADOS")
        lista = db.ver_gastos()
        if not lista:
            print("No hay gastos registrados para calcular")
        else:
            print("**********************************")
            print("Total de gastos registrados:")
            suma = 0
            for gasto in lista:
                item, detalle, importe, categoria, fecha = gasto
                suma += importe
            print(f"Total: {suma}")
    except sqlite3.Error as e:
        print(f"Error en la base de datos: {e}")

def calcular_mensual():
    try:
        print("CALCULAR TOTAL DE GASTOS MENSUALES")
        mes_ingresado = input("Ingrese el mes del gasto: ")

        if not mes_ingresado.strip():
            print(f"Ingresó un campo vacío")
            return
        mes_formateado = mes_ingresado.zfill(2)
        if int(mes_formateado) < 1 or int(mes_formateado) > 12:
            print(f"No se ingresó un mes correcto: {mes_formateado}")
            return
        anio_ingresado = input("Ingrese el año del gasto: ")
        if not anio_ingresado.strip():
            print(f"Ingresó un campo vacío")
            return
        
        if int(anio_ingresado) < 2026 or int(anio_ingresado) > 2026:
            print(f"{anio_ingresado} no es un año registrado")
            return
        if not mes_formateado or not anio_ingresado:
            print(f"{mes_formateado} o {anio_ingresado} no son datos correctos")
            return
        else:
            lista = db.ver_mes_anio(mes_formateado, anio_ingresado)
            if not lista:
                print(f"No hay gastos registrados el mes {mes_formateado} de {anio_ingresado}")
            else:
                print("**********************************")
                print(f"Gastos registrados el {mes_formateado} de {anio_ingresado}:")
                suma = 0
                for gasto in lista:
                    detalle, importe, = gasto
                    suma += importe
                    print(f"{detalle}: ${importe}")
                print(f"Total gastos mensuales: {suma}")
    except ValueError:
        print(f"El mes y año ingresado: {mes_ingresado} y {anio_ingresado} deben ser numéricos")
    except sqlite3.Error as e:
        print(f"Error en la base de datos {e}")

def agrupar_categorias():
    try:
        print("AGRUPAR GASTOS SEGÚN CATEGORÍA")
        lista = db.ver_gastos()
        if not lista:
            print("No hay gastos registrados para calcular")
        else:
            print("**********************************")
            print("Gastos Y Categorías:")

            lista_importes = []
            lista_categorias = []
            for gasto in lista:
                item, detalle, importe, categoria, fecha = gasto
                lista_importes.append(importe)
                lista_categorias.append(categoria.title())
        
            dic_categorias = {}
            for indice, categoria in enumerate(lista_categorias):
                importe = lista_importes[indice]

                if categoria in dic_categorias:
                    dic_categorias[categoria] += importe
                else: 
                    dic_categorias[categoria] = importe

            for categoria, importe in dic_categorias.items():
                print(f"{categoria}: ${importe}")
    except sqlite3.Error as e:
        print(f"Error en la base de datos: {e}")

