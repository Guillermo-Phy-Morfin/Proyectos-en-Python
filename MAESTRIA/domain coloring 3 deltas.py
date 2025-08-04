# -*- coding: utf-8 -*-
"""
Created on Wed Oct 30 22:47:59 2024

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt

def Im_avg(E, eta1, eta2, eta3, d1, d2, d3, c):
    gamma = c*E**(3/4)
    Delta = (2j*np.sqrt(2*E+2j*gamma)-eta3)*(2j*np.sqrt(2*E+2j*gamma)-eta2)*(2j*np.sqrt(2*E+2j*gamma)-eta1)- \
        eta3*eta1*(2j*np.sqrt(2*E+2j*gamma)+eta2)*np.exp(2j*(d3+d2)*np.sqrt(2*E+2j*gamma))- \
        eta3*eta2*(2j*np.sqrt(2*E+2j*gamma)-eta1)*np.exp(2j*d3*np.sqrt(2*E+2j*gamma))- \
        eta2*eta1*(2j*np.sqrt(2*E+2j*gamma)-eta3)*np.exp(2j*d2*np.sqrt(2*E+2j*gamma))
        
    r = eta1*(2j*np.sqrt(2*E+2j*gamma)+eta2)*(2j*np.sqrt(2*E+2j*gamma)+eta3)*np.exp(-2j*d1*np.sqrt(2*E+2j*gamma))+\
        eta2*(2j*np.sqrt(2*E+2j*gamma)-eta1)*(2j*np.sqrt(2*E+2j*gamma)+eta3)*np.exp(-2j*(d2+d1)*np.sqrt(2*E+2j*gamma))+\
        eta3*(2j*np.sqrt(2*E+2j*gamma)-eta1)*(2j*np.sqrt(2*E+2j*gamma)-eta2)*np.exp(-2j*(d3+d2+d1)*np.sqrt(2*E+2j*gamma))-\
        eta1*eta2*eta3*np.exp(-2j*(d3+d2)*np.sqrt(2*E+2j*gamma))
    
    r_prime = -eta1*(2j*np.sqrt(2*E+2j*gamma)-eta2)*(2j*np.sqrt(2*E+2j*gamma)-eta3)*np.exp(2j*d1*np.sqrt(2*E+2j*gamma))-\
              eta2*(2j*np.sqrt(2*E+2j*gamma)+eta1)*(2j*np.sqrt(2*E+2j*gamma)-eta3)*np.exp(2j*(d2+d1)*np.sqrt(2*E+2j*gamma))-\
              eta3*(2j*np.sqrt(2*E+2j*gamma)+eta1)*(2j*np.sqrt(2*E+2j*gamma)+eta2)*np.exp(2j*(d3+d2+d1)*np.sqrt(2*E+2j*gamma))+\
              eta1*eta2*eta3*np.exp(2j*(d3+d2)*np.sqrt(2*E+2j*gamma))
    
    
    t = (2j*np.exp(-2j*d2*np.sqrt(2*E+2j*gamma)))/Delta
    
    return -np.sqrt(2*E)/(2*(d3+d2))*np.log( np.abs( r*r_prime/Delta**2-t**2 ) )

# Define the constants
eta1 = 22.44
eta2 = 20.13
eta3 = 23.81  
d2 = 0.211
d3 = 0.478
d1 = 0.338

# Rango de valores de la energía
E = np.linspace(0.0001, 5900, 1000)  

# Valores de gamma pequeña en comparación con la energía
c = [0.7,0.9,1,1.125]

#amplitud de transmisión
func = lambda z: (2j*np.sqrt(2*z))**3/((2j*np.sqrt(2*z)-eta3)*(2j*np.sqrt(2*z)-eta2)*(2j*np.sqrt(2*z)-eta1)-eta3*eta1*(2j*np.sqrt(2*z)+eta2)*np.exp(2j*np.sqrt(2*z)*(d3+d2))-\
    eta3*eta2*(2j*np.sqrt(2*z)-eta1)*np.exp(2j*np.sqrt(2*z)*d3)-eta2*eta1*(2j*np.sqrt(2*z)-eta3)*np.exp(2j*np.sqrt(2*z)*d3))
#amplitud de reflección
func2 = lambda z: (eta1*(2j*np.sqrt(2*z)+eta2)*(2j*np.sqrt(2*z)+eta3)*np.exp(-2j*d1*np.sqrt(2*z))+\
    eta2*(2j*np.sqrt(2*z)-eta1)*(2j*np.sqrt(2*z)+eta3)*np.exp(-2j*(d2+d1)*np.sqrt(2*z))+\
    eta3*(2j*np.sqrt(2*z)-eta1)*(2j*np.sqrt(2*z)-eta2)*np.exp(-2j*(d3+d2+d1)*np.sqrt(2*z))-\
    eta1*eta2*eta3*np.exp(-2j*(d3+d2)*np.sqrt(2*z)))/\
    ((2j*np.sqrt(2*z)-eta3)*(2j*np.sqrt(2*z)-eta2)*(2j*np.sqrt(2*z)-eta1)-eta3*eta1*(2j*np.sqrt(2*z)+eta2)*np.exp(2j*np.sqrt(2*z)*(d3+d2))-\
    eta3*eta2*(2j*np.sqrt(2*z)-eta1)*np.exp(2j*np.sqrt(2*z)*d3)-eta2*eta1*(2j*np.sqrt(2*z)-eta3)*np.exp(2j*np.sqrt(2*z)*d3))

n = 2000j
re_w, im_w = np.mgrid[-0.01:6000:n, -400:0.01:n]
w = re_w + 1j * im_w
res = func(w)
mag = np.absolute(res)
brightness = mag / (mag + 1)

fig, ax = plt.subplots()
img = ax.imshow(brightness.T, cmap="gray", origin='lower', extent=[-0.01, 6000, -400, 0])


for c_i in c:
    y = Im_avg(E, eta1, eta2, eta3, d1, d2, d3, c_i)
    plt.plot(E, y, label=rf'$\gamma={c_i} \, E^{{3/4}}$')
    
plt.gca().set_aspect('auto') 
plt.xlabel('E', fontsize=18)
plt.ylabel('$|t(z)| / (|t(z)|+1)$', fontsize=18)
plt.tick_params(axis='x', labelsize=14)
plt.tick_params(axis='y', labelsize=14)
plt.legend(loc='lower left', fontsize=18)
plt.show()