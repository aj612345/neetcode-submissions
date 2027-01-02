def add_two_numbers() -> int:
    numbers = input()
    string_nums = numbers.split(",")

    int_nums = []
    for num in string_nums:
        int_nums.append(int(num))
    
    return int_nums[0] + int_nums[1]



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
