# -*- coding: utf-8 -*-
"""
Created on Thu Feb  3 18:02:29 2022

@author: Memo
"""

import numpy as np 
import matplotlib.pyplot as plt
from scipy import integrate

#creamos una función cuyos parametros serán:
#a=radio del orificio en la lamina
#V=potencial fijo del disco en el centro del orificio 
#zi=distancia perpendicular inicial desde el centro del disco (altura inicial a la que se calcula el potencial)
#zf=distancia perpendicular final desde el centro del disco (altura final a la que se calcula el potencial)
def Potencial(a, V, zi, zf):
    z = np.linspace(zi, zf, 100)
    k = lambda z: 2*a/(np.sqrt(z**2 + 4*a**2))
    kz = k(z)
    Phi = np.zeros(len(z))
#Dentro de la función creamos un arreglo que contenga tanto ceros como puntos en nuestro espacio lineal z
#Para llenar el arreglo calculamos con un ciclo for el valor del potencial en cada punto
    for i in range(0, len(z)):
        K = lambda phi: 1/np.sqrt(1 - kz[i]**2*((np.sin(phi))**2))
        phi2 = integrate.quadrature(K, 0, np.pi/2)
        Phi[i] = (V/2)*(1-((kz[i]*z[i])/(np.pi*a))*phi2[0]) 
#Cuando llamemos a la funcion nos dará el valor del potencial y los puntos a los que corresponde        
    return Phi,z
#Creamos una lista con los valores del radio  para poder graficar los potenciales correspondientes en una misma figura    
al = [1,2,5]

for a in al:
    Phi1,z = Potencial(a, 1, 0.001, 10)
    
    plt.figure(1)
    plt.plot(z, Phi1, label = f'a = {a}')
    plt.title('Gráfica del potencial con $V=1$ para distintos valores de "a"')
    plt.xlabel('Altura (z)')
    plt.ylabel('Potencial ($\Phi(z)$)')
    plt.legend()