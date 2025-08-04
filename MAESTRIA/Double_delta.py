# -*- coding: utf-8 -*-
"""
Created on Tue Sep 24 11:48:56 2024

@author: Memo
"""

import numpy as np
from scipy.optimize import fsolve
import matplotlib.pyplot as plt  

# Constantes
d = np.float64(0.511)
eta1 = np.float64(20.44)
eta2 = np.float64(30)

# xi como función de X 
def compute_xi(x):
    if np.tan(np.float64(2) * x) == 0:  
        return np.inf    
    x = np.float64(x)
    term1 = -x / (np.tan(np.float64(2) * x))
    term2 = 1/(4*np.abs(np.tan(np.float64(2) * x))) *np.sqrt((d * (eta2 - eta1) * np.tan(np.float64(2) * x)) ** np.float64(2) + (np.float64(4) * x * np.float64(1) / np.cos(np.float64(2) * x)) ** np.float64(2))  
    xi = term1 + term2
    return xi


# Ecuación trascendental
def transcendental_equation(x):
    if np.tan(np.float64(2) * x) == 0: 
        return np.inf    
    x = np.float64(x)
    xi = compute_xi(x)
    
    # Left-hand side 
    lhs = np.exp(-np.float64(4) * xi + d * (eta2 + eta1))
    
    # Right-hand side 
    rhs = (np.float64(1) / (d ** np.float64(4) * eta1**np.float64(2) * eta2**np.float64(2))) * (
        (np.float64(4) * x ** np.float64(2) + (np.float64(2) * xi - d * (eta2 - eta1) / np.float64(2)) ** np.float64(2)) * 
        (np.float64(4) * x ** np.float64(2) + (np.float64(2) * xi - d * (eta1 - eta2) / np.float64(2)) ** np.float64(2))
    )
    
    # Ecuación igualada a cero
    return lhs - rhs

# Aproximaciones iniciales para las primeras 20 soluciones (eta_1=eta_2=30 y d=1) 
#initial_guesses = [np.float64(1.47289), np.float64(2.94735), np.float64(4.42482), np.float64(5.90651), 
#                   np.float64(7.3933), np.float64(8.88576), np.float64(10.38416), np.float64(11.88851), 
#                   np.float64(13.39863), np.float64(14.91422), np.float64(16.43489), np.float64(17.96022), np.float64(19.48977), np.float64(21.02313),
#                   np.float64(22.5599), np.float64(24.09973), np.float64(25.64229), np.float64(27.18728), np.float64(28.73444), 
#                   np.float64(30.28354)]     

# Aproximaciones iniciales para las primeras 9 soluciones (eta_1=20.44, eta_2=7.85 y d=0.511)
initial_guesses = [np.float64(1.35557), np.float64(2.72547), np.float64(4.1194), np.float64(5.54096), 
                   np.float64(6.98909), np.float64(8.46036), np.float64(9.95065), np.float64(11.45612), 
                   np.float64(12.97352), np.float64(14.50029), np.float64(16.03441), np.float64(17.57437),
                   np.float64(19.11897), np.float64(20.66731), np.float64(22.21871), np.float64(23.77261),
                   np.float64(25.32859), np.float64(26.8863), np.float64(28.44547), np.float64(30.00588)] 
          
solutions = []

for guess in initial_guesses:
    sol = np.float64(fsolve(transcendental_equation, guess)[0])  # fsolve nos da la solución de la ecuación trascendental a partir de la aproximación inicial
    if not any(np.isclose(sol, s, atol=1e-12) for s in solutions):  # Evitar duplicados con una tolerancia pequeña
        solutions.append(sol)

# Guardar la parte real e imaginaria de la resonancia
E_values_real = [] 
E_values_imag = []

# Abrir documento
output_file = 'resonances_double_delta_20.txt'
with open(output_file, 'w') as file:
    #file.write("x, y, E, Real(E), Imag(E)\n")  # Encabezado
    
    
    for x_root in solutions:
        # Calcular xi(x) para las raices encontradas
        xi_val = compute_xi(x_root)
        
        # Compute y(x) = xi(x) + d(eta1 + eta2) / 4
        y_val = xi_val - (d * (eta1 + eta2)) / np.float64(4)
        
        # Compute the complex number E = (x + iy)^2 / (2d^2)
        E = ((x_root + 1j * y_val) ** np.float64(2)) / (np.float64(2) * d ** np.float64(2))
        
        # Separar la parte real de la imaginaria tomando en cuenta que queremos Gamma
        real_part_E = E.real
        imag_part_E = E.imag
        
        # Guardar los valores para graficar
        E_values_real.append(real_part_E)
        E_values_imag.append(imag_part_E)
        
        # Escribir los resultados en un documento
        #file.write(f"{x_root:.12f}, {y_val:.12f}, {E}, {real_part_E:.12f}, {imag_part_E:.12f}\n")
        file.write(f"{real_part_E:.12f}, {imag_part_E:.12f}\n")
        

# Graficar Re(E) vs Im(E)
plt.figure(figsize=(8, 6))
plt.plot(E_values_real, E_values_imag, marker='o', linestyle='', markersize=5)
plt.title('poles of the S matrix')
plt.xlabel('E')
plt.ylabel('$\Gamma/2$')
plt.grid(True)
plt.savefig('plot_Re_vs_Im_E.png')  
plt.show()  


