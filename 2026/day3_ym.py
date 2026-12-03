# %% 

import sys
from pathlib import Path

from dotenv import load_dotenv
load_dotenv()
from aocd import get_data, submit

# Make the AdventofCode package directory visible when this script is run directly.
project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from utils.grid import Direction, Grid

# %%

# ------------------------------------------------------------------------------
# LOAD DATA 
# ------------------------------------------------------------------------------

forest = get_data(day=3, year=2026).splitlines()
forest_grid = Grid(forest)


# %%

# DEFINE COMPLETE_SQUARE_COORDINATES FUNCTION

def distance_sq(coord1, coord2):
        return (coord1[0] - coord2[0]) ** 2 + (coord1[1] - coord2[1]) ** 2

def complete_square_coordinates(
        p1: tuple,
        p2: tuple
    ):
    """Given two opposite corners (a diagonal) of a square, returns the other two corners."""
    x1, y1 = p1
    x2, y2 = p2

    #  1. Reject points on the same vertical or horizontal line (also catches p1 == p2)
    if x1 == x2 or y1 == y2:
        return None, None

    # 2. Horizontal side must equal vertical side
    width = abs(x1 - x2)
    height = abs(y1 - y2)

    if width != height:
        return None, None

    # 3. Rotate that vector 90° counter-clockwise and 90° clockwise
    p3, p4 = (x1, y2), (x2, y1)

    return p3, p4
    
    

# %%

# ------------------------------------------------------------------------------
# SAMPLE 
# ------------------------------------------------------------------------------

samples = [
    Grid([
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#",
    ]),
    Grid([
        ".....",
        ".....",
        ".##..",
        ".##..",
        ".....",
    ]),
    Grid([
        "#..#",
        ".##.",
        ".##.",
        "#..#",
    ])
]

# Find all coordinates of trees 
tree_locations = samples[2].find_all('#')

# Create unique combos of all tree coordinates
from itertools import combinations

tree_combos = list(combinations(tree_locations, 2))

square_count = 0
square_coordiantes = []

for combo in tree_combos:
    p1, p2 = combo
    p3, p4 = complete_square_coordinates(p1, p2)
    if p3 in tree_locations and p4 in tree_locations:
        square_coordiantes.append((p1, p2, p3, p4))

# Remove any duplicate square coordinates 
square_coordiantes_deduped = {frozenset(sq) for sq in square_coordiantes}
square_count = len(square_coordiantes_deduped)

print(f"Number of squares found: {square_count}")

# %%

# ------------------------------------------------------------------------------
# PART 1 
# ------------------------------------------------------------------------------

# Find all coordinates of trees 
tree_locations = forest_grid.find_all('#')

# Create unique combos of all tree coordinates
tree_combos = list(combinations(tree_locations, 2))

# Initialize empty count & list of coordinates
square_count = 0
square_coordiantes = []

# Iterate through each potential diagonal pair 
for combo in tree_combos:
    # Extract the two coordinates that may be diagonal
    p1, p2 = combo
    # Find the other 2 coordinates that make it a square
    p3, p4 = complete_square_coordinates(p1, p2)
    # Check if those other 2 coordinates are also trees
    if p3 in tree_locations and p4 in tree_locations:
        square_coordiantes.append((p1, p2, p3, p4))

# Remove any duplicate square coordinates 
square_coordiantes_deduped = {frozenset(sq) for sq in square_coordiantes}
answer_1 = len(square_coordiantes_deduped)

# %%

submit(answer_1, part='a', day=3, year=2026)

# %%

def complete_square_coord_vector_rotation(
        p1: tuple,
        p2: tuple
    ): 
    """Complete the square coordinates by rotating the vector between p1 and p2 90° counter-clockwise and 90° clockwise."""
    if p1 == p2:
        return None

    x1, y1 = p1
    x2, y2 = p2

    # #  1. Reject points on the same vertical or horizontal line (also catches p1 == p2)
    # if x1 == x2 or y1 == y2:
    #     return None, None

    # # 2. Horizontal side must equal vertical side
    # width = abs(x1 - x2)
    # height = abs(y1 - y2)

    # if width != height:
    #     return None, None

    # Doubled coordinates for P3 and P4
    p3_x2 = x1 + x2 - (y1 - y2)
    p3_y2 = y1 + y2 + (x1 - x2)
    p4_x2 = x1 + x2 + (y1 - y2)
    p4_y2 = y1 + y2 - (x1 - x2)

    # Both must divide evenly by 2 to land on valid integer grid coordinates
    if p3_x2 % 2 != 0 or p3_y2 % 2 != 0:
        return None, None

    p3 = (p3_x2 // 2, p3_y2 // 2)
    p4 = (p4_x2 // 2, p4_y2 // 2)

    return p3, p4
    
# %%


# Initialize empty count & list of coordinates
square_count = 0
square_coordiantes = []

# Iterate through each potential diagonal pair 
for combo in tree_combos:
    # Extract the two coordinates that may be diagonal
    p1, p2 = combo
    # Find the other 2 coordinates that make it a square
    p3, p4 = complete_square_coord_vector_rotation(p1, p2)
    # Check if those other 2 coordinates are also trees
    if p3 in tree_locations and p4 in tree_locations:
        square_coordiantes.append((p1, p2, p3, p4))

# Remove any duplicate square coordinates 
square_coordiantes_deduped = {frozenset(sq) for sq in square_coordiantes}
answer_2 = len(square_coordiantes_deduped)

# %%

submit(answer_2, part='b', day=3, year=2026)

# %%
