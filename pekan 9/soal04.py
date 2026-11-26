students = input().split()
submitted = input ().split()

students_set = set(students)
submitted_set = set(submitted)

submitted_count = len(submitted_set)
not_submitted = students_set - submitted_set

print("Submitted:", submitted_count)
print("not submitted:", len(not_submitted))

for student in students:
    if student not in submitted_set:
        print(student)