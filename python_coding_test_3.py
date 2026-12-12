student_score = {"sam": 85,"john": 92, "lily": 78, "mike": 90}
#find the average score of the students
avarage_score = sum(student_score.values()) / len(student_score)
print("The average score of the students is:", avarage_score)
#maxium score of the students
max = max(student_score.values())
print("The maximum score of the students is:", max)
#mimimum score of the students
min = min(student_score.values())
print("The minimum score of the students is:", min)

print("the student with score 85 is:",student_score.get("sam"))
    