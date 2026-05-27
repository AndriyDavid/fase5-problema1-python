# Universidad Nacional Abierta y a Distancia - UNAD
# Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Andriy David Sanguino Martínez
# 1096700305
# Problema 1: Clasificación del nivel de compromiso de clientes

 
    #Función que clasifica el nivel de compromiso de una sesión
    #según la duración en segundos y la cantidad de clics.
    

def clasificar_compromiso(duracion, clics):
   
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

 
    #recorre la matriz de sesiones y muestra
    #el ID del cliente junto con su clasificación final.
    
def mostrar_informe(sesiones):
   

    print("INFORME DE NIVEL DE COMPROMISO DE CLIENTES")
    print("-" * 55)
    print("ID Cliente\tDuración\tClics\tClasificación")
    print("-" * 55)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente}\t\t{duracion}s\t\t{clics}\t{clasificacion}")


# Matriz con los datos iniciales de las sesiones
sesiones_clientes = [
    ["C1", 200, 10],
    ["C2", 45, 5],
    ["C3", 120, 6],
    ["C4", 250, 2],
    ["C5", 190, 9],
    ["C6", 80, 3]
]

# Llamado a la función principal del informe
mostrar_informe(sesiones_clientes)