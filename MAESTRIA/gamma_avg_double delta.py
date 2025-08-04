# -*- coding: utf-8 -*-
"""
Created on Fri Sep 27 22:04:59 2024

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt


# Definir la función para el logaritmo del promedio de R
def R(E, eta1, eta2, d):
    #return -np.sqrt(2*E)/(2*d)*np.log(np.abs((-4*np.sqrt(2*E+2j*c*E)**2*(eta1**2+eta2**2)-(4*np.sqrt(2*E+2j*c*E)**2)**2-2*eta1**2*eta2**2+(2*eta1**2*eta2**2-8*np.sqrt(2*E+2j*c*E)**2*eta1*eta2)*np.cos(2*d*np.sqrt(2*E+2j*c*E))-4*eta1*eta2*(eta1+eta2)*np.sqrt(2*E+2j*c*E)*np.sin(2*d*np.sqrt(2*E+2j*c*E)))/((2j*np.sqrt(2*E+2j*c*E)-eta1)*(2j*np.sqrt(2*E+2j*c*E)-eta2)*np.exp(-1j*d*np.sqrt(2*E+2j*c*E))-eta1*eta2*np.exp(1j*d*np.sqrt(2*E+2j*c*E)))**2))
    #me falta ver si puedo obtener una expresión analítica
    return np.sqrt(2*E)/(2*d)*np.log(np.abs((d**2*eta1*eta2*(d**2*eta1*eta2-4*2*E*d**2-2j*d*(eta1+eta2)*np.sqrt(2*E*d**2)))/(d**4*eta1**2*eta2**2-4*d**2*(eta1**2+eta2**2)*2*E*d**2-4j*d**2*eta1*eta2*(d*(eta1+eta2)-4j*np.sqrt(2*E*d**2))*np.sqrt(2*E*d**2)+16j*(d*(eta1+eta2)-1j*np.sqrt(2*E*d**2))*(2*E*d**2)**(3/2))))

d = 0.511
eta1 = 20.44
eta2 = 30

# Rango de valores de x
E = np.linspace(0, 1750, 1000)  

# Valores de gamma
#c = [15,20,40,60]

# Graficar la función para distintos valores de gamma

plt.figure(figsize=(10, 8))

#for c_i in c:
#    y = R(E, eta1, eta2, d, c)
#    plt.plot(E, y, label=f'$\gamma$={c_i}E')
y = R(E, eta1, eta2, d)
plt.plot(E, y, color='red')  
    
# Read the data from the .txt file
data = np.loadtxt('resonances_double_delta_20.txt', delimiter=',')


# Split the data into x and y
x = data[:, 0]
y = data[:, 1]

# Create the plot
plt.plot(x, y, marker='o', linestyle='', color='b')    


#plt.title('Gráfica tomando la rama principal de $\sqrt{E+i\gamma}$')
plt.xlabel('E', fontsize=18)
plt.ylabel('$D/\pi \; \ln{|\det<S>|}$', fontsize=18)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.tick_params(axis='x', labelsize=14)
plt.tick_params(axis='y', labelsize=14)
plt.grid(color='gray', linestyle='--', linewidth=0.5)
#plt.legend(loc='uper right')
plt.show()