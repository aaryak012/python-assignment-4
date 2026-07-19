#Question number 1
#Inline f-string Math: Write a program that declares three variables: employee (string), hourly_wage (float), and hours_worked (integer). Use an f-string to calculate the weekly pay inline and print: "Employee [employee] worked [hours_worked] hours and earned a total of $[hourly_wage * hours_worked]."
employee = "Aarya"
hourly_wage = 15.5
hours_worked = 40
print(f"Employee {employee} worked {hours_worked} hours and earned a total of ${hourly_wage * hours_worked}.")

#Question number 2
#Advanced String Slicing: Given the file path filepath = "C:/Documents/secret_file.txt", write code to extract just the words "secret_file" using slicing, and then print that extracted string in all uppercase letters.
filepath = "c:/Documents/secret_file.txt"
filename = filepath[13:-4]
result = filename.upper()
print(result)

#Question number 3
#Conditional Iteration: Prompt the user to input a single word. Use a for loop to iterate through the string and print only the consonants (ignore the vowels), converting each printed consonant to lowercase.
word = input("Enter a word: ")
vowels = "aeiouAEIOU"
for char in word:
    if char.isalpha() and char not in vowels:
        print(char.lower()) 

 #Question number 4
 #Data Cleaning: Write a script that takes the messy string product_code = " ###--Product_Z_99--### ". Strip the hashes and spaces from the ends, replace the hyphens with underscores, and convert the final result to entirely lowercase.
product_code = " ###--Product_Z_99--### "
cleaned = product_code.strip(" #")
cleaned = cleaned.replace("-","_")
cleaned = cleaned.lower()
print(cleaned)

 #Question number 5
 #Formatting Percentages: Given the float success_rate = 0.87534, use an f-string to print this value formatted as a percentage with exactly two decimal places (e.g., 87.53%).
success_rate = 0.87534
print(f"{success_rate:.2%}")

#Question number 6
#Manual Reversal: Given the string text = "Algorithm", use a for loop to iterate through the characters and manually construct a completely reversed version of the string without using slicing (i.e., no [::-1]) or built-in reverse methods. Print the final reversed string.
text = "Algorithm"
reversed_text = ""
for char in text:
    reversed_text = char + reversed_text  # prepend each character
print(reversed_text)

#Question number 7
#Conditional Array Iteration: Create an array of 6 random floats (make sure some are positive, some are negative, and one is zero). Iterate over the list using a for loop. Use an f-string to print whether each number is "Positive", "Negative", or "Zero".
import random
numbers = [round(random.uniform(-10, 10), 2) for _ in range(6)]
numbers[0] = abs(numbers[0])
numbers[1] = -abs(numbers[1])
numbers[2] = 0.0
for num in numbers:
    if num > 0:
        print(f"{num} is positive")
    elif num < 0:
        print(f"{num} is negative")
    else:
              print(f"{num} is Zero")

#Question number 8

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
top_fruits = fruits[:3]
del fruits[-1] 
fruits.insert(1, "kiwi")
print(f"Top fruits: {top_fruits}")
print(f"Updated fruits list: {fruits}")

#Question number 9
#While Loops and Math: Start with a variable n = 5 and a variable factorial = 1. Use a while loop to calculate the factorial of n (5 * 4 * 3 * 2 * 1). At each step of the loop, print the running total, stopping when n reaches 0.

n = 5
factorial = 1
while n > 0:
    factorial *= n
    print(f"After multiplying by {n},factorial = {factorial}")
    n = n - 1

#Question number 10
#Combining and Deduplicating: Given group_1 = ["Alice", "Bob", "Charlie"] and group_2 = ["Bob", "Dave", "Alice"], combine them into a single list, remove all duplicate names, sort the list alphabetically (A-Z), and print it.
group_1 = ["Alice","BOb","Charlie"]
group_2 = ["Bob","Dave","Alice"]
combined = group_1 + group_2
unique_names = list(set(combined))
unique_names.sort()
print(f"Final list: {unique_names}")

#Question number 11
#Conditional List Comprehension: Write a single line of code using list comprehension to generate an array of the cubes (number to the power of 3) of all numbers that are divisible by 3 between 1 and 30.
cubes = [x**3 for x in range(1, 31) if x % 3 ==0]

