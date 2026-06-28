student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]

#print(max(student_scores))
max_score = student_scores[0]
for n in student_scores:
    if n > max_score:
        max_score = n

print(max_score)

