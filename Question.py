#1
a=int(input("First numbe: "))
b=int(input("Second numbe: "))
c=int(input("Third numbe: "))
if a>b and a>c:
    print("First number is largest.")
elif b>a and b>c:
    print("Second number is largest.")
if c>b and c>a:
    print("Third number is largest.")
else:
    print("Draw")

#2
months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
for i in range(len(months)):
    print(months[i])


# 3 swap two varaibles
a= 5
b='akhil'
a,b = b,a

print(a)
print(b)

#4
age =int(input("Enter your age: "))
member =input("Do you have membership card(yes/no): ").lower()
if age>=12 and age<=60:
    print('Cost for ticket: Rs 200')
if age>=12 and age<=60 and member=='yes':
    print('Cost for ticket: Rs 150')
elif age<12 and age>=2:
    print('The ticket is free.')
    
elif age>60 and age<100:
    print('Cost for ticket: Rs 100')
    
else:
    print("Invaild age.")   

#5
usage = int(input('Enter your unit: '))
if usage < 100 and usage>=1:
    cost = usage*5
    print(cost,"Units")
elif usage>=100 and usage<=300:#258
     fist100= usage-100
     cost = (fist100*8)+(100*5)
     print(cost,"Units")
elif usage>300:#699
    fist100= usage-100     #100 
    next200=fist100-200   #200
    cost = (100*5)+(200*8)+(next200*10)
    print(cost,"Units")


#6
p1=input("rock, paper, or scissors:")
p2=input("rock, paper, or scissors:")

if p1 =='rock' and p2=='scissors':
    print("Player one wins.")
elif p1 =='rock' and p2=='paper':
    print('Player two wins.')

elif p1 =='paper' and p2=='rock':
    print('Player one wins.')
elif p1 =='paper' and p2=='scissors':
    print('Player one wins.')
elif p1 =='scissors' and p2=='rock':
    print('Player two wins.')
elif p1 =='scissors' and p2=='paper':
    print('Player one wins.')
else:
    print('draw')


#7
a = int(input("Enter students in class A: "))
b = int(input("Enter students in class B: "))
c = int(input("Enter students in class C: "))
desks_a = (a + 1) // 2
desks_b = (b + 1) // 2
desks_c = (c + 1) // 2

total_desks = desks_a + desks_b + desks_c

print("Minimum desks needed:", total_desks)


# Q8  
import random
lift = random.randint(1,5)

person = int(input("Press the button in which floor you are in:(1-5):"))
if person==1 and lift>1:
    print(f"The lift goes down. The lift was at floor {lift}")

    
if person==2:
    if lift==1:
        print(f"The lift goes up. The lift was at floor {lift}")
    elif lift>2:
        print(f"The lift goes down. The lift was at floor {lift}")
    else:
        print("Lift is on your floor.")   

if person==3:
    if lift<3:
        print(f"The lift goes up. The lift was at floor {lift}")
    elif lift>3:
        print(f"The lift goes down. The lift was at floor {lift}")
    else:
        print("Lift is on your floor.")   

if person==4:
    if lift<4:
        print(f"The lift goes up. The lift was at floor {lift}")
    elif lift>4:
        print(f"The lift goes down. The lift was at floor {lift}")
    else:
        print("Lift is on your floor.")   
    
if person==5:
    if lift<5:
        print(f"The lift goes up. The lift was at floor {lift}")
    else:
        print("Lift is on your floor.")   
    


# 9. 
n = int(input("Enter a number: "))
if n>0:
    print("The number is positive.")
    if n%2==0:
        print('The number is even.')
    else:
        print("The number is odd.")
else:
    print("It is a negative number.")



# 10.
n = int(input('enter:'))
n1 = int(input('enter:'))
if n==n1:
    if n >0:
        print("positive")

    elif n<0:
        print('negative')
    else:
        print('zero')
elif n>n1:
    print(f"{n} is greater than {n1}")
else:
    print(f"{n1} is greater than {n}")


# 11.
n = int(input('enter:'))
if n%3==0 and n%5==0:
    print("Fizz Buzz")
elif n%3==0:
    print("Fizz")
elif n%5==0:
    print('Buzz')
else:
    print(n)

# 12.
import random
num = random.randint(0, 5)
print("Random number:", num)   
if num == 0:
    print('Flamingos turn pink from eating shrimp.')
elif num == 1:
    print("The only food that doesn't spoil is honey.")
elif num == 2:
    print('Shrimp can only swim backwards.')
elif num == 3:
    print("A taste bud's life span is about 10 days.")
elif num == 4:
    print('It is impossible to sneeze while sleeping.')
else:   # num == 5
    print('It is illegal to sing off-key in North Carolina.')


# 13. 
total = int(input("Enter your total purchase: "))
member=(input('is member: (True or False): '))

if total > 1000 and member=='true':
    dis = (total*20)/100
    final = total - dis
    print(f'Final amount after 20% discount is ({final}')
elif total > 1000:
    dis = (total*10)/100
    final = total-dis
    print(f'Final amount after 10% discount is {final}')
else:
    print(f'Final amount is {total}')


# 14.
earth_weight = float(input("Enter your Earth weight: "))
planet = int(input("Enter planet number (1-7): "))

if planet == 1:
    new_weight = earth_weight * 0.38
    print("Your weight on Mercury is:", new_weight)

elif planet == 2:
    new_weight = earth_weight * 0.91
    print("Your weight on Venus is:", new_weight)

