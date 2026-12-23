# You are given a 9 x 9 Sudoku board board. A Sudoku board is valid if the following rules are followed:

# Each row must contain the digits 1-9 without duplicates.
# Each column must contain the digits 1-9 without duplicates.
# Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without duplicates.


# Input: board =
# [["1","2",".",".","3",".",".",".","."],
#  ["4",".",".","5",".",".",".",".","."],
#  [".","9","8",".",".",".",".",".","3"],
#  ["5",".",".",".","6",".",".",".","4"],
#  [".",".",".","8",".","3",".",".","5"],
#  ["7",".",".",".","2",".",".",".","6"],
#  [".",".",".",".",".",".","2",".","."],
#  [".",".",".","4","1","9",".",".","8"],
#  [".",".",".",".","8",".",".","7","9"]]

def is_valid_soduku(soduku:list[list[str]]):
    # check each rows  for number and duplicate in inner loop
    #
    col_dicts = [{} for _ in range(9)]   
    box_dicts = [{} for _ in range(9)]
  
    for outer_index,row in enumerate(soduku):
        row_frequency={}
      
        for inner_index,elem in enumerate(row):
            if elem==".":
                continue
            if int(elem)>9 or int(elem)<1:
                return False
           
            
            row_frequency[elem]=row_frequency.get(elem,0)+1
            if(row_frequency[elem]>1):

            
                return False
            col_dicts[inner_index][elem]=col_dicts[inner_index].get(elem,0)+1
            if col_dicts[inner_index][elem]>1:
                print(outer_index,inner_index,elem,'col_dicts',col_dicts[inner_index])

                return False
            if outer_index<3 and inner_index<3:
                # print('outer_index',outer_index,'inner_index',inner_index,elem)
                box_dicts[0][elem]=box_dicts[0].get(elem,0)+1
                if box_dicts[0][elem]>1:
                    return False
            elif outer_index<3 and inner_index>=3 and inner_index<6:
                box_dicts[1][elem]=box_dicts[1].get(elem,0)+1
                if box_dicts[1][elem]>1:
                    return False
            elif outer_index<3 and inner_index>=6:
                box_dicts[2][elem]=box_dicts[2].get(elem,0)+1
                if box_dicts[2][elem]>1:
                    return False
            elif outer_index>=3 and outer_index<6 and inner_index<3:
                box_dicts[3][elem]=box_dicts[3].get(elem,0)+1
                if box_dicts[3][elem]>1:
                    return False
            elif outer_index>=3 and outer_index<6 and inner_index>=3 and inner_index<6:
                box_dicts[4][elem]=box_dicts[4].get(elem,0)+1
                if box_dicts[4][elem]>1:
                    return False
            elif outer_index>=3 and outer_index<6 and inner_index>=6:
                box_dicts[5][elem]=box_dicts[5].get(elem,0)+1
                if box_dicts[5][elem]>1:
                    return False
            elif outer_index>=6 and inner_index<3:
                box_dicts[6][elem]=box_dicts[6].get(elem,0)+1
                if box_dicts[6][elem]>1:
                    return False
            elif outer_index>=6 and inner_index>=3 and inner_index<6:
                box_dicts[7][elem]=box_dicts[7].get(elem,0)+1
                if box_dicts[7][elem]>1:
                    return False
            elif outer_index>=6 and inner_index>=6:
                box_dicts[8][elem]=box_dicts[8].get(elem,0)+1
                if box_dicts[8][elem]>1:
                    return False

       
    print('box_dicts',box_dicts)
                

    return True




print(is_valid_soduku([
 ["1","2",".",".","3",".",".",".","."],
 ["4",".",".","5",".",".",".",".","."],
 [".","9","8",".",".",".",".",".","3"],
 ["5",".",".",".","6",".",".",".","4"],
 [".",".",".","8",".","3",".",".","5"],
 ["7",".",".",".","2",".",".",".","6"],
 [".",".",".",".",".",".","2",".","."],
 [".",".",".","4","1","9",".",".","8"],
 [".",".",".",".","8",".",".","7","9"]] ))
print("====================================================")
print(is_valid_soduku([
 ["1","2",".",".","3",".",".",".","."],
 ["4",".",".","5",".",".",".",".","."],
 [".","9","1",".",".",".",".",".","3"],
 ["5",".",".",".","6",".",".",".","4"],
 [".",".",".","8",".","3",".",".","5"],
 ["7",".",".",".","2",".",".",".","6"],
 [".",".",".",".",".",".","2",".","."],
 [".",".",".","4","1","9",".",".","8"],
 [".",".",".",".","8",".",".","7","9"]]))
            
            
            
        
            




    

