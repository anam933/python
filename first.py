#Ek program likho: user se number lo aur batao wo even hai ya odd.




# num=int(input("enter your number :"))
# if(num%2==0):
#     print("number is even")
# else:
#     print("the number is odd")

# QUES 2User se marks lo aur grade print karo:

# User se marks lo aur grade print karo:

# 90 ya usse zyada: A grade
# 60 ya usse zyada: B grade
# baaki: Fail


# marks= int(input("enter your marks : "))
# if(marks>=90):
#     print("you are passed with Grade A")
# elif(marks>=60):
#     print("your are passed with grade B")
# elif(marks>=37):
#     print("you are passed with grade C")
# else:
#     print("you are fail")

 #ques 3
# a=30
# if(a>10):
#     print("abc")
# elif(a>20):
#     print("Y")
# else:
#     print("Z")



#Q4. User se do numbers lo aur batao kaun sa bada hai (ya dono barabar hain).
# num1=int(input("enter your first number : "))
# num2=int(input("enter your second number : "))
# if(num1>num2):
#     print("num1 is greater than num2")
# elif(num2>num1):
#     print("num2 is greater than num1")
# else:
#     print("both numbers arwe equal to each other")



# a = 10
# if a > 5:
#     print("X")
# if a > 8:
#     print("Y")
# else:
#     print("Z")

#Q5. User se ek number lo aur batao wo positive hai, negative hai ya zero.
# a=int(input("enter your number : "))
# if(a>0):
#     print("the number is positive")
# elif(a<0):
#     print("the number is negative")
# else:
#     print("the number is zero")

#q6 Q6. (Thoda tough) User se year lo aur batao wo leap year hai ya nahi.
#Hint: leap year 4 se divisible hota hai, lekin 100 se divisible ho toh sirf tab leap jab 400 se bhi divisible ho. (2000 leap tha, 1900 nahi.)
year=int(input("enter your year : "))
if(year%400==0):
    print("Leap Year")
elif(year%100==0):
    print("Not a Leap Year")
elif(year%4==0):
    print("Leap Year")
else:
    print("Not a Leap Year")