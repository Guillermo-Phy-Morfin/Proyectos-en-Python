# -*- coding: utf-8 -*-
"""
Created on Tue Oct 29 20:08:47 2024

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt

# Define the constants
eta = 20.44  
a = 0.511

# Define the complex function in terms of x and y (with z = x - iy/2)
def func(x, y):
    z = x - 1j * y / 2  # z = x - i(y/2)
    return np.exp(-2j*a*np.sqrt(2*z)) * \
           (1 - 1j * 1/np.tan(a*np.sqrt(2*z)) - 1j * eta / (a * np.sqrt(2*z))) / \
           (1 + 1j * 1/np.tan(a*np.sqrt(2*z)) + 1j * eta / (a * np.sqrt(2*z)))
           
          
def func1(x, y):
    z = x - 1j * y / 2  # z = x - i(y/2)
    return (2*a*np.sqrt(z)-1j*eta+1j*eta*np.exp(-2j*a*np.sqrt(2*z)))/ \
           (-2*a*np.sqrt(z)-1j*eta+1j*eta*np.exp(2j*a*np.sqrt(2*z)))           
           


# Create the grid of x and y values
n = 2000j  # Resolution of the grid
x_vals, y_vals = np.mgrid[-0.1:120:n, -0.1:3.5:n]  # Grid for x and y

# Compute the function values and magnitude
res = func1(x_vals, y_vals)
mag = np.absolute(res)

# Normalize brightness
brightness = mag / (mag + 1)

# Create the plot
fig, ax = plt.subplots()

# Display the image with correct orientation
img = ax.imshow(brightness.T, cmap="gray", extent=[-0.1, 120, -3.5, 0.1])

# Add a colorbar
#cbar = fig.colorbar(img, label="brightness")

# Set axis labels
ax.set_xlabel('Re(x)')
ax.set_ylabel('Im(y/2)')

# Show the plot
plt.gca().set_aspect('auto') 
plt.show()
