# %% 

from dotenv import load_dotenv
load_dotenv()
from aocd import get_data, submit

# ------------------------------------------------------------------------------
# LOAD DATA 
# ------------------------------------------------------------------------------

data = get_data(day=5, year=2026).split(' ')

# %%

# ------------------------------------------------------------------------------
# PART A 
# ------------------------------------------------------------------------------

# part b addition
def validate_four_digits(
        starting_state: str | int,
        result: str | int
    ) -> str:
    """Check whether the result has more than four digits, if so return the starting state."""
    if len(str(result)) > 4:
        return str(starting_state)
    return str(result)
    

def process_single_microwave_instruction(
        state: str,
        instruction: str
    ):
    """Process microwave instructions starting from the given state."""

    # Return octal of starting state (removing the '01' prefix)
    if instruction == 'oct':
        return validate_four_digits(state, oct(int(state))[2:])

    # Delete the last digit of the starting state
    if instruction == 'bksp':
        backspaced = state[:-1]
        if backspaced == '':
            return '0'
        return validate_four_digits(state, backspaced)

    # Multiply the starting state by the instruction value
    if "*" in instruction:
        return validate_four_digits(state, int(state) * int(instruction.replace("*", "")))

    # Divide the starting state by the instruction value
    if "/" in instruction:
        return validate_four_digits(state, int(state) // int(instruction.replace("/", "")))

    # Replace the starting state with the instruction value for every instance in the string
    if "->" in instruction:
        old_value, new_value = instruction.split("->")
        return state.replace(old_value, new_value)  # This instruction would never cause the digit count to increase

    if instruction.isdigit():
        if state == '0':
            return instruction
        else:
            return validate_four_digits(state, state + instruction)

def process_multiple_microwave_instructions(
        instructions: list[str]
    ):
    """Process a sequence of microwave instructions and return the resulting integer"""
    if instructions[0].strip('[]').isdigit():
        state = instructions[0].strip('[]') 
    
        for instruction in instructions[1:]:
            state = process_single_microwave_instruction(state, instruction.strip('[]'))
    else:
        state = '0'
        for instruction in instructions:
            state = process_single_microwave_instruction(state, instruction.strip('[]'))

    final_state = state

    return final_state

# %%
from itertools import product

# sample = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']
# sample_clean = [instruction.strip('[]') for instruction in sample]

data_clean = [instruction.strip('[]') for instruction in data]

# Need to add '0' to the list as that's the starting point, and we have an instruction of '0->7'
# data_clean.append('0')

starts = ['9', '2', '0->7']

all_instructions = [
    [start, *rest]
    for start in starts
    for length in range(3)
    for rest in product(data_clean, repeat=length)
]

print(all_instructions)

# %%

results = sorted(set([int(process_multiple_microwave_instructions(instructions)) for instructions in all_instructions]))
answer_a = sum(results)

print("Total sum: ", answer_a)

# %%

submit(answer_a, day=5, year=2026, part='a')

# %%

# ------------------------------------------------------------------------------
# PART B 
# ------------------------------------------------------------------------------


# sample = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']
# sample_clean = [instruction.strip('[]') for instruction in sample]

# New Approach, snake through the instructions in order and track all reachable states
seen = {0}
to_check = [0]

while len(to_check) != 0:
    # Take a value to check
    state = to_check.pop()

    for instruction in data_clean:
        next_state = int(process_single_microwave_instruction(str(state), instruction))
        
        if next_state not in seen:
            # print(f"Current State: {state}, Instruction: {instruction}, Next State: {next_state}")
            seen.add(next_state)
            to_check.append(next_state)

print("Number of reachable digits between 0 and 9999: ", len(seen))

# %%

# Sum the reachable states
answer_b = sum(seen)

print("Total sum: ", answer_b)

# %%

submit(answer_b, day=5, year=2026, part='b')
# %%
