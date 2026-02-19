
import random
print('''
Welcome to 'whose wallet?'
You will give me a list of names,and i will pick a person to pay ''')      

names = input("If you ready,enter the names separated by a comma:\n")
Names = names.split(", ")

print(Names)
lenght_names = len(Names) -1
pay = random.randint(0,lenght_names)
random_person = Names[pay]
print("Please ask {pay} to take his wallet out,dinner is on him")



