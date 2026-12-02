# %%

from dotenv import load_dotenv
load_dotenv()
from aocd import get_data, submit

# %%

# ------------------------------------------------------------------------------
# GET DATA 
# ------------------------------------------------------------------------------


data = get_data(year=2026, day=1).splitlines()


# %%

# ------------------------------------------------------------------------------
# PART 1 - TOP 3 MOST COMMON 
# ------------------------------------------------------------------------------

import pandas as pd
import numpy as np

data_series = pd.Series(data)
top3 = data_series.value_counts().head(3)
top3

# Calculate product of top 3 most common values (not their counts)
answer_1 = np.prod([int(x) for x in top3.index.tolist()])
answer_1

submit(answer_1, part="a", day=1, year=2026)

# %%

# ------------------------------------------------------------------------------
# PART 2 - TOP 3 LEAST COMMON 
# ------------------------------------------------------------------------------

# Calculate product of top 3 least common values (not their counts)
bottom3 = data_series.value_counts().tail(3)
answer_2 = np.prod([int(x) for x in bottom3.index.tolist()])
answer_2
    
submit(answer_2, part="b", day=1, year=2026)
