# -*- coding: utf-8 -*-
"""
Created on Sat May 21 12:37:51 2022

@author: Memo
"""
import numpy as np
import matplotlib.pyplot as plt

x=[-0.297960, 0.620971, 1.32720, 1.78458, 2.12442, 2.45549, 2.75723]
y=[0.0 , -0.0001165332/2, -0.0308946/2, -0.347502/2, -1.129586/2, -2.22306/2, -3.51102/2]


plt.plot(x,y,marker ="D", markeredgecolor="k", markerfacecolor="w", lineStyle='none')
plt.axvline(0, c='black', lw=0.37)
plt.axhline(0, c='black', lw=0.37)
plt.xlim(-0.7,3)
plt.ylim(-2.5,0.3)
plt.xlabel('$E_k$')
plt.ylabel(r'$-\Gamma_k/2$')
plt.show()

#x=[4.7205231322050745, 0.7446237284282801]
#y=[-1.8661795240424448 , -0.35111426769357157]


plt.plot(x,y,marker ="D", markeredgecolor="k", markerfacecolor="w", lineStyle='none')
plt.axvline(0, c='black', lw=0.37)
plt.axhline(0, c='black', lw=0.37)
plt.xlim(-0.7,3)
plt.ylim(-2.5,0.3)
plt.xlabel('$E_k$')
plt.ylabel(r'$-\Gamma_k/2$')
plt.show()