Amount =int(input("please Enter Amount for withdraw:"))
note_1 = Amount//100

note_2 = (Amount%100)//50

note_3 = ((Amount%100)%50)//10

print("notes of 100 pound ", note_1)
print("notes of 50 pound", note_2)
print("notes of 10 pound", note_3)