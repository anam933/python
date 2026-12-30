# # #print h3llo n times
# # # n= int(input("enteryour number : "))
# # # for i in range(n):
# # #     print("hello anam")

# # #ques2  print natural numbers from 1 to n
# # # n=int(input("enter your number : "))
# # # for i in range(1,n+1):
# # #     print(i)


# # #ques3 
# # # n=int(input("enter your number : "))
# # # for i in range(n,0,-1):
# # #     print(i)  

# # #ques4 print multiplication table using formatting string
# # # n=int(input('enter your number for the table : '))
# # # for i in range(1,11):
# # #     print(f"{n} * {i} = {n*i}")
 

# #  #ques4 
# # # a=0
# # # n=int(input("enter your number : "))
# # # for i in range(1,n+1,):
# # #  print(f"{a+i}")

# # #ques4 correctt valaaa
# # # a=0
# # # n=int(input('enter your number : '))
# # # for i in range(1,n+1):
# # #     a=a+i
# # # print(a)

# # #ques 5 print factorial numbers
# # # a=1
# # # n=int(input("enter your number to proceed : "))
# # # for i in range(1,n+1):
# # #     a=a*i
# # # print(a)


# # #ques 6 

# # # num=int(input("enter your numbers : "))
# # # even=0
# # # odd=0
# # # for i in range(1,num+1):
# # #     if(i%2==0):
# # #         even=even+i
# # #     else:
# # #         odd=odd+i
# # # print( "the sum of even number is : ",even)
# # # print("the sum of odd number is : ",odd)
  
# # #ques 7  print all factors numbers 
# # # a=0
# # # n=int(input("enter your number : "))
# # # for i in range(1,n+1):
# # #     if(n%i==0):
# # #         print("the factor of ",n," is  ",i)

# # #ques 8 sum of all factor numbers
# # # sum=0
# # # n=int(input("enter your number : "))
# # # for i in range(1,n+1):
# # #     if(n%i==0):
# # #         sum=sum+i
# # # if(sum==n):
# # #     print("the number is perfect")
# # # else:
# # #     print("the number is not perfect")


# # # print(sum)

# # # a = 10
# # # b = 5
# # # c = 20

# # # print(a > b and c > a)              # Q6
# # # print(a > c or b > 3)               # Q7
# # # print(not (a > b))                  # Q8
# # # print(a > b and b > c)              # Q9
# # # print(not (a < b or c < b))         # Q1


# # # ans1= 10>5 and 20 > 10  
# # #     true and  true ans= True

# # # ans2 5>20 or 5>3
# # #      false or true ans=True

# # # ans3 not(10>5)  ans=False

# # # ans 4 true and false ans= false

# # # ans 5 not(10<5 or 20<5)
# # #           false or false ans=false

# # #   Question ka matlab

# # # User se ek number maango. Phir check karo ki number 1 se 100 ke beech hai ya nahi.

# # # 1 aur 100 bhi allowed hain (“dono included”).
# # # Agar number 1 se 100 ke andar hai, to "Valid" print karo.
# # # Warna (jaise 0, -5, 101, 500) "Invalid" print karo.
   

# # # num=int(input("enter your number : "))
# # # if(num>=1 and num<=100):
# # #     print("your number is valid")
# # # else:
# # #     print("your number is not valid")

# # # User se age aur citizenship ("yes"/"no") lo. 
# # # Agar age 18 ya usse zyada hai and citizenship "yes" hai,
# # #  to "Can vote" print karo.

# # # age=int(input("enter your age : "))
# # # citizenship=input("are you an indian ?? ")
# # # if (age>=18 and citizenship == "yes"):
# # #     print('you can vote')
# # # else:
# # #     print("sorry! you can not vote")

# # # Ek number lo. Agar wo 5 se divisible hai or 7 se divisible hai, 
# # # to "Special" print karo.
# # # num=int(input("enter your number : "))
# # # if( num%5==0 or num%7==0):
# # #     print("special number ")
# # # else:
# # #     print("the  number is not special")


# # # Ek number lo. Agar wo even nahi hai to "Odd"
# # #  print karo (not use karna hai).
# # # num=int(input("enter your number : "))
# # # if not (num%2==0):
# # #     print("the number is odd")
# # # else:
# # #     print("the number is even")

# # # Ek character lo. Agar wo vowel (a, e, i, o, u) 
# # # nahi hai to "Consonant" print karo.

# # # char=input("enter your characters : ").lower()
# # # if not(char== 'a' or char== 'e' or char=='i' or char=='o' or char== 'u'):
# # #     print("the number is consonant")
# # # else:
# # #     print("the number is vowel")


# # # Q2. User se number lo: 0 se kam → "Negative", 0 → "Zero",
# # #  warna "Positive" (elif use karo)
# # # num = int(input("enter number : "))

# # # if num<0:
# # #     print("Negative")
# # # elif num==0:
# # #     print("Zero")
# # # else:
# # #     print("Positive")


# # #Q3. 1 se 20 tak ke odd numbers print karo (loop + if)
# # # for i in range(1,21):
# # #     if not(i%2==0):
# # #         print(i , end= " ")
    
# # # ques 3 type conversion
# # # a=12//5

# # # print(type(a))

# # #ques next strin slicing
# # # a="anam mariya ansari"
# # # print(a[1],a[-1])

# # # Q1. User se number lo aur uska factorial print karo.
# # # Example: 5 → 120

