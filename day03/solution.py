from operator import length_hint
from pathlib import Path
from turtle import distance, width
from webbrowser import get

example = (Path(__file__).parent / "example.txt").read_text()
text = (Path(__file__).parent / "input.txt").read_text()

TREE = '#'

def get_num_of_squares(input):
    # idea -- condition of a square is that each side is the same length, 
    # so i check for each "possible" square, ie for each tree, if its the 
    # top left edge of a square by checking if theres any other tree in the same row
    # if yes store the distance and then check again vertically, if yes acheck 
    # veritcal+ horizontal
    
    rows = input.split()
    nsquares = 0
    awidth = len(rows[0])
    alength = len(rows)
    for row_n, row in enumerate(rows):
        row_trees = []
        for col_n, element in enumerate(row):
            if element == TREE:
                row_trees.append((row_n,col_n))
        distances = []
        prev_row_trees = []
        for row_tree in row_trees:
            for prev_rowtree in prev_row_trees:
                distances.append(row_tree[1]-prev_rowtree[1])
            prev_row_trees.append(row_tree)
            
        distances = [i for i in distances if i != 0]
        distances = list(set(distances))
        for distance in distances:
            for row_tree in row_trees:
                # this is abolute human written slop but it kinda makes sense i my mind
                if row_tree[1] + distance < awidth and row[row_tree[1] + distance] == TREE:
                    if row_tree[0] + distance < alength and rows[row_tree[0] + distance][row_tree[1]] == TREE: 
                        if rows[row_tree[0] + distance][row_tree[1] + distance] == TREE:  
                            nsquares += 1
                    
    return nsquares

print("SQUARES reference:" +  str(get_num_of_squares(example)))
print("SQUARES part1 :" +  str(get_num_of_squares(text)))


## no time for part 2 also seems kinda hard, maybe tomorrow