from typing import List

def read_integers() -> List[int]:
    numbers = input()
    nums = numbers.split(",")
    tnums = []
    for num in nums:
        tnums.append(int(num))
    return tnums

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
