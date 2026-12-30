# # # a = [4, 8, 15, 16, 2]
# # # (a.append(32))
# # # print(a)

# # #a=[12,23,34,45]

# # # a.pop()
# # # a.insert(2,343)
# # # a.remove(12)
# # # print(a)


# # # a = [4, 8, 15, 16, 23, 42,42,42,42]
# # # print(max(a))
# # # print(min(a))
# # # print(sum(a))
# # # print(a.count(42))

# # # tasks = []

# # # while True:
# # #     print("\n1. Add task")
# # #     print("2. Show tasks")
# # #     print("3. Remove task")
# # #     print("4. Exit")
# # #     choice = input("Choose : ")

# # #     if choice == "1":
# # #         t = input("Enter task : ")
# # #         tasks.append(t)
# # #         print("Added!")
# # #     elif choice == "2":
# # #         if len(tasks) == 0:
# # #             print("No tasks yet")
# # #         else:
# # #             for i in range(len(tasks)):
# # #                 print(i + 1, ".", tasks[i])
# # #     elif choice == "3":
# # #         t = input("Which task to remove : ")
# # #         if t in tasks:
# # #             tasks.remove(t)
# # #             print("Removed!")
# # #         else:
# # #             print("Task not found")
# # #     elif choice == "4":
# # #         print("Bye!")
# # #         break
# # #     else:
# # #         print("Invalid choice")


# # # age =int(input('enter your age : '))

# # # if age >= 18:
# # #     print("Adult")
# # #     if age >= 60:
# # #         print("Senior citizen")
# # #     else:
# # #         print("Not senior")
# # # else:
# # #     print("Minor")



# # # User se marks lo (0 se 100). Phir:

# # # Agar marks 40 ya usse zyada hain, to "Pass" print karo, aur uske andar check karo: agar marks 90 ya usse zyada hain to "With Distinction" bhi print karo.
# # # Warna "Fail" print karo.

# # #for loop se 
# # # for i in range(5):
# # #     marks=int(input("enter yoyr marks : "))
# # #     if(marks>=40):
# # #         print("passs")
# # #         if(marks>=80):
# # #             print("with distinction")
# # #         else:
# # #           print("not distinction")
# # #     else:
# # #         print("you are fail")
# # # print('the loop is ended')



# # # text=input("enter your marks : ")
# # # while text!= 'exit':
# # #     marks=int(text)
# # #     if(marks>=40):
# # #             print("passs")
# # #             if(marks>=80):
# # #                 print("with distinction")
# # #             else:
# # #                 print("not distinction")
# # #     else:
# # #         print("you are fail")
# # #     text=input("enter your marks : ")
# # # print("okay the loops has ended ")


# # # text=input("enter your marks : ").lower()
# # # count=0
# # # while text!= 'exit':
# # #     marks=int(text)
# # #     if marks < 0 or marks > 100:
# # #         print("invalid marks")
# # #     elif marks >= 40:       
# # #         count=count+1
# # #         print("passs")
# # #         if(marks>=80):
# # #             print("with distinction")
# # #         else:
# # #             print("not distinction")
# # #     else:
# # #         print("you are fail")
# # #     text=input("enter your marks : ").lower()
# # # print("total passed students are : ",count)
# # # print("okay the loops has ended ")



# # text = input("enter your marks : ").lower()
# # marks_list = []
# # count = 0

# # while text != "exit":
# #     marks = int(text)

# #     if marks < 0 or marks > 100:
# #         print("invalid marks")
# #     else:
# #         marks_list.append(marks)
# #         if marks >= 40:
# #             count = count + 1
# #             print("pass")
# #         else:
# #             print("fail")

# #     text = input("enter your marks : ").lower()

# # if len(marks_list) > 0:
# #     print("Average :", sum(marks_list) / len(marks_list))
# #     print("Highest :", max(marks_list))
# #     print("Lowest :", min(marks_list))
# # else:
# #     print("No marks entered")



# # item=[]
# # price=[]

# # name_of_item=input("Enter name of item : ").lower()
# # price_of_item=int(input('enter the price of the item : '))
# # while name_of_item!='exit':
# #     name_of_item=item.append(name_of_item) 
# #     price_of_item=price.append(price_of_item) 
# #     sum=sum(price) 
# # print(item)
# # print(price)
# # print(sum)




# # items = []
# # prices = []

# # name = input("enter item (or done) : ").lower()

