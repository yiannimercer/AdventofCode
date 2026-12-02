from dotenv import load_dotenv
load_dotenv()
from aocd import get_data, submit

# %%

# ------------------------------------------------------------------------------
# GET DATA 
# ------------------------------------------------------------------------------


data = get_data(year=2026, day=2)


# %% 

# ------------------------------------------------------------------------------
# SAMPLE RUN THROUGH 
# ------------------------------------------------------------------------------

waypoint_sample = 'roygbv'
program = 'vbgyor'

position_idx = 0  # Start at "r"
total_distance = 0

for step in program:
    # Find the index of the target character.
    next_idx = waypoint_sample.index(step)

    # Calculate the distance, including wraparound.
    difference = next_idx - position_idx
    distance_traveled = difference % len(waypoint_sample)


    # If we're already on the target, make a full loop.
    if distance_traveled == 0:
        distance_traveled = 6

    visible_waypoints = waypoint_sample * (
        (total_distance + distance_traveled) // len(waypoint_sample) + 2
    )
    print(visible_waypoints)
    print(" " * total_distance + "^" + " " * (distance_traveled - 1) + "*")

    # Add this distance to the total.
    total_distance += distance_traveled

    print("Step:", step, "Distance:", distance_traveled)

    # Start the next step from where we landed.
    position_idx = next_idx

print("Total distance:", total_distance)


# %%

# ------------------------------------------------------------------------------
# CREATE FUNCTION FOR ABOVE LOGIC 
# ------------------------------------------------------------------------------

def calculate_program_distance(
        waypoint_sequence: str,
        program_sequence: str,
        starting_character: str = 'r'
    ):

    # Set the starting positional index based on the character you are starting at in the waypoint sequence
    position_idx = waypoint_sequence.index(starting_character, 0)

    # Inititalize the total distance traveled
    total_distance = 0

    # Loop through each step in the program and calculate the distance traveled
    for step in program_sequence:

        # Find the index of the target character.
        try:
            next_idx = waypoint_sequence.index(step)
        except ValueError:
            print("Substring not found: {}".format(step))
            break

        # Calculate the distance, including wraparound
        difference = next_idx - position_idx
        distance_traveled = difference % len(waypoint_sequence)

        # If we're already on the target, make a full loop
        if distance_traveled == 0:
            distance_traveled = len(waypoint_sequence)

        # Add this distance to the total
        total_distance += distance_traveled

        # Start the next step from where we landed
        position_idx = next_idx

    return total_distance
    


# %% 

# ------------------------------------------------------------------------------
# PART 1 - CALCULATE TOTAL DISTANCE
# ------------------------------------------------------------------------------

waypoint = 'roygbv'
program_sequence = data

answer_1 = calculate_program_distance(
    waypoint_sequence=waypoint,
    program_sequence=program_sequence
)
print("Total distance for Part 1:", answer_1)

submit(answer_1, part="a", day=2, year=2026)

# %%

# ------------------------------------------------------------------------------
# PART 2 - CALCULATE TOTAL DISTANCE MAXIMIZING DISTANCE BY REARRANGING `DATA`
# ------------------------------------------------------------------------------

import pandas as pd

waypoint = 'roygbv'
cnts = pd.Series(list(data)).value_counts()
data_rearranged = ('r' * cnts['r']) + ('v' * cnts['v']) + ('b' * cnts['b']) + ('g' * cnts['g']) + ('o' * cnts['o'])

answer_2 = calculate_program_distance(
    waypoint_sequence=waypoint,
    program_sequence=data_rearranged
)
print("Total distance for Part 2:", answer_2)

submit(answer_2, part="b", day=2, year=2026)


# %%
