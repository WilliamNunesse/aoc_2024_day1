# -*- coding: utf-8 -*-
"""
Created on Wed Nov 19 10:16:52 2025

@author: William
"""
total_distance = 0

with open('input.txt', 'r') as f:
    for line in f:
        values = line.split("   ")
        distance = abs(int(values[0]) - int(values[1]))
        total_distance = total_distance + distance
f.close()

