def max_area(heights:list[int]):

    left,right=0,len(heights)-1
    max_area=0
    while(left<right):
        area=min(heights[left],heights[right])*(right-left)
        max_area=max(area,max_area)
        if heights[left]<heights[right]:
            left=left+1
        else:
            right=right-1
    return max_area
         





test_cases = [
    ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
    ([1, 1], 1),
    ([4, 3, 2, 1, 4], 16),
    ([1, 2, 1], 2),
    ([2, 3, 4, 5, 18, 17, 6], 17),
    ([5, 5, 5, 5], 15),
    ([1, 2], 1),
    ([100, 1, 100], 200),
    ([1, 3, 2, 5, 25, 24, 5], 24),
]

for heights, expected in test_cases:
    actual = max_area(heights)

    status = "PASS" if actual == expected else "FAIL"

    print(
        f"{status} | "
        f"Input: {heights} | "
        f"Expected: {expected} | "
        f"Actual: {actual}"
    )