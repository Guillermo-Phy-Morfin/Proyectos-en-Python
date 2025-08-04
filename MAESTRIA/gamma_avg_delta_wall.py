# -*- coding: utf-8 -*-
"""
Created on Wed Jul  3 22:11:59 2024

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt


# Definir la función para el logaritmo del promedio de R
def R(E, eta):
    #return np.sqrt(2*E)/(2*a)*np.log(np.abs((2*a*np.sqrt(2*E+2j*c*E**(3/4))-1j*eta+1j*eta*np.exp(-2j*a*np.sqrt(2*E+2j*c*E**(3/4))))/(-(2*a*np.sqrt(2*E+2j*c*E**(3/4))+1j*eta)*np.exp(-2j*a*np.sqrt(2*E+2j*c*E**(3/4)))+1j*eta)))
    #return -np.sqrt(2*E)/(2*a)*np.log(np.abs((2*a*np.sqrt(2*E+2j*c*np.sqrt(E))-1j*eta+1j*eta*np.exp(-2j*a*np.sqrt(2*E+2j*c*np.sqrt(E))))/(-(2*a*np.sqrt(2*E+2j*c*np.sqrt(E))+1j*eta)*np.exp(-2j*a*np.sqrt(2*E+2j*c*np.sqrt(E)))+1j*eta)))
    return np.sqrt(2*E)/(2*a)*np.log(np.abs(eta/(2j*np.sqrt(2*a**2*E)-eta)))

alph = 20     
a = 0.511
eta = 2*a*alph


# Rango de valores de x
E = np.linspace(-10, 7500, 1000)  

# Valores de gamma pequeña en comparación con la energía
#c = [0.7,0.9,1]

# Valores de gamma grande en comparacion con la raiz de la energía
#c = [7,9,9.5,10,11]

# Graficar la función para distintos valores de gamma

#plt.figure(figsize=(10, 8))

#for c_i in c:
#    y = R(E, eta, c_i)
#    plt.plot(E, y, label='$\gamma=$' f'{c_i}' '$E^{3/4}$')

plt.plot(E,R(E, eta), color='red')
    
    
# Read the data from the .txt file
data = np.loadtxt('complex_numbers_double_precision.txt', delimiter=',')

# Split the data into x and y
x = data[:, 0]
y = data[:, 1]

# Create the plot
plt.plot(x, y, marker='o', linestyle='', color='b')    

#plt.title('Gráfica tomando la rama principal de $\sqrt{E+i\gamma}$', fontsize=18)
plt.xlabel('E', fontsize=18)
plt.ylabel('$D/\pi \; \ln{|<R>|}$', fontsize=18)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.tick_params(axis='x', labelsize=14)
plt.tick_params(axis='y', labelsize=14)
plt.grid(color='gray', linestyle='--', linewidth=0.5)
#plt.legend(loc='upper right', fontsize=18)
plt.show()
