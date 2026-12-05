from operator import length_hint
from pathlib import Path
from sre_compile import dis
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
# part 2 kinda from scratch cause the previous one was bad
# 
from dataclasses import dataclass

@dataclass(frozen=True)
class Tree:
    row: int
    col: int

def get_trees_from_input(input):
    rows = input.split()
    trees=[]
    for i,row in enumerate(rows):
        for j,char in enumerate(row):
            if char == TREE: trees.append(Tree(row=i,col=j))
    return trees

def get_distances_for_tree(input, tree):
    distances = []
    rows = input.split()
    for i,row in enumerate(rows):
        for j,char in enumerate(row):
            if char == TREE: distances.append(Tree(i - tree.row, j - tree.col))

    distances = list(set(distances))
    return [i for i in distances if i != Tree(0,0)]

def check_for_square(input, tree, trees):
    # here we have to check for each distance the other two required distances to form a square. 
    # this way i don't have to loop through everything again 
    squares = 0
    
    distances = get_distances_for_tree(input, tree)
    for distance in distances: 
        top_right = Tree(tree.row + distance.row, tree.col + distance.col)
        bottom_right = Tree(top_right.row - distance.col, top_right.col + distance.row)
        bottom_left = Tree(bottom_right.row - distance.row , bottom_right.col - distance.col) 

        if top_right in trees and bottom_right in trees and bottom_left in trees: squares += 1
    return  squares
# idea: after some googling, the other feature of squares we have to sue is here, that all angles are 90 degrees
# meaning that if we go eg 2 right and one down a and find the "top right" corner, the bottom right corner has 
# to be and 2 down 1 left from the second corner, the third one hast to be 2 left and one up 

# so for each tree, check the distance as y, x distances to teh current tree, and for each distance, check if it forms
# a square, similar to before
#


# disclaimer, ai helped me by suggesting to turn thsi into a se tinstead of list for perforamcne
trees = set(get_trees_from_input(text))


squares = 0
for tree in trees:
    squares += check_for_square(text, tree ,trees)

print(squares/4)