# # # n=int(input("enter your number : ") )
# # # fact=1
# # # for i in range(1,n+1):
# # #     fact=fact*i
# # # print(fact)

# # # a=int(input("enter yoyr number for the factorial : "))
# # # factorial=0
# # # for i in range(1,a+1):
# # #     factorial=factorial+i
# # # print(factorial)

# # #ques -sum of all  n naturals numbers
# # # n=int(input("enter you number : "))
# # # sum=0
# # # for i in range(1,n+1):
# # #     sum=sum+i
# # # print(sum)

# # #ques  factorial from 1 to 5
# # # factorial=1
# # # for i in range(1,6):
# # #     factorial=factorial*i
# # #     print(f"{i}  =  {factorial}")





# # # n=int(input("enter your number : "))
# # # if n <=0:
# # #     print("sorry! the factorial of this number is not possible ")
# # # else:
# # #     fact=1
# # #     for i in range(1,n+1):
# # #         fact=fact*i
# # #     print("the factorial for this number os : " ,fact)

# # #ques 
# # # a=0
# # # while a<100:
# # #     a=a+1
# # # print(a)

# # #ques count from 1 to n
# # # a=int(input("enter your number : "))
# # # i=0
# # # while i<a:
# # #     i=i+1
# # # print(i)

# # #ques sum of first n numbers 
# # # n=int(input("enter your number : "))
# # # i=0
# # # total=0
# # # while i<n:
# # #     i=i+1
# # #     total=total+i
# # # print(total)

# # #ques  print numbers until user press 0
# # # n=int(input("enter your number : "))

# # # while n != 0:
# # #     n=int(input("enter your number : "))
# # # print("byee")
        
# # # i=0
# # # while i < 10:
# # #     i=i+1
# # #     print(i)

# # i=1
# # while i!=10:
# #     print(i)
# #     i=i+1

# # to print odd numbers
# # n=int(input("enter your number : "))
# # i=1
# # while i<=n:
# #     if(i%2!=0):
# #         print(i)
# #     i=i+1


# # n = int(input("enter your number : "))
# # i = 1
# # while i <= n:
# #     if i % 2 != 0:
# #         print(i)
# #     i = i + 1


# # a=int(input("enter your number : "))
# # a=copy
# # while a>0:
# #     a=a%10
# #     a=a//10
    
# # print(copy)
# # i = 1              # 1. Shuruaat
# # while i <= 5:      # 2. Condition (kab tak chalna hai)
# #     print(i)       # kaam
# #     i = i + 1      # 3. Update (aage badhao)
# # i=1
# # while i<=10:
# #     print(i)
# #     i=i+1


# # i=10
# # while i>=1:
# #     print(i)
# #     i=i-1
  
# # n=int(input("enter your number : "))
# # i=1
# # while i<=n:
# #     if(i%2==0):
# #         print("the number is even",i)
# #     i=i+1

# # n=int(input('enter your number : '))
# # i=1
# # while i<=n:
# #     if(i%3==0):
# #         print(i,"is divisible by 3")
# #     i=i+1

# # n=int(input("enter your number : "))
# # i=0
# # sum=0
# # while i <=n:
# #     sum=sum+i
# #     i=i+1
# # print(sum)

# # n=int(input("enter your number : "))

# # i=1
# # while i<=10:
    
# #     print(n,"*",i,"=",n*i)
# #     i=i+1


# fact=1
# i=1
# n=int(input('enter your number : '))
# while i <=n:
#     fact=fact*i
#     i=i+1
# print(fact)

# import random
# guess=int(input("enter a number between 1 to 20 : "))
# secret=random.randint(1,100)
# while guess != secret:
#     guess = int(input("Guess the number (1-10) : "))
#     if guess < secret:
#         print("Too low!")
#     elif guess > secret:
#         print("Too high!")

# print("You got it! 🎉")

# choice=""
# while choice!="exit":
#     n=int(input("enter your first number : "))
#     n1=int(input("enter your second number : "))
#     choose_operator=input("enter your operator : +,-,*,/ =  ")
#     if(choose_operator=='+'):
#         print("the sum of both numbers are : ",n+n1)
#     elif(choose_operator=='-'):
#         print("the sum of both numbers are :",n-n1)
#     elif(choose_operator=='*'):
#         print("the sum of both numbers are :",n*n1)
#     elif(choose_operator=='/'):
#         print("the sum of both numbers are :",n/n1)
#     else:
#         print("you entered a invalid operator")

#     choice=input("enter exit to quit or enter to continue  : ")

# eng=int(input("enter your marks : "))
# hindi=int(input("enter your marks : "))
# maths=int(input('enter your marks : '))
# computer=int(input("enter your marks : "))
# gk=int(input("enter your marks : "))
# marks=eng+hindi+maths+computer+gk
# if(marks>90 and marks<100):
#     print("grade A")
# elif(marks>80 and marks<90):
#     print("grade B")
# elif(marks>70 and marks<80):
#     print("grade C")
# elif(marks>60 and marks<70):
#     print("grade D")
# elif(marks>50 and marks<60):
#     print("grade E")
# else:
#     print("grade F")

# percentage=marks/500*100
# print("the percentage is :",percentage,"total marks obtained :",marks)


import random
secret=random.choice(["r","p","s"])
while user!="exit":
    choose=input("choose your sign r,p,s : ")
    if(choose=)

