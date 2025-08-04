# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 21:10:27 2020

@author: Memo
"""


from sympy import *
from sympy.plotting import plot_parametric
import math
import numpy as np



t,n,m,h,k = symbols('t n m h k')

x = cos(4*t)
y = sin(10*t+math.pi/4)
plot_parametric(x, y, (t, 0, 2*math.pi))

X = cos(2*n)
Y = sin(3*n)
p_1=plot_parametric(X, Y, (n, 0, 2*math.pi))

I = cos(7*m)
J = sin(2*m+math.pi/4)
plot_parametric(I, J, (m, 0, 2*math.pi))

A = cos(-15*h+math.pi/2)
B = sin(5*h+math.pi/6)
plot_parametric(A, B, (h, 0, 2*math.pi))


Q = cos(2*k)
P = sin(15*k+5*math.pi/4)
plot_parametric(Q, P, (k, 0, 2*math.pi))




