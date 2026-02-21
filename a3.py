print("Enter marks obtained in 4 subjects:")
math = int(input("math:"))
art = int(input("art:"))
history = int(input("history:"))
english = int(input("english:"))

sum = math+english+art+history
print("sum of all these subjects",sum)

perc = (sum/400)*100

print(end= "percentage mark = ")
print(perc)