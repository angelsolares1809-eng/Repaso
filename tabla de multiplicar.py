#tablas de multiplicacion usando ciclo for
#solicitar datos al usuario
limite_tablas = int(input("ingrese la tabla: "))
limite_multiplicacion = int(input("ingrese la multiplicacion: "))
#variable controladora de tablas
tablas = 1
#ciclo for para generar tablas de multiplicar
for tabla_beign in range(tablas, limite_tablas+1 ):
    print("\n=============")
    #print("ntabla del #", table begin)
    print (f"\ntabla: {tabla_beign}")
    print("\n===============")
    #ciclo interno para generar multiplicaciones internas
    for multiplicacion in range(1, limite_multiplicacion + 1):
        resulado = tabla_beign * multiplicacion
        print(tabla_beign, "*", multiplicacion, "=", resulado)


#generacion de tablas usando ciclos while
#mientas se cumple sentencias ocurre una funcion

    limite_tablas = input("ingrese la tabla: ")
    limite_multiplicacion = input("ingrese la multiplicacion: ")
    #variable controladora de tablas
    tablas = 1
    #ciclo while para generar tablas
    #mientas tabla que empieza en 1 menor al limite indicado por el usuario
    while tablas <= limite_tablas + 1:
        print("\n=============")
        print (f"\ntabla: {tablas}")
        print("\n==============")
        #variable controlada de multiplicacion
        multiplicacion = 1
        #ciclo para multiplicar
        #mientras la variable multiplicacion que empieza en 1 sea menor o igual al limite de multiplicacion
        while multiplicacion <= limite_multiplicacion:
            resultado = tablas * multiplicacion
            print(tablas, "*", multiplicacion, "=", resultado)
            multiplicacion += 1
            tablas += 1

            print("\ntablas generadas correctamente")

            #generacion de tablas usando ciclos do while
            #solicitud de datos al usuario

            limite_tablas = int(input("ingrese la tabla: "))
            limite_multiplicacion = int(input("ingrese la multiplicacion: "))
            #variable controladora de tablas
            tabla = 1
            #generacion utilizando estructura hacer - mientras
            #do{ - estado
            #funcion a realizar
            #}while (sentencia logica)
            while True:
                print("\n-------------")
                print("\ntabla del #", tabla)
                print("\n---------")
                multiplicacion = 1
                #aninado el ciclo while para multiplicaciones
                while True:
                    resultado = tablas * multiplicacion
                    print(tablas, "*", multiplicacion, "=", resultado)
                    #cierre del ciclo do while inicial
                    if multiplicacion > limite_multiplicacion:
                        break
                    tabla += 1
                    #cierre con validacion para el limite de tablas
                if tabla > limite_tablas:
                    break
                print("\ntablas guardadas correctamente")



