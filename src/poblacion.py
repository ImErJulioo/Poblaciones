from matplotlib import pyplot as plt
from collections import namedtuple
import csv
RegistroPoblacion = namedtuple('RegistroPoblacion', 'pais, codigo, año, censo')

def lee_poblacion(fichero):
    with open(fichero, encoding='utf-8') as f:
        lector = csv.reader(f)
        registros = []
        for pais, codigo, año, censo in lector:
            pais = str(pais)
            codigo = str(codigo)
            año = int(año)
            censo = int(censo)
            tupla = RegistroPoblacion(pais, codigo, año, censo)
            registros.append(tupla)
        return registros
    
def calcula_paises(poblaciones):
    paises=[]
    for registro in poblaciones:
        if registro.pais not in paises:
            paises.append(registro.pais)
    return paises

def filtra_por_paises(poblaciones, nombre_o_codigo):
    lista=[]
    for registro in poblaciones:
        if registro.pais == nombre_o_codigo or registro.codigo == nombre_o_codigo:
            lista.append((registro.año, registro.censo))
    return lista

def filtra_por_paises_y_anyo(poblaciones, anyo, paises):
    lista=[]
    for registro in poblaciones:
        if registro.año == anyo - 1 and registro.pais in paises:
            lista.append((registro.pais, registro.censo))
    return lista

def muestra_evolucion_poblacion(poblaciones, nombre_o_codigo):
    lista_años = []
    lista_habitantes = []
    for registro in poblaciones:
        if registro.pais == nombre_o_codigo or registro.codigo == nombre_o_codigo:
            lista_años.append(registro.año)
            lista_habitantes.append(registro.censo)
            
    plt.title("Evolución de la poblacion de " + nombre_o_codigo)
    plt.plot(lista_años, lista_habitantes)
    plt.show()

def muestra_comparativa_paises_anyo(poblaciones, anyo, paises):
    lista_paises = []
    lista_habitantes = []
    for registro in poblaciones:
        if registro.año == anyo and registro.pais in paises:
            lista_paises.append(registro.pais)
            lista_habitantes.append(registro.censo)

    plt.title("Comparativa de población en el año " + str(anyo))
    plt.bar(lista_paises, lista_habitantes)
    plt.show()