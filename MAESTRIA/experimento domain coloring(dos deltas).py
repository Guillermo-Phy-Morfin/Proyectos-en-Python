# -*- coding: utf-8 -*-
"""
Created on Tue Oct 29 18:24:07 2024

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt

# Define the constants
eta = 20.44  
a = 0.511

func = lambda z: np.exp(-2j*a*np.sqrt(2*z))*(1-1j*1/np.tan(a*np.sqrt(2*z))-1j*eta/(a*np.sqrt(2*z)))/(1+1j*1/np.tan(a*np.sqrt(2*z))+1j*eta/(a*np.sqrt(2*z)))
func2 = lambda z: (2*a*np.sqrt(2*z)-1j*eta+1j*eta*np.exp(-2j*a*np.sqrt(2*z)))/(-2*a*np.sqrt(2*z)-1j*eta+1j*eta*np.exp(2j*a*np.sqrt(2*z)))
func3 = lambda z: (-2*a*np.sqrt(2*z)-1j*eta+1j*eta*np.exp(2j*a*np.sqrt(2*z)))

n = 2000j
re_w, im_w = np.mgrid[-0.01:7500:n, -250:0.01:n]
w = re_w + 1j * im_w
res = func2(w)
mag = np.absolute(res)
brightness = mag / (mag + 1)

fig, ax = plt.subplots()
img = ax.imshow(brightness.T, cmap="gray", origin='lower', extent=[-0.01, 7500, -250, 0])

# Read the data from the .txt file
data = np.loadtxt('complex_numbers_double_precision.txt', delimiter=',')
# Split the data into x and y
x = data[:, 0]
y = data[:, 1]

# Create the plot
plt.plot(x, y, marker='o', linestyle='', color='b') 
#cbar = fig.colorbar(img, label="brightness")
plt.gca().set_aspect('auto') 
plt.show()