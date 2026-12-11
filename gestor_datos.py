# Programa de análisis de calificaciones de un grupo de alumnos
alumnos = ["Ana", "Luis", "Marta", "Carlos", "Elena"]
notas = [
    [7.5, 8.0, 6.5],  # Ana
    [4.0, 3.5, 4.5],  # Luis
    [9.0, 9.5, 8.5],  # Marta
    [5.0, 4.5, 5.5],  # Carlos
    [6.0, 7.0, 6.5],  # Elena
]


def calcular_media_alumno(i: int, matriz_notas) -> float | int:
    suma = 0
    for j in range(len(matriz_notas[i])):
        suma += matriz_notas[i][j]
    media = suma / len(matriz_notas[i])
    return media


def calcular_estadisticas(lista_alumnos, matriz_notas):
    total_aprobados = 0
    mejor_nota = 0
    mejor_alumno = ""

    for i in range(len(lista_alumnos)):
        media = calcular_media_alumno(i, matriz_notas)

        if media >= 5.0:
            total_aprobados += 1
        if media > mejor_nota:
            mejor_nota = media
            mejor_alumno = lista_alumnos[i]

        print(f"Alumno/a: {lista_alumnos[i]} - Media: {round(media, 2)}")

    print(f"\nTotal total_aprobados: {total_aprobados}")
    print(f"Mejores expediente: {mejor_alumno} ({round(mejor_nota, 2)})")


calcular_estadisticas(alumnos, notas)
