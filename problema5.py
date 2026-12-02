# Matriz de horas trabajadas durante la semana

matriz = [
    ["Juan", 8, 8, 8, 8, 10],
    ["Maria", 8, 8, 8, 8, 8],
    ["Pedro", 7, 8, 8, 8, 7],
    ["Laura", 9, 9, 9, 9, 9]
]

# Mostrar la matriz
print("REGISTRO DE HORAS SEMANALES")
print(matriz)

# Funcion para calcular las horas semanales

def calcular_horas(recurso):

    total = 0

    for i in range(1, 6):
        total += recurso[i]

    return total


# Funcion para clasificar la jornada laboral 

def clasificar_jornada(total):

    if total > 40:
        return "sobretiempo"
    else:
        return "horario estandar"

# Programa principal

print("\n======================================")
print("   REPORTE DE HORAS SEMANALES")
print("======================================")

for recurso in matriz:

    nombre = recurso[0]

    total = calcular_horas(recurso)

    clasificacion = clasificar_jornada(total)

    print("\nNombre del recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)

    print("--------------------------------------")

print("\nProceso finalizado correctamente.")