elif planet == 3:
    new_weight = earth_weight * 0.38
    print("Your weight on Mars is:", new_weight)

elif planet == 4:
    new_weight = earth_weight * 2.53
    print("Your weight on Jupiter is:", new_weight)

elif planet == 5:
    new_weight = earth_weight * 1.07
    print("Your weight on Saturn is:", new_weight)

elif planet == 6:
    new_weight = earth_weight * 0.89
    print("Your weight on Uranus is:", new_weight)

elif planet == 7:
    new_weight = earth_weight * 1.14
    print("Your weight on Neptune is:", new_weight)

else:
    print("Invalid planet number")

# 15. 
english= int(input('Enter your marks of English:'))
nepali= int(input('Enter your marks of Nepali:'))
maths= int(input('Enter your marks of Maths:'))
computer= int(input('Enter your marks of Computer:'))

total = english + nepali + maths + computer
avg = total/4
print("Total marks: ",total)
print("Average percentage: ",avg)
if avg >= 70 and avg==100:
    print('Grade: Distinction')
elif avg >41 and avg <=60:
    print('Grade: First')
else:
    print("Grade: Fail")


# 16.

cost =int(input("Enter the cost of bike: "))

if cost > 100000:
    tax = (cost*15)/100
    print(tax)
elif cost >50000 and cost<=100000:
    tax = (cost*10)/100
    print(tax)
else:
    tax = (cost*5)/100
    print(tax)

# 17.
salary = float(input("Enter your salary: "))
years = float(input("Enter years of service: "))

if years > 10:
    bonus = salary * 0.10
elif years >= 6:
    bonus = salary * 0.08
else:
    bonus = salary * 0.05

print(f"Your bonus amount is: {bonus}")
print(f"Total salary after bonus: {salary + bonus}")


# 18. 
score = int(input("Enter your subject score: "))
if score>90 and score<=100:
    print("CONGRATULATION!!!!!!!")
elif score>=50 and score<=90:
    print("Improve a bit. You can do it!!")
elif score<=49 and score>=0:
    print("Suggest you on retaking the course.")
else:
    print("Invaild score.")

# 19.
age  = int(input("Enter your age: "))
degree = input("Do you have a degree(yes/no): ")
work= input("Enter your work experience(eg. 2 years or months): ").lower().split()
intwork = int(work[0])
st = work[1]

if age>=18 and degree=='yes':
    if intwork>3 and st=='years':
        print("Highly eligible.")
    elif intwork>=1 and intwork<=3 and st=='years':
        print("Eligible")
    if st =='months' or st=='month':
        print("Under Review.")

# 20.
age =int(input("Enter your age: "))
gender =input("Enter your gender('M', 'F'): ").lower()
days =int(input("Enter your number of days: "))

if age>=30 and age<=40 and gender=='m':
    wage = days*800
    print("Your wage is Rs800 per day which is .",wage)
elif age>=30 and age<=40 and gender=='f':
    print(f"Your wage is Rs850 per day which is {days*850}.")
elif age>=18 and age<30 and gender=='m':
    print(f"Your wage is Rs700 per day which is {days*700}.")
elif age>=18 and age<30 and gender=='f':
    print(f"Your wage is Rs750 per day which is {days*750}.")
else:
    print("Invaild")

# 21.
is_vaild = True
initial_balance = 50000
pin = 123

ask = int(input("Enter your ATM pin: "))

if ask == pin:
    while True:
        print("\n1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")

        req = int(input("Enter your request (1, 2, or 3): "))

        
        if req not in [1, 2, 3]:
            print("Select your REQUEST correctly!!")
            continue

        
        if req == 1:
            withdraw = int(input(f"How much do you want to withdraw? Current balance: Rs{initial_balance}: "))

            if withdraw > initial_balance:
                print("Insufficient balance!")
            else:
                initial_balance -= withdraw
                print(f"Rs{withdraw} has been deducted from your balance.")
                print(f"Current balance is Rs{initial_balance}.")

        
        elif req == 2:
            print(f"Your current balance is Rs{initial_balance}")

        
        else:
            print("Thank you!")
            break

else:
    print("Invalid pin.")
    print("Try again.")



# 22.
print("Welcome to the Magic Forest")
print()
ask1 =input("Go North or South?: ").lower()

if ask1 =='south':
    print("Game over><")
        

elif ask1 =="north":
    ask2 =input("Cross the river or follow the path?: ").lower()
    if ask2=='cross the river':
        print("Game over><")
    elif ask2 =="follow the path":
        ask3=input("fairy, ogre, or elf: ").lower()
        if ask3== "fairy" or ask3=="ogre":
            print("Game Over>_<")
        elif ask3=="elf":
            print("You Won!!!>____<")
        else:
            print("Invaild")
else:
    print("Invaild")


# 23.
print("Welcome to the Haunted House")

choice1 = input("Do you want to go 'upstairs' or 'downstairs'? ").lower()

if choice1 == "downstairs":
    print("Game Over")

elif choice1 == "upstairs":
    choice2 = input("Do you want to 'enter the room' or 'stay outside'? ").lower()

    if choice2 == "enter the room":
        print("Game Over")

    elif choice2 == "stay outside":
        choice3 = input("Choose: 'ghost', 'vampire', or 'werewolf': ").lower()

        if choice3 == "werewolf":
            print("You Win")
        elif choice3 in ["ghost", "vampire"]:
            print("Game Over")
        else:
            print("Invalid choice")

    else:
        print("Invalid choice")

else:
    print("Invalid choice")
