from poblacion import *

def test_lee_poblacion(poblacion:list[RegistroPoblacion]):
    print("Contenido del fichero de población:")
    for registro in poblacion:
        print(registro)

def test_calcula_paises(poblacion:list[RegistroPoblacion]):
    print("Lista de países:")
    print(calcula_paises(poblacion))

def test_filtra_por_pais(poblacion:list[RegistroPoblacion], nombre_o_codigo:str):
    print(f"Filtrado por país o código: {nombre_o_codigo}")
    print(filtra_por_paises(poblacion, nombre_o_codigo))

def test_filtra_por_paises_y_anyo(poblacion:list[RegistroPoblacion], anyo:int, paises:list[str]):
    print(f"Filtrado por año: {anyo} y países: {paises}")
    print(filtra_por_paises_y_anyo(poblacion, anyo, paises))

def test_muestra_evolucion_poblacion(poblacion:list[RegistroPoblacion], nombre_o_codigo:str):
    print(f"Mostrando evolución de población para: {nombre_o_codigo}")
    muestra_evolucion_poblacion(poblacion, nombre_o_codigo)

def test_muestra_comparativa_paises_anyo(poblacion:list[RegistroPoblacion], anyo:int, paises:list[str]):
    print(f"Mostrando comparativa de países para el año: {anyo} y países: {paises}")
    muestra_comparativa_paises_anyo(poblacion, anyo, paises)


if __name__ == '__main__':
    poblacion = lee_poblacion('data/population.csv')
    test_lee_poblacion(poblacion)
    test_calcula_paises(poblacion)
    test_filtra_por_pais(poblacion, 'Spain')
    test_filtra_por_paises_y_anyo(poblacion, 2010, ['Spain', 'France'])
    test_muestra_evolucion_poblacion(poblacion, 'Spain')
    test_muestra_comparativa_paises_anyo(poblacion, 2010, ['Spain', 'France', 'Germany'])