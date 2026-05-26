import numpy as np


raw_coords = """1. x=128, y=338
2. x=387, y=144
3. x=384, y=146
4. x=319, y=229
5. x=408, y=149
6. x=387, y=200
7. x=343, y=138
8. x=365, y=210
9. x=386, y=146
10. x=382, y=187
11. x=375, y=127
12. x=402, y=146
13. x=288, y=185
14. x=325, y=79
15. x=386, y=158
16. x=365, y=69
17. x=261, y=93"""



rownames = """zero-shot, 
fine-tuned, 
CommonGen, IMDB
CommonGen, MultiNews
CommonGen, QASC
CommonGen, RACE
CommonGen, SquadQG
IMDB, MultiNews
IMDB, QASC
IMDB, RACE
IMDB, SquadQG
MultiNews, QASC
MultiNews, RACE
MultiNews, SquadQG
QASC, RACE
QASC, SquadQG
RACE, SquadQG"""



raw_coords = raw_coords.split('\n')
raw_coords = [''.join(row.split('. ')[1:]).replace('x=', '').replace('y=', '').split(', ') for row in raw_coords]
raw_coords = [np.array(list(map(int, row))) for row in raw_coords]

rownames = rownames.split('\n')


mapping = dict(zip(rownames, raw_coords))
bottom_left = mapping['zero-shot, ']
top_right = mapping['fine-tuned, ']
mapping = {k: 0.6 * ((v - bottom_left) / (top_right - bottom_left)) + 0.4 for k, v in mapping.items()}
mapping.pop('zero-shot, ')
mapping.pop('fine-tuned, ')
