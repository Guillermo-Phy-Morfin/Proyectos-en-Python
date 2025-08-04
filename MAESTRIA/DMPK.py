# -*- coding: utf-8 -*-
"""
Created on Tue May 20 09:26:34 2025

@author: Memo
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve

# Dominio de lambda
lam_min, lam_max = 0.0, 5.0
N = 300
lam = np.linspace(lam_min, lam_max, N)
dlam = lam[1] - lam[0]

# Tiempo
dt = 0.005
steps = 300

# Condición inicial: delta de Dirac aproximada como Gauss estrecha en lambda = 0
sigma = 0.03
p = np.exp(-lam**2 / (2 * sigma**2))
p /= np.sum(p) * dlam  # normalización

# Coeficiente de difusión
D = lam * (1 + lam)

# Construcción de la matriz implícita A
main = np.zeros(N)
lower = np.zeros(N - 1)
upper = np.zeros(N - 1)

for i in range(1, N - 1):
    Dl = (D[i] + D[i - 1]) / 2
    Dr = (D[i] + D[i + 1]) / 2
    main[i] = 1 + dt / dlam**2 * (Dl + Dr)
    lower[i - 1] = -dt * Dl / dlam**2
    upper[i] = -dt * Dr / dlam**2

# Condición de Neumann en lambda = 0 (p[1] = p[0])
main[0] = 1.0
upper[0] = -1.0  # p[0] - p[1] = 0 → p[1] = p[0]

# Condición de Dirichlet en lambda = lambda_max (p[-1] = 0)
main[-1] = 1.0  # p[-1] = 0
# lower[-1] ya es 0

A = diags([lower, main, upper], offsets=[-1, 0, 1], format="csc")

# Configuración de la animación
fig, ax = plt.subplots()
line, = ax.plot(lam, p, lw=2)
ax.set_ylim(0, np.max(p)*1.2)
ax.set_xlabel(r'$\lambda$')
ax.set_ylabel(r'$p_s(\lambda)$')
ax.set_title('Evolución de $p_s(\lambda)$ con condiciones mixtas')

def animate(i):
    global p
    rhs = p.copy()
    rhs[0] = 0.0      # Neumann: p[1] - p[0] = 0
    rhs[-1] = 0.0     # Dirichlet: p[-1] = 0
    p_new = spsolve(A, rhs)
    p[:] = p_new
    line.set_ydata(p)
    ax.set_title(f"Evolución de $p_s(\\lambda)$, paso s = {i * dt:.3f}")
    return line,

ani = animation.FuncAnimation(fig, animate, frames=steps, interval=50, blit=True)
plt.show()

