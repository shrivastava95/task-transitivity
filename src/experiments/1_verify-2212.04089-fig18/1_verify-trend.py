from pprint import pprint
from coords import raw_coords, rownames, mapping
from collections import defaultdict

import numpy as np




graph = {}
for pair in mapping.keys():
    if pair in ['zero-shot, ', 'fine-tuned, ']:
        continue
    for item in pair.split(', '):
        graph[item] = []


for k, v in mapping.items():
    a, b = k.split(', ')
    v0, v1 = v
    small, big = (a, b) if v0 < v1 else (b, a)
    graph[big].append(small)

pprint(graph)





