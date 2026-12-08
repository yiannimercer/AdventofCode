# %%

import networkx as nx
import matplotlib.pyplot as plt
from dotenv import load_dotenv
load_dotenv()
from aocd import get_data, submit


# %%

# ------------------------------------------------------------------------------
# LOAD DATA 
# ------------------------------------------------------------------------------

data = get_data(year=2026, day=6).splitlines()
sample = [
    '7-8',
    '6-9,8',
    '1-4,6',
    '5-7,6,2',
    '9-2,4',
    '3-1',
    '8-3',
]

# %%

# ------------------------------------------------------------------------------
# PART A 
# ------------------------------------------------------------------------------

# Create list of ID mappings (graph edges)
id_mappings = []

for mapping in data:
    id1, id2_tmp = mapping.split('-')
    id1 = int(id1)
    id2 = int(id2_tmp.split(',')[0])
    id_mappings.append((id1, id2))
    if ',' in mapping:
        other_ids = list(map(int, mapping.split(',')[1:]))
        id_mappings.extend((id1, id) for id in other_ids)

# %%

G = nx.Graph(id_mappings)

answer_a = nx.center(G)[0]

# %% 

submit(answer_a, part="a", year=2026, day=6)


# %%

# ------------------------------------------------------------------------------
# PART B 
# ------------------------------------------------------------------------------

G.degree
# %%