#Question number 12
#Manual Aggregation: Given temperatures =[72, 75, 68, 79, 82, 65], write a for loop to find both the maximum and minimum values in the list without using the built-in max() or min() functions. Print both results.
temperatures = [72,75.68,79,82,65]
max_temp = temperatures[0]
min_temp = temperatures[0]
for temp in temperatures:
    if temp > max_temp:
        max_temp = temp
    if temp > min_temp:
        min_temp = temp
        print(f"Maximum temperature: {max_temp}")
        print(f"Minimum temperature: {min_temp}") 

#Question number 13
#Nested Array to String: Iterate over the matrix grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]. Create a single, flat list containing all the numbers (e.g., [1, 2, 3, 4, 5, 6, 7, 8, 9]) using nested for loops, and print the resulting list.
grid = [[1,2,3],[4,5,6],[7,8,9]]
flat_list = []
for row in grid:
    for num in row:
        flat_list.append(num)
        print(flat_list)

#Question number 14
#Creating a Complex Object: Create a dictionary representing a book object. It should have the following keys: title (string), author (string), page_count (integer), and genres (a list of 3 genre strings).
book = {
    "title":"harry potter",
    "author":"J.k rowling",
    "page_count":560,
     "genres":["fiction","fantasy"] 
}

#Question number 15
#Type-Checking during Iteration: Iterate over the keys and values of the book dictionary created in Q14. If the value is an integer, use an f-string to print: "[Key] is a numeric value: [Value]". If it is not an integer, print the key and value normally.
book = {
    "title":"harry potter",
    "author":"J.k rowling",
    "page_count":560,
     "genres":["fiction","fantasy"] 
}
for key, value in book.items():
    if isinstance (value,int):
        print(f"{key} is a numeric value: {value}")
    else:
        print(f"{key}: {value}")

#Question number 16
#Updating Nested Objects: Add a new key is_bestseller: True to the book object. Update the page_count by subtracting 15. .append() a new genre to the genres list. Print the fully updated dictionary.
ook = {
    "title":"harry potter",
    "author":"J.k rowling",
    "page_count":560,
     "genres":["fiction","fantasy"] 
}
book["is_bestseller"] = True
book["page_count"] -=15
book["genres"].append("fantasy")
print(book)

#Question number 17
#Array of Objects Math: Given an array of dictionaries representing a shopping cart: cart =[{"item": "Laptop", "price": 1000, "qty": 1}, {"item": "Mouse", "price": 25, "qty": 2}, {"item": "Keyboard", "price": 50, "qty": 1}]. Iterate through the array to calculate the total cost (price * qty) for each item, and print the grand total for the entire cart.
cart = [
    {"item":"laptop","price":1000,"qyt":1},
    {"item":"Mouse","price":25,"qyt":2},
    {"item":"keyboard","price":50,"qyt":1}
    ]
grand_total=0
for product in cart:
        total = product["price"]*product["qyt"]
        print(f"{product['item']}total: {total}")
        grand_total += total
        print(f"Grand_total:{grand_total}")

#Question number 18
#Character Frequency Counter: Write a script that takes the string "abracadabra". Iterate through the characters and use a dictionary to count and store the frequency of each letter. Print the resulting dictionary.

text = "abracadabra"
frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print(frequency)

#Question number 19
#Class with Methods: Create a Python class called Student with an __init__ method that initializes name (string) and grades (an empty list). Add a method called add_grade(score) that appends a score to the grades list. Instantiate a student object, add two grades, and print the student's name and their grades using an f-string.

# define Student class
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []
    
    def add_grade(self, score):
        self.grades.append(score)


student1 = Student("Aarya")
student1.add_grade(85)
student1.add_grade(92)

print(f"{student1.name}'s grades: {student1.grades}")

#Question number 20
#Conversion Function: Define a function km_to_miles(kilometers) that calculates and returns the distance in miles (hint: 1 km = 0.621371 miles). Call the function with 10 kilometers, and print the returned result.

def km_to_miles(kilometers):
    return kilometers *0.621371
result = km_to_miles(10)
print(f"10 kilometers is equal to {result} miles")

#Question number 21
#Boolean Logic Function: Write a function is_palindrome(word) that takes a string, checks if it reads the exact same forwards and backwards, and returns True or False. Test it by calling the function with "racecar".

