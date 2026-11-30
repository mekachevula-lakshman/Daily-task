# Topic 1 — Data Types

"""1. Display the type of each value: -12, 0, 12.0, and the text "-12"."""
print(type(-12))
print(type(0))
print(type(12.0))
print(type("-12"))

"""2. A download took 4.75 seconds. Store the time as a number,
   then store "4.75 seconds" as text. Display the type of each."""
time_as_number = 4.75
time_as_text = "4.75 seconds"
print(type(time_as_number))
print(type(time_as_text))

'''3. Create a complex number with real part 4 and imaginary part -3.
   Display the two parts separately.'''
complex_num = 4 - 3j
print(f"Real part: {complex_num.real}")
print(f"Imaginary part: {complex_num.imag}")

'''4. Store False in a variable and display its type. Assign the text
   "False" to the same variable and display its type again.

Topic 2 — Boolean Values and Comparison Operators'''
bool_var = False
print(type(bool_var))
bool_var = "False"
print(type(bool_var))

'''5. A shop has 8 notebooks in stock, and a customer wants 10.
   Display whether the stock is enough to fill the order.'''
stock = 8
order = 10
print(stock >= order)

'''6. Two boxes each weigh 5 kg. Display whether their weights are
   equal and whether their weights are different.'''
weight1 = 5
weight2 = 5
print(f"Are the weights equal? {weight1 == weight2}")
print(f"Are the weights different? {weight1 != weight2}")

'''7. A file is 12 MB. The upload limit is 12 MB. Display whether the
   file size is within the limit, including the limit itself.'''
file_size = 12
upload_limit = 12
print(f"Is the file size within the limit? {file_size <= upload_limit}")

'''8. Two tasks took 6 seconds and 9 seconds. Display whether the first
   task took less time and whether the second task took more time.

Topic 3 — Sequences: Indexing, Slicing, and Length
'''
task1_time = 6
task2_time = 9
print(f"Did the first task take less time? {task1_time < task2_time}")
print(f"Did the second task take more time? {task2_time > task1_time}")

'''9. Store the months May, January, March, and July in that order.
   Display the list and then display the item at index 2.'''
months = ["May", "January", "March", "July"]
print(months)
print(f"The item at index 2 is: {months[2]}")

'''10. Store 45, 60, 75, 90, and 100 in a list. Use a negative index
    to display the second-last value.'''
numbers = [45, 60, 75, 90, 100]
print(f"The second-last value is: {numbers[-2]}")

'''11. Store 12, 24, 36, 48, and 60 in a list. Use a slice to display
    the values from the second through the fourth item.'''
numbers = [12, 24, 36, 48, 60]
print(f"The values from the second through the fourth item are: {numbers[1:4]}")

'''12. Store five city names in a list. Display the number of items
    and a slice containing every city except the first one.'''
cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
print(f"Number of cities: {len(cities)}")
print(f"Cities except the first: {cities[1:5]}")

'''13. Use the file name "report.pdf". Display the part before the dot
    and the three letters after the dot using slices.'''
file_name = "report.pdf"
print(f"Part before the dot: {file_name[0:5]}")
print(f"Three letters after the dot: {file_name[6:9]}")

'''14. Store "weekly" and "report" as separate strings. Join them with
    a hyphen between them and display the result.'''
weekly = "weekly"
report = "report"
print(f"Joined string: {weekly}-{report}")

"""15. Use the text "The room is blue". Replace "blue" with "green".
    Save the result separately and display both strings."""
original_text = "The room is blue"
modified_text = original_text.replace("blue", "green")
print(f"Original text: {original_text}")
print(f"Modified text: {modified_text}")

'''16. Start with the text "cat dog cat". Replace every "cat" with
    "bird" and display the result.'''
text = "cat dog cat"
new_text = text.replace("cat", "bird")
print(f"Modified text: {new_text}")

'''17. Use the text "internship". Display its second-last character
    and its total number of characters.
'''
text = "internship"
print(f"Second-last character: {text[-2]}")
print(f"Total number of characters: {len(text)}")

