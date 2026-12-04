'''BASIC FUNCTION PRACTICE'''

'''1. Write a function that takes a name and age, then displays a sentence about the person.'''
name = "Rahul"
age = 15
def person_info(name, age):
    print("my name is",name,"and I am", age,"year old")
person_info(name, age)

'''2. Write a function that takes a number and returns its last digit.'''
def get_last_digit(number):
    return number % 10

last_digit = get_last_digit(12345)
print(last_digit)

'''3. Write a function that takes a number and returns the sum of its digits.'''
def get_digit_sum(number):
    total = 0
    for digit in str(number):
        total += int(digit)
    return total

digit_sum = get_digit_sum(12345)
print(digit_sum)

'''4. Write a function that takes a number and returns the number with its digits reversed.'''
def reverse_number(number):
    return int(str(number)[::-1])
result = reverse_number(123465)
print('the reversed number is:', result)

'''5. Write a function that checks whether a number is a palindrome.'''

def palindrome(num):
    return str(num) == str(num)[::-1]
result = palindrome(121)
print(result)


#STRING FUNCTIONS

'''6. Write a function that takes a string and returns it in reverse order.'''
def reverse(name):
    return str(name)[::-1]
result = reverse("deepak")
print("The reversed name is:", result)


'''7. Write a function that counts the vowels in a string.'''
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
result = count_vowels("Deepak")
print(result)

'''8. Write a function that checks whether a string contains only digits.'''
def digits(s):
    return s.isdigit()
results = digits("123456")
print(results)

'''9. Write a function that takes a sentence and returns the number of words in it.'''
def word(sentence):
    return len(sentence.split())

result = word("Hello, how are you?")

print(result)

#LIST FUNCTIONS

'''10. Write a function that takes a list and returns its smallest value.'''
def smallest(lst):
    return min(lst)
print(smallest([5, 2, 9, 1, 7]))

'''11. Write a function that takes a list and returns the sum of its positive numbers.'''
def sum_positive(lst):
    return sum(x for x in lst if x > 0)
print(sum_positive([-5, 2, -3, 7, -1, 4]))


'''12. Write a function that counts how many times a given value appears in a list.'''
def count_value(lst, value):
    return lst.count(value)
print(count_value([1, 2, 3, 4, 5], 3))
'''13. Write a function that returns a new list containing only the even numbers from a given list.'''
def even_numbers(lst):
    return [x for x in lst if x % 2 == 0]
print(even_numbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))

'''14. Write a function that takes a list of names and returns the longest name.'''
def longest_name(names):
    return max(names, key=len)
print(longest_name(["Asha", "Ravi", "Meena", "Kiran", "Alexander"]))


#CALCULATION FUNCTIONS

'''15. Write a function that converts a temperature from Celsius to Fahrenheit.'''
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
print(celsius_to_fahrenheit(25))

'''16. Write a function that calculates the area of a circle using its radius.'''
import math
def area_of_circle(radius):
    return math.pi *radius**2
print(area_of_circle(5))

'''17. Write a function that calculates the final price after applying a discount percentage.'''
def final_price(original_price, discount_percentage):
    discount_amount = original_price * discount_percentage / 100
    return original_price - discount_amount
print(final_price(100, 20))

'''18. Write a function that takes a number and returns its multiplication table up to 10.'''

def multiplication_table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
multiplication_table(5)







#LOGIC AND COMBINED FUNCTIONS

'''19. Write a function that checks whether a number is prime.'''
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True






'''20. Create a library fine calculator using functions:
    - One function calculates the fine based on days late.
    - One function displays the fine details.
    - Call both functions for a sample book return.'''
def calculate_fine(days_late):
    fine_per_day = 5  # Assuming a fine of $5 per day
    return days_late * fine_per_day

def display_fine_details(days_late):
    fine = calculate_fine(days_late)
    print(f"Days late: {days_late}")
    print(f"Fine: ${fine}")

# Call both functions for a sample book return
display_fine_details(3)