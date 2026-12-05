from pathlib import Path

example = (Path(__file__).parent / "example.txt").read_text()
text = (Path(__file__).parent / "input.txt").read_text()

def get_optimal_instruction_length(target):
    instruction_length = 1
    while instruction_length <= len(target):
        slots = list("?" * instruction_length)
        valid = True
        for i, char in enumerate(target):
            if char == "?":
                continue
            slot = i % instruction_length
            if slots[slot] == "?":
                slots[slot] = char
            elif slots[slot] != char:
                valid = False
                break
        if valid:
            break
        instruction_length += 1
    return instruction_length


print(sum([get_optimal_instruction_length(i) for i in text.split()]))


# ok so my first intuiton was to brute force every combination and get the minimal one
# which probably would have worked but is really slow and not the intended way
# 
# Neon helped me with my reasoning to find the main idea from here on, i couldnt find it myself
# but the basic idea is, we can get the minumum number of intruciton by checking, which instrcution
# is free (ie is a ? ) and which one is "forced" meaning there is already a letter at that postition
# "??????" has 1 as the solution cause we can just repeat any letter we want
# "?bc" has 2 because we can just repeat cb and nothing else is forced
# 
# "o ? ? v ? ? ? y" is 5, becuse if we were to eg use 4, this would break , sh here 4 would need to be "v" and "y" at the same time
#  1 2 3 4 1 2 3 4  
# 
# so we basicaly just have to check for each number of letters if the letters line up or not and see if for the remaing letters they line up


# part 2 
# 
print(get_optimal_instruction_length("".join(text.split())))
