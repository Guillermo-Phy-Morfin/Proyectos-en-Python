# -*- coding: utf-8 -*-
"""
Created on Thu Jan 27 11:11:49 2022

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt

#funcion definida para ambos metodos 
def integral(f, a, b, N, metodo):
    h = (b-a)/N
    if metodo =='t':
        return (h/2)*np.sum(f[:-1] + f[1:]) #la notación f[:-1] recorre el vector x = np.linspace(a,b, N+1) eliminando la última componete para hacer coincidir el termino i-esimo con el termino i+1-esimo
    if metodo =='s':
        return (h/3)*np.sum(f[0:-1:2] + 4*f[1::2] + f[2::2])
#función a integrar
fint = lambda x: np.sin(x)

a = 0
b = 2*np.pi
N = 20
#espaciado del intervalo
x = np.linspace(a,b, N+1)
fx = fint(x)
#valor numerico obtenido al implemetar la función
int_1 = integral(fx, a, b,  N, 't')
int_2 = integral(fx, a, b,  N, 's')


x1 = np.linspace(a,b, 300) #para suavizar
fx1 = fint(x1)

plt.plot(x1,fx1)
#visualizar los trapecios 
for i in range(N):
    xa = [x[i], x[i], x[i+1], x[i+1]]
    ya = [0, fint(x[i]), fint(x[i+1]), 0]
    plt.fill(xa,ya, 'white', edgecolor='black', ls='--')