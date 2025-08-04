# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 23:38:42 2020

@author: Memo
"""

#Forma implicita respectiva
#ejecutar por separado cada uno
from sympy import *
from sympy.plotting import plot_parametric
import numpy as np
import matplotlib.pyplot as plt
import math

#graph 1
def f(x,y): return -(-1 + 50*x**2 - 400*x**4 + 1120*x**6 - 1280*x**8 + 512*x**10)-(1 - 8*y**2 + 8*y**4) 
# vectores para x y y 
x=np.linspace(-1,1,500) 
y=np.linspace(-1,1,500) 
X, Y = np.meshgrid(x, y)                
plt.contour(X, Y, f(X, Y),[0],colors='b')

#graph 2
def f(x,y): return (x*(4*x**2-3))+(2*y**2-1)
# vectores para x y y 
x=np.linspace(-1,1,500) 
y=np.linspace(-1,1,500) 
X, Y = np.meshgrid(x, y)                
plt.contour(X, Y, f(X, Y),[0],colors='b')

#graph 3
def f(x,y): return (2*x**2-1)**2+(y*(-7 + 56*y**2 - 112*y**4 + 64*y**6))**2 + 2*(2*x**2-1)*(y*(-7 + 56*y**2 - 112*y**4 + 64*y**6))*(np.sin(7*math.pi/4)) - (np.cos(7*math.pi/4))**2
# vectores para x y y 
x=np.linspace(-1,1,500) 
y=np.linspace(-1,1,500) 
X, Y = np.meshgrid(x, y)                
plt.contour(X, Y, f(X, Y),[0],colors='b')

#graph 4
def f(x,y): return (x*(5 - 20*x**2 + 16*x**4))**2 + (y*(-15 + 560*y**2 - 6048*y**4 + 28800*y**6 - 70400*y**8 + 92160*y**10 - 61440*y**12 + 16384*y**14))**2 - 1
# vectores para x y y 
x=np.linspace(-1,1,500) 
y=np.linspace(-1,1,500) 
X, Y = np.meshgrid(x, y)                
plt.contour(X, Y, f(X, Y),[0],colors='b')
