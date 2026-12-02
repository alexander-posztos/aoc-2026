import enum
from pathlib import Path
from types import prepare_class

def calc_distance(waypoints, program):
    distance = 0
    prev_pos = 0
    program_counter = 0

    #thinking -- intuitive solution - turn the string into a list of chars, iterate through the list once, at every step
    # check if char at the current program step equals the current item, if yes, counter ++ and next program pos + next 
    # string pos, else only next string pos. program has to restart if reaching the end, string not

    waypoints = list(waypoints)
    for pos, waypoint in enumerate(waypoints):
        ## starting psotion is not counted
        if pos == 0: continue
        if waypoint == program[program_counter]:
            distance += pos - prev_pos 
            prev_pos = pos
            program_counter += 1
            if program_counter >= len(program):
                break
    return distance

def sort_program(waypoints, program):
    sorted_program = []
    for pos, waypoint in enumerate(waypoints):
        # print(f"current pos: {pos} current waypoint: {waypoint}")
        options = set(program)
        max_distance_option = ("x", 0)
        for option in options:
            lookahead = 1
            while (waypoints[lookahead]) != option: 
                lookahead += 1 
            if lookahead >= max_distance_option[1]: max_distance_option = (option, lookahead)
        program.remove(max_distance_option[0])
    
        sorted_program.append(max_distance_option[0])
        if len(program) == 0: break
    return sorted_program

reference_input = (Path(__file__).parent / "example.txt").read_text()
input = (Path(__file__).parent / "input.txt").read_text()

reference_programs_and_sols = {"roygbv" : 11, "vbgyor": 30, "vvvvvv":35}

for reference_program in reference_programs_and_sols.items():
    assert calc_distance(reference_input, reference_program[0]) == reference_program[1]  

print("lessgooo")
# building the acutal input, since the "input" now is waht i previously called program.. 
# i guess ist just roygbv reperting infintiley, so ill jsut build it in memory, probably not the best solution

new_waypoints = "".join(["roygbv" for i in range(10000000)])

sol1 = calc_distance(new_waypoints, input )
print(f"solution part 1: {sol1}")


### part 2 -- intuitive - i think we need to use the program as a list of options to consider, for each step, try each option and
# see which returns the biggest distance, and use that and append it to the new program and reomive it form the old one a, coudl be 
# kinda slow but idk

new_waypoints = list(new_waypoints)
original_program = list("rybryb")   
target_program = list("rrbbyy")

sorted_program = sort_program(new_waypoints, original_program)

assert sorted_program == target_program 

print("letsgoooo")

new_input = sort_program(new_waypoints, list(input))
sol2 = calc_distance(new_waypoints, new_input)


print(f"solution part 2: {sol2}")
