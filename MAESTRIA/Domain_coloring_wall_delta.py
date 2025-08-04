# -*- coding: utf-8 -*-
"""
Created on Thu Oct 24 20:07:09 2024

@author: Memo
"""

import numpy as np

import cplot


# Define the constants
eta = 20.44  # Ensure double precision
a = 0.511  # Double precision for the mass


def f(z):
    return np.exp(-2j*a*np.sqrt(2*z))*(1-1j*1/np.tan(a*np.sqrt(2*z))-1j*eta/(a*np.sqrt(2*z)))/(1+1j*1/np.tan(a*np.sqrt(2*z))+1j*eta/(a*np.sqrt(2*z)))
    #return (-(2*a*np.sqrt(2*z)+1j*eta)*np.exp(-2j*a*np.sqrt(2*z))+1j*eta)


plt = cplot.plot(
    f,
    (-1.0, 7500, 400),
    (-220, 0.1, 400), 
    # abs_scaling=lambda x: x / (x + 1),  # how to scale the lightness in domain coloring
    # contours_abs=2.0,
    # contours_arg=(-np.pi / 2, 0, np.pi / 2, np.pi),
    # emphasize_abs_contour_1: bool = True,
    # add_axes_labels: bool = True,
    # add_colorbars: bool = False,
    add_colorbars = False,
    # saturation_adjustment: float = 1.28,
    # min_contour_length = None,
    # linewidth = None,
)

# Adjust the aspect ratio so the plot doesn't shrink
plt.gca().set_aspect('auto')  # Use 'auto' to prevent shrinking

plt.show()
