import random

def get_date_of_birth(id): 
    """
    STEP 2: Extract the date of birth from the ID number and return it as a string
    """
    id = id[4]+ id[5] + "/" + id[2] + id[3] + "/" + id[0] + id[1]
    return id

get_date_of_birth("0204171039082")
    
def get_gender(id_number):
    """
    STEP 3: Extract the gender from the ID number using the formula below and return
    it as a string

    Formula: 1 if the ID number's 7th to 10th digit is less than 5000, the person is
    female and if it is greater than 4999, the person is male.
    """
    id_number = id_number[6] + id_number[7] + id_number[8] + id_number[9]
    
    if int(id_number) < 5000:
        return "Female"
    else:
        return "Male"
    
get_gender("0204171039082")

def get_citizenship(id_number):
    """
    STEP 4: Extract the citizenship from the ID number using the formula below and 
    return it as a string

    Formula: 1 if the ID number's 11th to 12th digit is less than 01, the person is
    a South African citizen and if it is greater than 01, the person is a non-South 
    African citizen.
    """
    id_number = id_number[10] 
    
    
    if int(id_number) == 0:
        return "South African"
    else:
        return "Non-South African"
    
print(get_citizenship("0204171039082"))


def generate_random_list(length):
    """Generate a list of random numbers of a given length"""
    numbers = list(range(0, length ))
    return numbers

generate_random_list(5)

    

def find_max(numbers):
    """Find the largest(maximum) number in a list of numbers"""
    maximum = max(numbers)
    return maximum

find_max([1, 2, 3, 4, 5])

def find_min(numbers):
    """Find the smallest(minimum) number in a list of numbers"""
    minimum = min(numbers)
    return minimum

find_min([1, 2, 3, 4, 5])

def find_average(numbers):
    """Find the average of a list of numbers int the list 'numbers' and return 
    it as a float to one decimal point"""
    count = 0

    for i in numbers:
        count += i
        
    average = count / len(numbers)

    return average

def find_even_pairs(numbers):
    """Find the neigbouring pairs of numbers that sum up to an even number and 
    then return a list of tuples with the pairs' index numbers 
    ie: [1,3,5] returns [(0,1)]
    """
    even = []

    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if (numbers[i] + numbers[j])  % 2 == 0 and j!=i and j-i==1:
                even.append((i, j))
                
    return even


def find_odd_pairs(numbers):
    """Find the neigbouring pairs of numbers that sum up to an even number and 
    then return a list of tuples with the pairs' index numbers 
    ie: [1,3,5] returns [(1,2)]
    """
    odd = []
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if (numbers[i]+numbers[j]) % 2 != 0 and j != i and j-i== 1:
                odd.append((i,j))
                
    return odd

def find_number_of_even_numbers(numbers):
    """Find the total number of even numbers in the list 'numbers' and return 
    the number as an integer"""
    count = 0
    for i in numbers:
        if i % 2 == 0:
            count += 1
            
    return count

def find_number_of_odd_numbers(numbers):
    """Find the total number of odd numbers in the list 'numbers' and return 
    the number as an integer"""
    count = 0
    for i in numbers:
        if i % 2 != 0:
            count += 1
    return count

def find_even_numbers(numbers):
    """Find the even numbers in the list 'numbers' and return them in
    in a tuple"""
    even = ()
    
    for i in numbers:
        if i % 2 == 0:
            even += (i,)
    
    return even
        
            
def find_odd_numbers(numbers):
    """Find the odd numbers in the list 'numbers' and return them in
    in a tuple"""
    odd = ()
    for i in numbers:
        if i % 2 != 0:
            odd += (i,)
            
    return odd

def return_list_stats(numbers):
    """Given the list 'numbers', use the relevant functions to return a
        dictionary of statics for the list. This dictionary must have
        the following keys:
            unique_numbers : a set containing unique numbers from the list 'numbers',
            max : largest number in the list 'numbers',
            min : smallest number in the list 'numbers',
            average : average of the numbers in the list 'numbers',
            even_pairs : a list of tuples that have neighboring pairs 
                that sum up to an even number in the list 'numbers',
            odd_pairs : a list of tuples that have neighboring pairs 
                that sum up to an even number in the list 'numbers',
            even_numbers : a tuple of all the even numbers in the list
                'numbers',
            odd_numbers : a tuple of all the odd numbers in the list 
                'numbers',
            number_of_even_numbers : the total number of even numbers in the 
                list 'numbers',
            number_of_odd_numbers : the total number of even numbers in the list
                 'numbers'
    """
    statics = {}
    statics["unique_numbers"] = set(numbers)
    statics["max"] = find_max(numbers)
    statics["min"] = find_min(numbers)
    statics["average"] = find_average(numbers)
    statics["even_pairs"] = find_even_pairs(numbers)
    statics["odd_pairs"] = find_odd_pairs(numbers)
    statics["even_number"] = find_even_numbers(numbers)
    statics["odd_number"] = find_odd_numbers(numbers)
    statics["number_of_even_numbers"] = find_number_of_even_numbers(numbers)
    statics["number_of_odd_numbers"] = find_number_of_odd_numbers(numbers)
    

    return statics


if __name__ == '__main__':
    while True:
        id_number = input('Enter your ID number or "quit" to exit: ')
        if id_number.lower() == 'quit':
            break
        elif len(id_number) == 13 and id_number.isdigit():
            print(f'Date of birth: {get_date_of_birth(id_number )}')
            print(f'Gender:    {get_gender(id_number )}')
            print(f'Citizenship: {get_citizenship(id_number )}')
        else:
            print('Invalid ID number')