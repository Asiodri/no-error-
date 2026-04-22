num = int(input("Введите число"))
flag = False
if num % 2 == 0:
   print("Число четное")
   flag = True
else:
 print("число нечетное")
name = str(input("Введите свое имя"))
if flag == True:
 end_message = "четное"
else:
 end_message = "не четное"
print(name,"ввел", end_message)