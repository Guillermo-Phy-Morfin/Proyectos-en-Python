# -*- coding: utf-8 -*-
"""
Created on Wed Sep 11 19:10:04 2024

@author: Memo
"""

import numpy as np
from scipy.optimize import fsolve
import matplotlib.pyplot as plt

# Define the constants
a = np.float64(20.44)  # Ensure double precision
m = np.float64(0.511)  # Double precision for the mass
output_file = 'complex_numbers_double_precision.txt'

# Define the transcendental equation as a function
def f(x):
    if np.tan(np.float64(2) * x) == 0:  # Avoid division by zero
        return np.inf
    left_side = np.exp(-np.float64(4) * (x / np.tan(np.float64(2) * x) + a / np.float64(2)))
    right_side = (a ** np.float64(2)) / (
        np.float64(4) * x ** np.float64(2) + (-np.float64(2) * (x / np.tan(np.float64(2) * x) + a / np.float64(2)) + a) ** np.float64(2)
    )
    return left_side - right_side

# Function to calculate y = -x/tan(2x) - a/2 with double precision
def compute_y(x):
    return -x / np.tan(np.float64(2) * x) - a / np.float64(2)

# Provide your good guesses for the first 30 roots (double precision)
good_guesses = np.array([np.float64(1.49799), np.float64(2.99863), np.float64(4.50407), np.float64(6.01564), np.float64(7.53389), np.float64(9.05871), np.float64(10.5896), np.float64(12.12589), np.float64(13.66685), np.float64(15.21178), np.float64(16.76009), np.float64(18.31123), np.float64(19.86477), np.float64(21.42034), np.float64(22.97763), np.float64(24.53638), np.float64(26.09639), np.float64(27.65748), np.float64(29.21951), np.float64(30.78235), np.float64(32.3459), np.float64(33.91008), np.float64(35.4748), np.float64(37.04001), np.float64(38.60565), np.float64(40.17167), np.float64(41.73804), np.float64(43.30473), np.float64(44.87169), np.float64(46.4389), np.float64(48.00634), np.float64(49.57399), np.float64(51.14183), np.float64(52.70984), np.float64(54.27802), np.float64(55.84633), np.float64(57.41479), np.float64(58.98336), np.float64(60.55205), np.float64(62.12085)], dtype=np.float64)

# List to store solutions and E values
solutions = []
E_values_real = []
E_values_imag = []

# Open a file to store the complex numbers
with open(output_file, 'w') as file:

    # Loop over your 30 guesses
    for guess in good_guesses:
        try:
            # Use fsolve to find the root starting from the guess
            x_root = np.float64(fsolve(f, guess)[0])  # Convert result to double precision
            
            # Ensure the solution is valid and positive
            if not any(np.isclose(x_root, s, atol=1e-12) for s in solutions) and x_root > np.float64(0):
                # Compute y for the current x_root
                y_val = compute_y(x_root)
                
                # Compute the complex number E = (x + iy)^2 / (2 * m^2) with double precision
                E = ((x_root + 1j * y_val)**np.float64(2)) / (np.float64(2) * m**np.float64(2))
                
                # Extract real and imaginary parts of E
                real_part_E = E.real
                imag_part_E = E.imag
                
                # Store the solution and real/imaginary parts of E
                #solutions.append(x_root)
                E_values_real.append(real_part_E)
                E_values_imag.append(imag_part_E)
                
                # Write the result to the file
                #file.write(f"{x_root:.12f}, {y_val:.12f}, {E}, {real_part_E:.12f}, {imag_part_E:.12f}\n")
                file.write(f"{real_part_E:.12f}, {imag_part_E:.12f}\n")
        
        except:
            pass  # Handle exceptions silently if fsolve fails for a particular guess

# Plot Real(E) vs Imag(E)
plt.figure(figsize=(8, 6))
plt.plot(E_values_real, E_values_imag, marker='o', linestyle='', markersize=5)
plt.title('First 30 poles of S matrix')
plt.xlabel('E')
plt.ylabel('$-\Gamma/2$')
plt.grid(True)
#plt.savefig('plot_Re_vs_Im_E.png')  # Save the plot as an image file
plt.show()  # Display the plot
