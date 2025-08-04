# -*- coding: utf-8 -*-
"""
Created on Wed Nov 20 19:02:33 2024

@author: Memo
"""

import sympy as sp
from scipy.stats import truncnorm
import numpy as np
import matplotlib.pyplot as plt
import time

start_time = time.time()

# Truncated normal distribution sampling for positive values
def truncated_normal(mean, std_dev, lower_bound, upper_bound, size=1):
    a, b = (lower_bound - mean) / std_dev, (upper_bound - mean) / std_dev
    return truncnorm.rvs(a, b, loc=mean, scale=std_dev, size=size)

# Function to generate D matrix
def D(k, d_j):
    return sp.Matrix([
        [sp.exp(1j * k * d_j), 0],
        [0, sp.exp(-1j * k * d_j)]
    ])

# Function to generate M matrix
def M(k, eta_j):
    return (1 / (2j * k)) * sp.Matrix([
        [2j * k + eta_j, eta_j],
        [-eta_j, 2j * k - eta_j]
    ])


# Function to compute M_{1,2,...,n}
def compute_M(k, d_vals, eta_vals):
    n = len(d_vals)
    a_n = sum(d_vals)
    result = D(k, a_n).inv()  
    
    for j in range(n - 1, -1, -1):
        result = result * M(k, eta_vals[j]) * D(k, d_vals[j])
    
    return result

# Define parameters
n = 5  # Number of deltas
np.random.seed(42)  # For reproducibility


# Generate random positive values for d_j and eta_j from uniform distributions
#d_vals = np.random.uniform(low=0.15, high=0.50, size=n)  # d_j > 0
#eta_vals = np.random.uniform(low=20.10, high=25.00, size=n)  # eta_j > 0

# Generate random positive values for d_j and eta_j from normal truncated distributions
d_vals = truncated_normal(0.33, 0.1, lower_bound=0, upper_bound=np.inf, size=n) # d_j > 0
eta_vals = truncated_normal(22.11, 1.5, lower_bound=0, upper_bound=np.inf, size=n) # eta_j > 0



# Generate a grid for w (numerical evaluation)
m = 700j #para una buena resolución 2000j
re_w, im_w = np.mgrid[-0.01:3000:m, -200:0.01:m]
w = re_w + 1j * im_w

# Calculate k using NumPy
k = np.sqrt(2 * w)

# Compute the symbolic result matrix for an example value of k
# Use symbolic operations for a specific k value
k_sym = sp.symbols('k')
result_matrix = compute_M(k_sym, d_vals, eta_vals)
result_func = sp.lambdify(k_sym, result_matrix, 'numpy')

# Evaluate result_matrix numerically
result_numeric = result_func(k)

# Extract the components of the transfer matrix of the whole system and compute transmision amplitud and detS

#M12 = result_numeric[0, 1]
#M21 = result_numeric[1, 0]
M22 = result_numeric[1, 1]

#detS = -(M12 * M21 + 1) / (M22 ** 2)
t = 1 / M22

# Compute magnitude and brightness
mag = np.abs(t)
brightness = mag / (mag + 1)

# Plot the results
fig, ax = plt.subplots()
img = ax.imshow(brightness.T, cmap="gray", origin='lower', extent=[-0.01, 3000, -200, 0])

plt.gca().set_aspect('auto') 
plt.xlabel('E', fontsize=18)
plt.ylabel('$|t(z)| / (|t(z)|+1)$', fontsize=18)
plt.tick_params(axis='x', labelsize=14)
plt.tick_params(axis='y', labelsize=14)
plt.show()
print("--- %s seconds ---" % round(time.time() - start_time, 2))
