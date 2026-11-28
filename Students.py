import random

student_count = 100
course_count = 8

ids = []
while len(ids) < student_count:
    sid = random.randint(10000000, 99999999)   
    if sid not in ids:                         
        ids.append(sid)

print('ID         Sum     Average')
print('-' * 30)

for sid in ids:
    grades = []
    for c in range(course_count):
        grades.append(random.randint(0, 20))

    total = sum(grades)
    average = total / course_count

    print(sid, ' ', total, '   ', round(average, 2))