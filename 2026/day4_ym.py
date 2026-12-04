# %% 

from dotenv import load_dotenv
load_dotenv()
from aocd import get_data, submit

# %% 

# ------------------------------------------------------------------------------
# LOAD DATA & SAMPLE 
# ------------------------------------------------------------------------------

data = get_data(day=4, year=2026).splitlines()

sample = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???"
]

# %%

# ------------------------------------------------------------------------------
# WORK ON SAMPLE 
# ------------------------------------------------------------------------------

def process_barcode_to_instructions(
        barcode: str | list
    ):
    """Convert a barcode string into a list of instructions"""
    if isinstance(barcode, str):
        barcode = list(barcode)

    # if the barcode is all "?" return a random character and length 1
    if all(char == "?" for char in barcode):
        return "r", 1

    # Grab the indices of known characters (non "?")
    known_indices = [i for i, char in enumerate(barcode) if char != "?"]

    # If the barcode has just one known character, return it and length 1
    if len(known_indices) == 1:
        return barcode[known_indices[0]], 1

    # Iterate through the known indices and check whether known colors that use the same instruction slot (position % length) conflict
    for l in range(1, len(barcode) + 1):
        
        # Create dictionary where keys are the indices of the barcodes and values are inititated to None
        instructions = {i: None for i in range(l)}

        conflict = False

        for idx in known_indices:
            slot_idx = idx % l
            # print(f"idx: {idx}, l: {l}, slot_idx: {slot_idx}, instructions: {instructions}")
            if instructions[slot_idx] is None:
                instructions[slot_idx] = barcode[idx]
            elif instructions[slot_idx] != barcode[idx]:
                conflict = True
                break
        if not conflict:
            break

    # Process instructions and fill in the unknown slots with the first known color in the instructions without defaulting to a blank string, iterating through the instructions
    for idx in range(len(instructions)):
        if instructions[idx] is None:
            instructions[idx] = next((color for color in instructions.values() if color is not None), "")

    # Join together the instructions into a single string
    instructions_str = "".join(instructions.values())

    # Count the lenght of the string and return the string & length
    instructions_length = len(instructions_str)

    return instructions_str, instructions_length


# %%

# Iterate through and process each barcode in the sample
for barcode in sample:
    instructions_str, instructions_length = process_barcode_to_instructions(barcode)
    print(f"Barcode: {barcode}, Instructions: {instructions_str}, Length: {instructions_length}")

# %%

# ------------------------------------------------------------------------------
# PART A 
# ------------------------------------------------------------------------------

answer_a = 0

for barcode in data:
    _, instructions_length = process_barcode_to_instructions(barcode)
    answer_a += instructions_length
print(f"Total instructions length: {answer_a}")
# %%

# Submit Part A
submit(answer_a, part='a', year=2026, day=4)


# %%

# ------------------------------------------------------------------------------
# PART 2 
# ------------------------------------------------------------------------------

# Instead of splitting on newlines, join all the barcodes into a single string and process it as one large barcode
large_barcode = "".join(data)

# Process the one large barcode 
instructions_str, answer_b = process_barcode_to_instructions(large_barcode)
print(f"Length: {answer_b}")

# %% 

submit(answer_b, part='b', year=2026, day=4)
# %%
