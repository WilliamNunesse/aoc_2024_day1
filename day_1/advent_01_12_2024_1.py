# -*- coding: utf-8 -*-
"""
Created on Wed Nov 19 10:16:52 2025

@author: William
"""
total_distance = 0
first_list = []
second_list = []

with open('../input.txt', 'r') as f:
    for line in f:
        values = line.split("   ")
        first_list.append(int(values[0]))
        second_list.append(int(values[1]))
f.close()

first_list.sort()
second_list.sort()

i = 0
for v in first_list:
    distance = abs(v - second_list[i])
    print(distance)
    total_distance += distance
    print(total_distance)
    i += 1
    