# # while name != "done":
# #     price = int(input("enter price : "))
# #     items.append(name)
# #     prices.append(price)
# #     name = input("enter item (or done) : ").lower()

# # total = sum(prices)
# # print("Items :", items)
# # print("Total items :", len(items))
# # print("Total bill :", total)

# # if total > 500:
# #     print("Free delivery")
# # else:
# #     print("Delivery charge: 40")

# # n=[10,20,-4,-8,70,-9,44,6,8,3,5,6,8]
# # for i in n:
# #     if i>0:
# #         print("these are positive numbers")
# #     else:
# #         print("these are negative numbers")


# l=[1,2,3,4,5,6,7,8,9,0,-1,-2,-3,4,5,6,-6-6,]
# pos=[]
# neg=[]
# for i in l:
#     if(i>=0):
#        pos.append(i)
#     else:
#         neg.append(i)
# print("your positive numbers are : ",pos)
# print("your negative numbers are : ",neg)

# l=[10,20,30,40]
# sum=0
# for i in l:
#     sum=sum+i 
#     avg=sum/len(l)
# print("the sum of the given list is =",sum,"\nthe average of given list is \b",avg)

# l=[10,0,40,9,90,95,54]
# greatest=l[0]
# for i in l:
#     if i>greatest:
#         greatest=i
# print("the greatest number is ",greatest)



# l=[10,20,3,45,66,78,80]
# greatest=l[0]
# second_largest=l[0]
# for i in l:
#     if i>greatest:
#         second_largest=greatest
#         greatest=i
# if i>second_largest
# second_largest=i 
# print("the seond largest number is : ",second_largest)


# l=[12, 5, 8, 20, 3] 
# sum=0
# average=0
# for i in l:
#     sum=sum+i
#     average=sum/len(l)
# print("the sum of the given list are :",sum,"\nthe average of the given list are :",average)


# l=[12,5,8,20,3]
# greatest=l[0]
# for i in l:
#     if i>greatest:
#         greatest=i
# print("the greatest number is : ",greatest)

# l=[12,5,8,20,3]
# even=[]
# for i in l:
#     if i%2==0:
#         even.append(i)
# print("the even  numbers are : ",even)

# l=[]
# r=[]
# for i in range(5):
#     n=int(input("enter your numbers : "))
#     l.append(n)
#     r=l[::-1]
# print("your list is : ",l,"\n and reversed order is : ",r)

# l=[2,2,2,2,2,2,2,2,24,5,6,7,8,9,3,2]
# n=int(input("enter your number : "))
# count=[]
# for x in l:
#     if x==n:
#         count=count+1
# print(count)



# a = [1, 2]
# a.append(3)
# a = a + [4]
# a.extend([5, 6])
# print(a)           # Q1
# print(len(a))      # Q2


# l = [10, 20, 30]
# a = 0
# b = 0
# for x in l:
#     a = a + 1
#     b = b + x
# print(a, b)


# a=[10,20,30,40,50]
# b=[20,30,40,67,54]
# for i in a:
#     if i in b:
#         print(i)


# c = ["A", "B", "C"]
# v = [5,3, 9, 2]
# print(c.index("C"))        # Q1
# print(max(v))              # Q2
# print(v.index(max(v)))     # Q3


# candidates = ["A", "B", "C"]
# votes = [0, 0, 0]

# while True:
#     vote = input("vote for A, B, C (or exit) : ").upper()

#     if vote == "EXIT":
#         break
#     elif vote in candidates:
#         index = candidates.index(vote)
#         votes[index] = votes[index] + 1
#     else:
#         print("please enter a valid option: A, B, C or exit")

# for i in range(len(candidates)):
#     print(candidates[i], ":", votes[i])

# winner = candidates[votes.index(max(votes))]
# print("Winner :", winner)


marks_list = []
passed = 0

text = input("enter marks (type exit to stop) : ").lower()

while text != "exit":
    marks = int(text)

    if marks < 0 or marks > 100:
        print("invalid marks")
    else:
        marks_list.append(marks)
        if marks >= 40:
            passed = passed + 1
            print("pass")
        else:
            print("fail")

    text = input("enter marks (type exit to stop) : ").lower()

if len(marks_list) > 0:
    print("Total students :", len(marks_list))
    print("Passed :", passed)
    print("Failed :", len(marks_list) - passed)
    print("Average :", sum(marks_list) / len(marks_list))
    print("Highest :", max(marks_list))
    print("Lowest :", min(marks_list))
else:
    print("No marks entered")