'''TOPICS-OPERATORS AND CONDITIONAL STATEMENTS'''

'''1. Store **72** as a student’s marks and display it. Assign **75** to the same variable and display it again.
'''
marks = 72
print(marks)
marks = 75
print(marks)

'''2.A student answered **8** questions correctly and earned **4** marks per correct answer. Add **5** bonus marks, subtract a **2**-mark penalty, and display the final score.
'''
correct_answers = 8
marks_per_answer = 4
bonus_marks = 5
penalty_marks = 2

total_marks = correct_answers * marks_per_answer
final_score = total_marks + bonus_marks - penalty_marks
print(final_score)

'''There are **23** chocolates, and each packet holds **5**. Use `/`, `//`, and `%` to display how many packets’ worth you have, how many complete packets you can fill, and how many chocolates are left.
'''
total_chocolates = 23
chocolates_per_packet = 5

total_packets = total_chocolates / chocolates_per_packet
complete_packets = total_chocolates // chocolates_per_packet
remaining_chocolates = total_chocolates % chocolates_per_packet

print("Total packets' worth:", total_packets)
print("Complete packets:", complete_packets)
print("Remaining chocolates:", remaining_chocolates)

'''4. A square has a side length of **6**. Use the power operator to calculate and display its area.
'''
side_length = 6
area = side_length ** 2
print("Area of the square:", area)

'''5. A certificate requires at least **40 marks** and **75% attendance**. Use `and` to check whether a student with **72 marks** and **70% attendance** qualifies. Run it again with **75% attendance**.
'''
marks = 72
attendance = 70
qualifies = marks >= 40 and attendance >= 75
print("Does the student qualify?", qualifies)

marks = 72
attendance = 75
qualifies = marks >= 40 and attendance >= 75
print("Does the student qualify?", qualifies)

'''6. A practice session is open to students who score at least **80** on either of two tests. Use `or` to check whether a student who scored **75** and **85** can join.
'''
test1_score = 75
test2_score = 85
can_join = test1_score >= 80 or test2_score >= 80
print("Can the student join?", can_join)

'''7. Store `False` in a variable called `submitted`. Use `not` to display whether the assignment is pending. Change `submitted` to `True` and run it again.
'''
submitted = False
print("Is the assignment pending?", not submitted)
submitted = True
print("Is the assignment pending?", not submitted)

'''8. A workshop list contains **Raju, Anita, and Arun**. Use `in` to check whether **Anita** is registered.'''
workshop_list = ["Raju", "Anita", "Arun"]
print("Is Anita registered?", "Anita" in workshop_list)

'''9. A waiting list contains **Meena** and **John**. Use `not in` to check whether **Varun** is absent from the list.'''
waiting_list = ["Meena", "John"]
print("Is Varun absent from the list?", "Varun" not in waiting_list)

'''10. Create a dictionary with the keys **name**, **age**, and **marks**. Use membership operators to check whether **marks** is a key and whether **section** is absent.'''
Student = {"name": "Anita", "age": 20, "marks": 85}
print("Is 'marks' a key in the dictionary?", "marks" in Student)
print("Is 'section' absent from the dictionary?", "section" not in Student)

'''11. Use `if` to display **“Distinction”** only when the score is at least **80**. Test your program with **85** and **75**.'''
score = 85
if score >= 80:
    print("Distinction")

score = 75
if score >= 80:
    print("Distinction")

'''12. Use `if/else` to display **“Passed”** for a score of at least **40** and **“Failed”** otherwise. Test your program with **39** and **40**.
'''
score = 39
if score >= 40:
    print("Passed")
else:
    print("Failed")

score = 40
if score >= 40:
    print("Passed")
else:
    print("Failed")

'''13. A certificate requires at least **40 marks** and **75% attendance**. Use `if/else` and `and` to display **“Eligible”** or **“Not eligible”** for a student with **65 marks** and **74% attendance**. Run it again with **75% attendance**.'''
marks = 65
attendance = 74
if marks >= 40 and attendance >= 75:
    print("Eligible")
else:
    print("Not eligible")

marks = 65
attendance = 75
if marks >= 40 and attendance >= 75:
    print("Eligible")
else:
    print("Not eligible")

'''14. A registration list contains **Raju, Ram, and Anita**. Use `if/else` and a membership operator to check for **Meena**. Display **“Registration found”** if she is in the list or **“Registration not found”** otherwise.'''
registration_list = ["Raju", "Ram", "Anita"]
if "Meena" in registration_list:
    print("Registration found")
else:
    print("Registration not found")

'''15. Use `if/elif/else` to display **“Distinction”** for marks of **80 or more**, **“Pass”** for marks from **40 to 79**, and **“Fail”** for marks below **40**. Test **85, 80, 79, 40, and 39**.'''
marks = int(input("Enter marks: "))
if marks >= 80:
    print("Distinction")
elif 40 <= marks < 80:
    print("Pass")
else:
    print("Fail")

'''16. A student scored **38** and received **3** bonus marks. Calculate and display the total. Then display **“Passed”** or **“Failed”** using **40** as the pass mark.
'''
total_marks = 38 + 3
if total_marks >= 40:
    print("Passed")
else:
    print("Failed")

'''17. Use a ternary expression to save **“Pass”** or **“Fail”** based on whether the score is at least **40**. Display the result for a score of **65** and run it again with **35**.
'''
score = 65
result = "Pass" if score >= 40 else "Fail"
print(result)

score = 35
result = "Pass" if score >= 40 else "Fail"
print(result)

'''18. A list contains **Raju** and **Anita**. Use a ternary expression to save **“Registered”** or **“Not registered”** based on whether **Arun** is in the list. Display the saved result.
'''
registration_list = ["Raju", "Anita"]
result = "Registered" if "Arun" in registration_list else "Not registered"
print(result)

'''19. A student can join a workshop if they are **18 or older** or have **parental permission**. Use `if/else` and `or` to check whether a **17-year-old** with permission can join. Run it again without permission.'''
age = 17
has_permission = True
if age >= 18 or has_permission:
    print("Eligible to join")
else:
    print("Not eligible to join")

has_permission = False
if age >= 18 or has_permission:
    print("Eligible to join")
else:
    print("Not eligible to join")

'''20. An assignment has a submission status of `False`. Use `if` and `not` to display **“Please submit your assignment”** when it is pending. Change the status to `True` and run it again.'''
status = False
if not status:
    print("Please submit your assignment")
else:
    print("Assignment submitted")