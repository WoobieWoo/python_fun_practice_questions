def count_items(items: list) -> int: 
    pass

    # if items == []:
    #     return 0

    # elif len(items) > 0 :
    #     return len(items)


    # if items == [] :
    #     return 0
    
    # elif len(items)>0:
    #     count = 0 
    #     for i in range(len(items)):
    #         count += 1
        
    #     return count


# def sum_numbers(numbers: list) -> float:
    
#     if numbers == [] :
#         return 0
    
#     elif len(numbers) > 0:
#         return sum(numbers)


# def find_largest(numbers: list) -> int:
    
#     largest = 0
#     if numbers[0] < 0:
#             largest = numbers[0]
#     else:
#         largest = 0

#     for num in numbers:
#         if num > largest:
#             largest = num

#     return largest

# def count_even_numbers(numbers: list) -> int:
    
#     count = 0
#     for num in numbers:
#         if num < 0: 
#             continue 

#         elif num == 0 or num%2 == 0:
#             count = count + 1

#         else:
#             continue

#     return count

# def sum_digits(digit: int)->int:
    
#     strdigit = str(digit)

#     sum = 0
#     for char in strdigit:
#         sum = sum + int(char)

    # return sum

# def count_vowels(text: str) -> int:

    # count = 0
    # vowels = 'aeiouAEIOU'
    # for char in text:
    #     if char in vowels:
    #         count += 1
    # return count
        

    pass

def multiply_list_elements(numbers: list)-> int:

    multiple = 1 
    for number in numbers:
        multiple = multiple*number

    return multiple 

def format_row(cells):
    return "".join(cells)

def is_triangle_border(row,col,size):
    return (col == 0 or col == row or row == size -1)

def create_number_triangle(size) -> list:
    for row in range(size):
        cells = []
        for col in range(size):
            if is_triangle_border(row,col,size):
                cells.append(str(row+1))
            
        print(cells,end ='')

    pass

create_number_triangle(3)


# print(create_number_triangle(3))

# def main():

#     numbers = [-1,0,1]
#     print(sum_numbers(numbers))


# if __name__ == "__main__":
#     main()
    