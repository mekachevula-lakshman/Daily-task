'''PART A — DICTIONARIES'''

'''1. Store Raju's name, age 24, and marks 85 in a dictionary. Display
   his marks using the key "marks".'''
raju = {"name": "Raju", "age": 24, "marks": 85}
print(f"Raju's marks: {raju['marks']}")


'''2. Create a dictionary with Anita's name and marks 90. Use get()
   to read her section. Display "Section not assigned" if the key
   is missing.'''
anita = {"name": "Anita", "marks": 90}
print(f"Anita's section: {anita.get('section', 'Section not assigned')}")

'''3. Create a dictionary with Meena's name, age 21, and marks 88.
   Display the keys, values, and key–value pairs separately using
   keys(), values(), and items().'''
meena = {"name": "Meena", "age": 21, "marks": 88}
print(f"Keys: {list(meena.keys())}")
print(f"Values: {list(meena.values())}")
print(f"Key-Value pairs: {list(meena.items())}")

'''4. Create a dictionary with Arun's name and marks 78. Add a city
   field with the value "Hyderabad" using key assignment. Display
   the dictionary.'''
arun = {"name": "Arun", "marks": 78}
arun["city"] = "Hyderabad"
print(f"Dictionary: {arun}")


'''5. Create a dictionary with Raju's name. Use setdefault() to add
   section A. Call it again for the same key with default section B.
   Display the dictionary after each call.'''
raju = {"name": "Raju"}
raju.setdefault("section", "A")
print(f"Dictionary after first call: {raju}")
raju.setdefault("section", "B")
print(f"Dictionary after second call: {raju}")

'''6. Create a dictionary with Anita's name and marks 82. Change her
   marks to 92 using key assignment. Display the record before
   and after the correction.'''
anita = {"name": "Anita", "marks": 82}
print(f"Record before correction: {anita}")
anita["marks"] = 92
print(f"Record after correction: {anita}")

'''7. Create a dictionary with Meena's name and marks 88. Use one call
   to update() to change her marks to 95 and add section B. Display
   the result.'''
meena = {"name": "Meena", "marks": 88}
meena.update({"marks": 95, "section": "B"})
print(f"Updated record: {meena}")

'''8. Delete the section entry using del. Display the remaining record.'''
del meena["section"]
print(f"Record after deleting section: {meena}")

'''9. Remove the marks entry using pop(). Display the returned value
   and the remaining record.'''
removed_value = meena.pop("marks")
print(f"Removed value: {removed_value}")
print(f"Record after removing marks: {meena}")

'''10. Use popitem() once. Display the returned pair and the remaining
    record.'''
removed_pair = meena.popitem()
print(f"Removed pair: {removed_pair}")
print(f"Record after popitem(): {meena}")

'''11. Empty the dictionary using clear(). Display the dictionary
    and its length.'''
meena.clear()
print(f"Cleared dictionary: {meena}")
print(f"Length of cleared dictionary: {len(meena)}")

'''12. Store Raju, Anita, Raju, Arun, and Anita in a list. Convert it
    to a set. Display the number of registrations in the list and
    the number of unique names in the set.'''
registrations = ["Raju", "Anita", "Raju", "Arun", "Anita"]
unique_names = set(registrations)
print(f"Number of registrations in the list: {len(registrations)}")
print(f"Number of unique names in the set: {len(unique_names)}")

'''13. Create an empty set. Use add() to add Kiran twice. Display how
    many values the set contains.'''
kiran_set = set()
kiran_set.add("Kiran")
kiran_set.add("Kiran")
print(f"Number of values in the set: {len(kiran_set)}")

'''14. Create a set with Raju, Anita, and Arun. Display whether Anita
    is present and whether Meena is present.'''
names_set = {"Raju", "Anita", "Arun"}
print(f"Is Anita present? {'Anita' in names_set}")
print(f"Is Meena present? {'Meena' in names_set}")

'''15. Start with a set containing Raju and Anita. Use update() to add
    Meena, John, and Raju in one call. Display the resulting set
    and its length'''
names_set = {"Raju", "Anita"}
names_set.update({"Meena", "John", "Raju"})
print(f"Resulting set: {names_set}")
print(f"Length of the set: {len(names_set)}")

'''16. A set contains Raju, Anita, and Arun. Correct Arun to Varun.
    Display whether Arun and Varun are present after the correction.'''
names_set = {"Raju", "Anita", "Arun"}
names_set.remove("Arun")
names_set.add("Varun")
print(f"Is Arun present? {'Arun' in names_set}")
print(f"Is Varun present? {'Varun' in names_set}")

"""17. Create a set containing pen, pencil, and eraser. Use remove()
    to delete pencil. Display the remaining values.
l. Display the remaining values."""
stationery_set = {"pen", "pencil", "eraser"}
stationery_set.remove("pencil")
print(f"Remaining values: {stationery_set}")

'''18. Create a set containing Delhi, Pune, and Kochi. Use discard()
    with Mumbai. Display the set's length before and after the call.'''
cities_set = {"Delhi", "Pune", "Kochi"}
print(f"Length before discard: {len(cities_set)}")
cities_set.discard("Mumbai")
print(f"Length after discard: {len(cities_set)}")

'''19. Create a set containing notes.txt, report.pdf, and photo.png.
    Use pop() to take out any one file name. Display the returned
    file name and the files still waiting.'''
files_set = {"notes.txt", "report.pdf", "photo.png"}
removed_file = files_set.pop()
print(f"Removed file: {removed_file}")
print(f"Files still waiting: {files_set}")

'''20. Create a set containing red, green, and blue. Use clear()
    and display the set's length.'''
colors_set = {"red", "green", "blue"}
colors_set.clear()
print(f"Length of cleared set: {len(colors_set)}")