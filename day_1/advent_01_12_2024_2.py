# -*- coding: utf-8 -*-
"""
Created on Thu Nov 20 10:06:43 2025

@author: William
"""
from collections import Counter
import pandas as pd

total_distance = 0
first_list = []
second_list = []

with open('../input.txt', 'r') as f:
    for line in f:
        values = line.split("   ")
        first_list.append(int(values[0]))
        second_list.append(int(values[1]))
f.close()

second_list_count = Counter(second_list)
print(second_list_count[77689])

similarity_score = 0
for v in first_list:
    if(pd.notnull(second_list_count[v])):
        similarity_score += second_list_count[v] * int(v)
    print(similarity_score)
    
    

