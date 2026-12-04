grades = []
tedad = int(input("تعداد نمرات را وارد کنید: "))
for i in range(tedad):
    grade = float(input("نمره را وارد کنید: "))
    grades.append(grade)
sum_of_list = sum(grades)
len_of_list = len(grades)
average = sum_of_list / len_of_list
print(round(average, 2))