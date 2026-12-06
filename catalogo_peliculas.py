# PROBLEMA 4: CATALOGO DE PELICULAS

# Crear una matriz con siete peliculas
catalogo = [
    ["Horizonte Azul", 2022, 8.5, "Drama"],
    ["Codigo Lunar", 2019, 9.0, "Ciencia ficcion"],
    ["Viaje Interior", 2021, 7.8, "Drama"],
    ["Ultima Senal", 2023, 8.2, "Suspenso"],
    ["Bosque de Cristal", 2020, 8.0, "Fantasia"],
    ["Ciudad Oculta", 2018, 7.5, "Accion"],
    ["Planeta Nueve", 2024, 9.1, "Ciencia ficcion"]
]

# Definir los criterios de seleccion
calificacion_minima = 8.0
anio_minimo = 2020

# Funcion para contar las peliculas
def contar_peliculas(matriz, nota_minima, fecha_minima):

    contador = 0

    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= nota_minima and anio >= fecha_minima:
            contador += 1

    return contador


# Llamar a la funcion
total = contar_peliculas(
    catalogo,
    calificacion_minima,
    anio_minimo
)

# Mostrar los resultados
print("====================================")
print("       CATALOGO DE PELICULAS")
print("====================================")
print("Calificacion minima:", calificacion_minima)
print("Ano minimo:", anio_minimo)
print("------------------------------------")
print("Total de peliculas que cumplen:", total)
print("====================================")