def is_palindrome(word):
    return word == word[::-1]
    result = is_palindrome("racecar")
    print(result)

#Question number 22
#Filtering by Condition: Create a function filter_evens(numbers) that takes a list of integers as an argument. It should return a new list containing only the numbers that are strictly even.

def filter_evens(numbers):
    evens = []
    for num in numbers:
        if num % 2 == 0:
            even.append(num)
            return evens
        result = filter_evens([1, 2, 3, 4, 5, 6])
        print(result)

#Question number 23
#Multiple Return Values: Write a function get_extremes(numbers) that returns two integers: the lowest number and the highest number from a given list. Unpack the returned values into two separate variables (lowest, highest) and print them.
def get_extremes(numbers):
    lowest = numbers[0]
    highest = numbers[0]
    for num in numbers:
        if num < lowest:
            lowest = num
        if num > highest:
            highest = num
    return lowest, highest
nums = [10, 3, 25, 7, 1, 18]
lowest, highest = get_extremes(nums)
print(f"Lowest: {lowest}")
print(f"Highest: {highest}")

#Question number 24
#Cross-Array Iteration: Define a function find_differences(list1, list2) that iterates through two arrays and returns a new list containing only the elements that exist in list1 but do not exist in list2.
def find_differences(list1, list2):
    result = []
    for item in list1:
        if item not in list2:
            result.append(item)
    return result

list1 = [1, 2, 3, 4, 5]
list2 = [2, 4]

output = find_differences(list1, list2)
print(output)

#Question number 25
#Default Parameters: Create a function calculate_total(subtotal, tax_rate=0.07) that returns the final price after tax. Call it once using the default tax rate, and once providing a custom tax rate of 0.10 (10%).
def calculate_total(subtotal, tax_rate = 0.07):
    return subtotal  + (subtotal + tax_rate)
    total1 = calculate_total(100)
    total2 = calculate_total(100 , 0.10)
    print(f"Total with default tax (7%): {total1}")
    print(f"Total with custom tax (10%): {total2}")

#Question number 26
#Custom Aggregation (*args): Write a function multiply_all(*args) that takes any number of numeric arguments. Use a loop to iterate through them, multiply them all together, and return the final product.
def multiply_all(*args):
    product = 1
    for num in args:
        product *= num
    return product

result = multiply_all(2,3,4)
print(result)

#Question number 27
#Configuration Output (**kwargs): Define a function build_user_profile(**kwargs) that accepts arbitrary keyword arguments (e.g., age=30, location="New York", occupation="Engineer"). Iterate through the kwargs and print each profile detail using an f-string: "User's [key] is set to [value]".
def build_user_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"User's {key} is set to {value}")
build_user_profile(age=30, location="New York", occupation="Engineer")

#Question number 28
#Combining *args and Math: Write a function add_bonus(bonus_amount, *salaries). The function should add the bonus_amount to every number provided in *args and return a new list containing the updated salaries.
def add_bonus(bonus_amount,*salaries):
    updated_salaries = []
    for salary in salaries:
        uppdate_salaries.append(salary + bonus_amount)
        return updated_salaries
        result =add_bonus(1000,20000,30000,40000)
        print(result)

#Question number 29
#Nested Dictionary Builder (**kwargs): Create a function create_vehicle(make, model, **features). The function should return a dictionary containing "make", "model", and a nested "features" dictionary that dynamically holds all the extra keyword arguments provided (like color="Red", sunroof=True).
def create_vehicle(make,model,**features):
    vehicle = {
        "make":make,
        "model":model,
        "features": features
            }
    return vehicle

    car = create_vehicle(
                "hyundai",
                "scorpio",
                color = "black",
                sunroof = True,
                mileage = 15000
            )
    print(car)

#Question number 30
def generate_report(title, *sections, **metadata):
    print(f"{title}")
    print("-" * len(title))
    
    for section in sections:
        print(f"- {section}")

    print("\nReport Metadata:")
    for key, value in metadata.items():
        print(f"{key.upper()}: {value}")
        generate_report(
    "Annual Report",
    "Introduction",
    "Financial Overview",
    "Conclusion",
    author="Jane Doe",
    date="2024-01-01"
)

