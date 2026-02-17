#
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Universidad EAN (Bogotá - Colombia)
# Departamento de Sistemas
# Faculta de Ingeniería
#
# Proyecto EAN Python Collections
# @author Luis Cobo (lacobo@universidadean.edu.co)
# Fecha: Feb 16, 2026
# Versión: 0.0.1 -> 16 de febrero de 2026 -> Implementación inicial
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import math
from math import sqrt
# Definición de los tipos genéricos que usaremos
from typing import TypeVar, Generic, List, Optional, Any
from collections.abc import Callable
from datetime import datetime


T = TypeVar('T')
R = TypeVar('R')


# --------------------------------------------------------------------
class Arreglo(Generic[T]):
    """
    Un arreglo (o array) es una estructura de datos que almacena una
    colección finita, ordenada y homogénea de elementos en memoria
    contigua, todos del mismo tipo, accesibles mediante un índice numérico.
    """

    # Constructor
    def __init__(self, tamaño : int = 10):
        """
        Constructor de la clase. Crea un arreglo del tamaño dado
        """
        self.__tamaño = tamaño
        self.__datos : List[T | None] = [None] * tamaño


    # Propiedad que define el tamaño del arreglo
    @property
    def tamaño(self) -> int:
        return len(self.__datos)


    # Función para obtener el tamaño del arreglo
    def __len__(self) -> int:
        return len(self.__datos)


    def obtener_elemento(self, indice: int) -> T | None:
        """
        Permite obtener el elemento que se encuentra en el indice dado
        :param indice: la posición en el arreglo
        :return: el elemento en el indice indicado
        """
        tamx = len(self.__datos)
        if -tamx <= indice < tamx:
            return self.__datos[indice]
        else:
            return None


    def guardar_elemento(self, indice: int, elem: T) -> None:
        """
        Permite cambiar el elemento que se encuentra en el indice dado
        :param indice: el índice del elemento a cambiar
        :param elem: el elemento que vamos a guardar en el arreglo
        :return: None
        """
        tamx = len(self.__datos)
        if -tamx <= indice < tamx:
            self.__datos[indice] = elem


    @property
    def indices(self):
        """
        Permite trabajar con el rango de los índices del arreglo
        :return: un objeto rango
        """
        return range(self.tamaño)


    def __str__(self) -> str:
        """
        Permite obtener una representación como String del arreglo
        :return: la lista guardada como un string
        """
        resultado = 'Arreglo['
        n = 1
        for elemento in self.__datos:
            resultado += str(elemento)
            if n < len(self.__datos):
                resultado += ', '
            n += 1
        resultado += ']'
        return resultado


    def contiene_elemento(self, elemento: T) -> bool:
        """
        Permite saber si el elemento hace parte del arreglo
        :param elemento: el elemento a buscar
        :return: True si el elemento está en el arreglo. False si no
        """
        return elemento in self.__datos


    def indice_elemento(self, elemento: T) -> int | None:
        """
        Retorna la posición del elemento en el arreglo
        :param elemento: el elemento a buscar
        :return: El índice en que se encuentra el elemento en el arreglo
        basado en el índice cero. Retorna None si no se encuentra el elemento
        """
        for i in self.indices:
            elem = self[i]
            if elemento == elem:
                return i
        return None


    @property
    def primero(self) -> T | None:
        """
        Obtiene el primerelemento del arreglo
        :return: el primero del arreglo
        """
        if len(self.__datos) > 0:
            return self.__datos[0]
        else:
            return None


    @property
    def ultimo(self) -> T | None:
        """
        Obtiene el ultimo elemento del arreglo
        :return: el ultimo del arreglo
        """
        if len(self.__datos) > 0:
            return self.__datos[-1]
        else:
            return None


    def __eq__(self, otro) -> bool:
        """
        Permite saber si dos arreglos son iguales
        :param otro:  el arreglo contra el cual nos comparamos
        :return: True si son iguales, False si no
        """
        if isinstance(otro, Arreglo):
            return self.__datos == otro.__datos
        else:
            return False


    def copiar(self) -> 'Arreglo[T]':
        """
        Permite obtener una copia idéntica del arreglo self
        :return: un arreglo con el mismo contenido y tamaño de self
        """
        copia = Arreglo(self.tamaño)
        for i in self.indices:
            copia.guardar_elemento(i, self.__datos[i])
        return copia

# ---------------------------------------------------------------------

import pandas as pd
from dataclasses import dataclass

@dataclass(frozen=True)
class Persona:
    """
    Clase que representa una persona
    """
    cedula: int
    nombre: str
    edad: int
    genero: str
    num_hijos: int
    nivel_educativo: str
    estrato: int
    ingresos: int
    peso: int
    altura: int
    fuma: bool
    usa_lentes: bool
    tiene_casa: bool
    tiene_automovil: bool

# ---------------------------------------------------------------------

# ---------------------------------------------
def leer_personas_en_arreglo() -> Arreglo[Persona] | None:
    """
    Permite crear un arreglo con las personas que están
    en el archivo
    :return: un arreglo con las personas
    """
    archivo = "https://github.com/luiscobo/poo/raw/refs/heads/main/people.csv"
    df = pd.read_csv(archivo, sep=";", encoding="utf-8")
    lista : List[Persona] = []
    # Leemos los datos en una lista
    for index, row in df.iterrows():
        cedula = row["Cedula"]
        nombre = row["Nombres"].upper()
        edad = row["Edad"]
        genero = row["Genero"]
        num_hijos = row["No de hijos"]
        nivel_educativo = row["Nivel Educativo"]
        estrato = row["Estrato Socio"]
        ingresos = row["Ingresos"]
        peso = row["Peso"]
        altura = row["Talla"]
        fuma = row["Fuma"] == "SI"
        usa_lentes = row["Usa Lentes"] == "SI"
        tiene_casa = row["Tiene Casa"] == "SI"
        tiene_automovil = row["Tiene Automovil"] == "SI"
        p = Persona(cedula, nombre, edad, genero, num_hijos, nivel_educativo, estrato, ingresos, peso, altura, fuma, usa_lentes, tiene_casa, tiene_automovil)
        lista.append(p)
    # Ahora pasamos la lista a un arreglo
    resultado : Arreglo[Persona] = Arreglo(tamaño = len(lista))
    for i in range(len(lista)):
        resultado.guardar_elemento(i, lista[i])

    return resultado

if __name__ == '__main__':
    personas = leer_personas_en_arreglo()
    print(len(personas))
    print(personas.obtener_elemento(10))


