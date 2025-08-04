# -*- coding: utf-8 -*-
"""
Created on Wed Aug 18 22:13:17 2021

@author: Memo
"""

import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1,5,0.01)
3#ypoints = 4.989
y1 = 24.9434/x
 

plt.plot(x, y1, label=' Compresión isotérmica', color='darkviolet')
#plt.axhline(ypoints, 1, 5, label='pyplot horizontal line')
plt.hlines(y=4.989, xmin=1, xmax=5, colors='darkseagreen', label='Compresión isobárica')
plt.ylim(0,26)
plt.xlabel('V (l)')
plt.ylabel('P (bar)')
plt.title('T03.4 (c)')
plt.legend()
plt.show()