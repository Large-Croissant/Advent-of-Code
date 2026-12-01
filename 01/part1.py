import pathlib

THIS_FOLDER = pathlib.Path(__file__).parent

def main():
    nums = []
    nums_dict = {}
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            nums.append(int(line))
            nums_dict[int(line)] = 0
    
    for num in nums:
        nums_dict[num] += 1

    nums_sorted = sorted(nums_dict, key=lambda x: nums_dict[x], reverse=True)
    print(nums_sorted[0]*nums_sorted[1]*nums_sorted[2])
    

if __name__ == "__main__":
    main()