# -*- coding: utf-8 -*-
"""
Created on Sun Apr 24 01:16:38 2022

@author: Memo
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from mpl_toolkits.axes_grid1 import make_axes_locatable


def solver(I, V, f, c, Lx, Ly, Nx, Ny, dt, T):
    x = np.linspace(0, Lx, Nx+1)  # Puntos de malla en x
    y = np.linspace(0, Ly, Ny+1)  # Puntos de malla en y
    xv = x[:,np.newaxis]          # Anadimos otra dimension a los vectores
    yv = y[np.newaxis,:]
    Nt = int(round(T/float(dt)))
    t = np.linspace(0, Nt*dt, Nt+1)    # puntos de malla en tiempo
    # calculamos dt, dx, dy.
    dx = x[1] - x[0]
    dy = y[1] - y[0]
    dt = t[1] - t[0]
    Cx2 = (c*dt/dx)**2;  Cy2 = (c*dt/dy)**2
    dt2 = dt**2
    
    if f is None or f == 0:
        f = lambda x, y, t: np.zeros((x.shape[0], y.shape[1]))
    if V is None or V == 0:
        V = lambda x, y: np.zeros((x.shape[0], y.shape[1]))
    
    # Preasignamos espacio    
    u     = np.zeros((Nx+1,Ny+1))    # Solucion
    u_n   = np.zeros((Nx+1,Ny+1))    # Solucion en t-dt
    u_nm1 = np.zeros((Nx+1,Ny+1))    # Solucion en t-2*dt
    f_a   = np.zeros((Nx+1,Ny+1))    # Forzamiento
    sol   = np.zeros((Nx+1,Ny+1,Nt)) # Arreglo 3D para almacenar u
    
    It = list(range(0, t.shape[0]))
    
    # Condiciones iniciales
    u_n[:,:] = I(xv, yv)
    # primer paso de tiempo
    n = 0
    f_a[:,:] = f(xv, yv, t[n])  # Forzamiento
    V_a = V(xv, yv) 
    u = esquema(u, u_n, u_nm1, f_a,Cx2, Cy2, dt2, V=V_a, paso1=True)
    # reescribimos las matrices para el siguiente paso
    u_nm1, u_n, u = u_n, u, u_nm1
    # Resolvemos para los siguientes pasos de tiempo
    for n in It[1:-1]:
        f_a[:,:] = f(xv, yv, t[n])
        u = esquema(u, u_n, u_nm1, f_a, Cx2, Cy2, dt2)
        sol[:,:,n] = u
        u_nm1, u_n, u = u_n, u, u_nm1        
    return x, y, t, sol

def esquema(u, u_n, u_nm1, f_a, Cx2, Cy2, dt2, V=None, paso1=False):
    if paso1:
        dt = np.sqrt(dt2)
        Cx2 = 0.5*Cx2;  Cy2 = 0.5*Cy2; dt2 = 0.5*dt2
        D1 = 1;  D2 = 0
    else:
        D1 = 2;  D2 = 1
    u_xx = u_n[:-2,1:-1] - 2*u_n[1:-1,1:-1] + u_n[2:,1:-1]
    u_yy = u_n[1:-1,:-2] - 2*u_n[1:-1,1:-1] + u_n[1:-1,2:]
    u[1:-1,1:-1] = D1*u_n[1:-1,1:-1] - D2*u_nm1[1:-1,1:-1] + \
                   Cx2*u_xx + Cy2*u_yy + dt2*f_a[1:-1,1:-1]
    if paso1:
        u[1:-1,1:-1] += dt*V[1:-1, 1:-1]
    # Condiciones de frontera u=0
    j = 0 # primer vector
    u[:,j] = 0
    j = u.shape[1]-1 # ultimo 
    u[:,j] = 0
    i = 0
    u[i,:] = 0
    i = u.shape[0]-1
    u[i,:] = 0
    #Barrera de interacción
    u[0:80,40:50]=0
    return u

Lx = 20
Ly = 20
c = 1.0
Nx = 70
Ny = 70
T = 40
dt = 0.1
def I(x, y):
    return np.exp(-0.5*(x-(Lx/2))**2 - 0.5*(y)**2)
x, y, t, sol = solver(I, None, None, c, Lx, Ly, Nx, Ny, dt, T)
m,n,t = sol.shape
X,Y = np.meshgrid(x,y)
#Barrera de interacción
sol[0:80,40:50,:]=np.nan
fig1 = plt.figure(1)

ax = fig1.add_subplot(111)
ax.spines['top'].set_color('none')
ax.spines['bottom'].set_color('none')
ax.spines['left'].set_color('none')
ax.spines['right'].set_color('none')
ax.tick_params(labelcolor='w', top=False, bottom=False, left=False, right=False)
ax.set_xlabel('cm')
ax.set_ylabel('cm')

ax1 = fig1.add_subplot(221) 
ax1.set_title('Grafica para t=30 s')
ax2 = fig1.add_subplot(222)
ax2.set_title('Grafica para t=80 s')
ax3 = fig1.add_subplot(223)
ax3.set_title('Grafica para t=150 s')
ax4 = fig1.add_subplot(224)
ax4.set_title('Grafica para t=399 s')
uno=ax1.pcolormesh(X, Y, sol[:,:,30], shading='gouraud', cmap= 'YlGnBu')
dos=ax2.pcolormesh(X, Y, sol[:,:,80], shading='gouraud', cmap= 'YlGnBu')
tres=ax3.pcolormesh(X, Y, sol[:,:,150], shading='gouraud', cmap= 'YlGnBu')
cuatro=ax4.pcolormesh(X, Y, sol[:,:,399], shading='gouraud', cmap= 'YlGnBu')

divider = make_axes_locatable(ax1)
cax = divider.append_axes('right', size='5%', pad=0.05)
fig1.colorbar(uno, cax=cax, orientation='vertical', label='cm')

divider = make_axes_locatable(ax2)
cax = divider.append_axes('right', size='5%', pad=0.05)
fig1.colorbar(dos, cax=cax, orientation='vertical', label='cm')

divider = make_axes_locatable(ax3)
cax = divider.append_axes('right', size='5%', pad=0.05)
fig1.colorbar(tres, cax=cax, orientation='vertical', label='cm')

divider = make_axes_locatable(ax4)
cax = divider.append_axes('right', size='5%', pad=0.05)
fig1.colorbar(cuatro, cax=cax, orientation='vertical', label='cm')


plt.tight_layout()

fig = plt.figure(2)
plt.xlabel('cm')
plt.ylabel('cm')
ax = fig.add_subplot(111)
plts=[]
for i in range(t):
    pcol = ax.pcolormesh(X,Y, sol[:,:,i], cmap= 'YlGnBu', shading='gouraud')
    plts.append([pcol])
ani = animation.ArtistAnimation(fig, plts, interval = 50, blit= True) 
cbar = plt.colorbar(pcol)
cbar.set_label('cm') 
plt.show()
ani.save('C:/Users/willi/OneDrive/Documents/Python Scripts/Simulacción de procesos físicos/animation.gif', writer='imagemagick', fps=90)

