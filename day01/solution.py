from itertools import count
from pathlib import Path
from collections import Counter
import math 

def calc_solution(input_list, most = True):
    counted_dict = Counter(input_list.split()).most_common()

    top_three = counted_dict[:3] if most else counted_dict[-3:]
    top_three_numbers= [int(num[0]) for num in top_three]

    return math.prod(top_three_numbers)
    
text = (Path(__file__).parent / "input.txt").read_text()
reference_text = (Path(__file__).parent / "example.txt").read_text()

reference_solution_1 = 186276
reference_solution_2 = 193050

assert reference_solution_1 == calc_solution(reference_text)

print("LETSFUCKINGOOO")

print("solution part 1: " + str(calc_solution(text)))

#### part 2
assert reference_solution_2 == calc_solution(reference_text, most = False)
print("LETSFUCKINGOOO_2")


print("solution part 2: " + str(calc_solution(text, most = False)))