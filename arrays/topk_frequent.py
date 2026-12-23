



# Input: nums = [1,2,2,3,3,3], k = 2

# Output: [2,3]
def top_k_frequent(lis:list[int],k:int):
    frequency={} 

    for i in lis:
        frequency[i]=frequency.get(i,0)+1


    return list(sorted(frequency,reverse=True))[:k]

    
print(top_k_frequent([1,2,2,3,3,3],2))


# redo optimal with bucket sort