'''18. Create a list containing "notes.txt" and "report.pdf". Add
    "photo.png" at the end and display the resulting list.'''
file_list = ["notes.txt", "report.pdf"]
file_list.append("photo.png")
print(f"Resulting list: {file_list}")

'''19. A queue contains Neha, Kiran, and Asha, in that order.
    Insert Dev before Kiran and display the resulting queue.'''
queue = ["Neha", "Kiran", "Asha"]
queue.insert(1, "Dev")
print(f"Resulting queue: {queue}")

'''20. One list contains Monday and Tuesday. A second list contains
    Wednesday and Thursday. Add the days from the second list to
    the end of the first as separate items in one operation.'''
list1 = ["Monday", "Tuesday"]
list2 = ["Wednesday", "Thursday"]
list1.extend(list2)
print(f"Combined list: {list1}")

'''21. A list contains tea, coffee, tea, and juice. Find the first
    index of tea and count how many times tea appears.'''
drinks = ["tea", "coffee", "tea", "juice"]
first_index = drinks.index("tea")
count = drinks.count("tea")
print(f"First index of tea: {first_index}")
print(f"Count of tea: {count}")

'''22. A list contains the marks 72, 58, and 86. Correct 58 to 68 by
    its position and display the list.'''
marks = [72, 58, 86]
marks[1] = 68
print(f"Updated list: {marks}")

'''23. Store 42, 17, 35, and 60 in a list. Sort it from lowest to
    highest and display it. Reverse that sorted list and display it.'''
numbers = [42, 17, 35, 60]
numbers.sort()
print(f"Sorted list: {numbers}")
numbers.reverse()
print(f"Reversed sorted list: {numbers}")

'''24. A shopping list contains milk, bread, milk, and eggs. Remove
    only the first milk by value and display what remains.'''
shopping_list = ["milk", "bread", "milk", "eggs"]
shopping_list.remove("milk")
print(f"Shopping list after removing first milk: {shopping_list}")

'''25. Store Delhi, Pune, and Kochi in a list. Remove the first city
    and display both the removed city and the remaining list.'''
cities = ["Delhi", "Pune", "Kochi"]
removed_city = cities.pop(0)
print(f"Removed city: {removed_city}")
print(f"Remaining cities: {cities}")

'''26. Store red, blue, green, and yellow in a list. Delete the two
    middle colours using one del statement and display the list.'''
colors = ["red", "blue", "green", "yellow"]
del colors[1:3]
print(f"List after deleting middle colours: {colors}")

'''27. Store three file names in a list. Use clear() to empty it,
    then display the empty list and its length.'''
file_list = ["notes.txt", "report.pdf", "photo.png"]
file_list.clear()
print(f"Empty list: {file_list}")
print(f"Length of empty list: {len(file_list)}")

'''28. Store the screen dimensions 1280 and 720 in a tuple. Display
    its type, the height using a negative index, and its length.'''
screen_dimensions = (1280, 720)
print(f"Type: {type(screen_dimensions)}")
print(f"Height: {screen_dimensions[-1]}")
print(f"Length: {len(screen_dimensions)}")

'''29. Store 12, 15, 12, and 18 in a tuple. Display a slice containing
    the middle two values. Find the first index of 12 and count
    how many times it appears.'''
numbers = (12, 15, 12, 18)
print(f"Middle two values: {numbers[1:3]}")
first_index = numbers.index(12)
count = numbers.count(12)
print(f"First index of 12: {first_index}")
print(f"Count of 12: {count}")

'''30. Create a one-item tuple containing "Monday". Display the tuple
    and its type.'''
one_item_tuple = ("Monday",)
print(f"Tuple: {one_item_tuple}")
print(f"Type: {type(one_item_tuple)}")

'''31. Store the coordinates 5, 8, and 12 in a tuple. Make a new
    tuple with the middle value changed to 10. Keep the other
    entries in the same order and display both tuples.'''
coordinates = (5, 8, 12)
new_coordinates = (coordinates[0], 10, coordinates[2])
print(f"Original tuple: {coordinates}")
print(f"New tuple: {new_coordinates}")
