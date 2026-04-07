def large_no():
    nums = [5, 12, 7, 9]
    largest = nums[0]
    for n in nums[1:]:
        largest = n if n > largest else largest
    print(largest)
    
large_no()    