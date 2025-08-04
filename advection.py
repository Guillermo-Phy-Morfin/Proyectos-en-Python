# -*- coding: utf-8 -*-
"""
Created on Mon May 23 23:40:01 2022

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def solver(I, U0, v, L, dt, C, T,esquema, cf_periodicas=True):
    """
    esquema : String,
        FE: Esquema forwad Euler
        LF: Esquema Leap Frog
        UP: Esquema Upwind
        LW: Esquema Lax-Wendroff
        
    cf_periodicas : Bolean, opcional
        True: condiciones de frontera periódicas
        False: Fronteras abiertas
    """
    Nt = int(round(T/float(dt)))
    t = np.linspace(0, Nt*dt, Nt+1)   # puntos de malla en tiempo
    dx = v*dt/C
    Nx = int(round(L/dx))
    x = np.linspace(0, L, Nx+1)       # puntos de malla en espacio
    
    dx = x[1] - x[0]
    dt = t[1] - t[0]
    C = v*dt/dx
    # algo de información para checar el valor de C
    print('dt=%g, dx=%g, Nx=%d, C=%g' %(dt, dx, Nx, C))

    u   = np.zeros(Nx+1)
    u_n = np.zeros(Nx+1)
    u_nm1 = np.zeros(Nx+1)
    sol = np.zeros((Nt+1,Nx+1))

    # Condiciones iniciales u(x,0) = I(x)
    for i in range(0, Nx+1):
        u_n[i] = I(x[i])

    # Imponemos condiciones de frontera
    u[0] = U0

    for n in range(0, Nt):
        if esquema == 'FE': # Esquema Forwad Euler
            if cf_periodicas:
                i = 0
                u[i] = u_n[i] - 0.5*C*(u_n[i+1] - u_n[Nx])
                u[Nx] = u[0]
                #u[i] = u_n[i] - 0.5*C*(u_n[1] - u_n[Nx])
            for i in range(1, Nx):
                u[i] = u_n[i] - 0.5*C*(u_n[i+1] - u_n[i-1])
        elif esquema == 'LF': # Esquema Leap Frog
            if n == 0:
                # Usamos upwind para la primera iteración
                if cf_periodicas:
                    i = 0
                    #u[i] = u_n[i] - C*(u_n[i] - u_n[Nx-1])
                    u_n[i] = u_n[Nx]
                for i in range(1, Nx+1):
                    u[i] = u_n[i] - C*(u_n[i] - u_n[i-1])
            else: # para los siguientes pasos de tiempo
                if cf_periodicas:
                    i = 0
                    u[i] = u_nm1[i] - C*(u_n[i+1] - u_n[Nx-1])
                    #u_n[i] = u_n[Nx]
                for i in range(1, Nx):
                    u[i] = u_nm1[i] - C*(u_n[i+1] - u_n[i-1])
                if cf_periodicas:
                    u[Nx] = u[0]
        elif esquema == 'UP': # Esquema Upwind
            if cf_periodicas:
                u_n[0] = u_n[Nx]
            for i in range(1, Nx+1):
                u[i] = u_n[i] - C*(u_n[i] - u_n[i-1])
        elif esquema == 'LW': # Esquema Lax-Wendroff
            if cf_periodicas:
                i = 0
                u[i] = u_n[i] - 0.5*C*(u_n[i+1] - u_n[Nx-1]) + \
                       0.5*C*(u_n[i+1] - 2*u_n[i] + u_n[Nx-1])
                #u_n[i] = u_n[Nx]
            for i in range(1, Nx):
                u[i] = u_n[i] - 0.5*C*(u_n[i+1] - u_n[i-1]) + \
                       0.5*C*(u_n[i+1] - 2*u_n[i] + u_n[i-1])
            if cf_periodicas:
                u[Nx] = u[0]
        else:
            raise ValueError('Esquema ="%s" no implemantado' % esquema)

        if not cf_periodicas:
            # imponemos condiciones de frontera
            u[0] = U0

        # Cambiamos las variables antes del siguiente paso de tiempo
        u_nm1, u_n, u = u_n, u, u_nm1
        sol[n] = u
    return u, x, t, sol

L = 1
v = 1
U_0 = 10
C= 0.7
T = 4
dt = 0.01
A = 1
def I(x):
    return A*np.cos(5*np.pi/L*(x-L/10)) if x<L/5 else 0
u, x, t, sol = solver(I, U_0, v, L, dt, C, T, esquema='LW')
m,n= sol.shape



X, Time = np. meshgrid(x, t)


fig1 = plt.figure(1)

ax1 = fig1.add_subplot(221)
ax2 = fig1.add_subplot(222)
ax3 = fig1.add_subplot(223)
ax4 = fig1.add_subplot(224)
ax1.plot(x, sol[1,:])
ax1.set_title('Tiempo = %.3fs' %t[1])
ax1.set_ylim(-0.1,1.1)
ax2.plot(x, sol[round(m/3.2),:])
ax2.set_title('Tiempo = %.3fs' %t[round(m/3.2)])
ax2.set_ylim(-0.1,1.1)
ax3.plot(x, sol[round(m/1.5),:])
ax3.set_title('Tiempo = %.3fs' %t[round(m/1.5)])
ax3.set_ylim(-0.1,1.1)
ax4.plot(x, sol[m-2,:])
ax4.set_title('Tiempo = %.3fs' %t[m-2])
ax4.set_ylim(-0.1,1.1)
plt.tight_layout()

fig2 = plt.figure (2)
ax = fig2.add_subplot (111)
ctr = ax.contourf(X, Time *dt , sol , 30 , cmap ='viridis')
ax. set_ylabel ('Tiempo [s]')
ax. set_xlabel ('Longitud [m]')
clb = plt . colorbar ( ctr )
clb .ax. set_title ('$u$ ')
plt . tight_layout ()


fig3 = plt.figure(3)
plts=[]
for i in range(m):
    p, = plt.plot(x, sol[i,:], 'k')
    plts.append([p])
ani = animation.ArtistAnimation(fig3, plts, interval = 50, blit= True)  
plt.show()