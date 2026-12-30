#mapping  function practice with basics questions with solution


#question1 =count length of names in list
names=["anam","nishat","azhar","hina","zaid","rizwan","harsh"]
# def number_of_chars(names):
#      return len(names)
# final_obj=map(number_of_chars,names)
# print(list(final_obj))
# print(type(final_obj))

# #question2 using for loop 
# for i in final_obj:
#     print(i)

#question3 sqaure for each element using map

# num=[2,4,5,6,8,7] #read krega
# def square(n):#1  (n ek parameter liye)
#         if n%2!=0: # 
#              pass
#         else:
#             return n*n 

    
# f_obj=map(square,num) #2 kuki map ne square function ko argument le rha h islye    
# print("the square for each and every element is =",list(f_obj))
#read krega
# def square(n):#1  (n ek parameter liye)
#         if n%2!=0: # 
#              pass
#         else:
#             return n*n 

# num=[2] 
# f_obj=square(num) #2 kuki map ne square function ko argument le rha h islye    
# print("the square for each and every element is =",list(f_obj))


# prices = [100, 200, 500, 800, 1200]

# # map() condition ka result (True/False) rakh deta hai, items hataata nahi
# mapped = list(map(lambda p: p > 500, prices))

# # filter() sirf wahi original items rakhta hai jahan condition True ho
# filtered = list(filter(lambda p: p > 500, prices))

# print("map():   ", mapped)    # Output: [False, False, False, True, True]
# print("filter():", filtered)  # Output: [800, 1200]

# Built-in function ke saath map() (input parsing mein bahut kaam aata hai)
# raw_numbers = ["10", "25", "40", "60"]
# numbers = list(map(int, raw_numbers))
# print("Numbers:", numbers)  # Output: [10, 25, 40, 60]

# # Pehle ₹500 se upar wale prices chhaanto (filter), phir unpar 18% GST lagao (map)
# expensive = filter(lambda p: p > 500, raw_numbers)
# final_prices = list(map(lambda p: round(p * 1.18), expensive))
# print("Final prices:", final_prices)  # Output: [944, 1416]


#question of map function using ..next()..iterable method and iterator 


# 1. Iterable: list, str, tuple (apni position yaad nahi rakhte)
# nums = [10, 20, 30]
# text = "Hi"
# pair = (1, 2)

# # Direct next() standard iterables par fail hota hai
# # print(next(nums))  # TypeError: 'list' object is not an iterator
# # print(next(text))  # TypeError: 'str' object is not an iterator

# # 2. Iterator banana: iter() se ya map() se
# nums_iter = iter(nums)                     # list se iterator banaya
# doubled_iter = map(lambda x: x * 2, nums)  # map() seedha iterator deta hai

# # 3. next() ek alag built-in function hai jo agla ek element nikaalta hai
# print(next(nums_iter))     # Output: 10 (position aage badh gayi)
# print(next(nums_iter))     # Output: 20

# print(next(doubled_iter))  # Output: 20
# print(next(doubled_iter))  # Output: 40

# # 4. Iterable ko baar-baar use kar sakte hain
# print(list(nums))          # Output: [10, 20, 30]
# print(list(nums))          # Output: [10, 20, 30]

# # Lekin iterator (doubled_iter) mein sirf bacha hua item milega
# print(list(doubled_iter))  # Output: [60]
# print(list(doubled_iter))  # Output: []


#question :- 

# def apply_tax(price):
#     print(f"  -> apply_tax chala for {price}")
#     return round(price * 1.18)

# prices = [100, 200, 300]

# # Yahan sirf lazy plan bana hai — apply_tax() ek baar bhi nahi chala
# taxed = map(apply_tax, prices)
# print("map() line ho gayi, par calculation abhi start nahi hui!")

# # Jaise hi for loop ne ek-ek item kheencha, apply_tax() ek-ek karke chala
# for final_price in taxed:
#     print("Final price:", final_price)

# # Output:
# # map() line ho gayi, par calculation abhi start nahi hui!
# #   -> apply_tax chala for 100
# # Final price: 118
# #   -> apply_tax chala for 200
# # Final price: 236
# #   -> apply_tax chala for 300
# # Final price: 354


# def apply_tax(price):
#     print(f"  -> apply_tax chala for {price}")
#     return round(price * 1.18)

# prices = [100, 200, 300]

# # Yahan sirf lazy plan bana hai — apply_tax() ek baar bhi nahi chala
# taxed = list(map(apply_tax, prices))
# print("map() line ho gayi, par calculation abhi start nahi hui!",taxed)
# # print("map() line ho gayi, par calculation abhi start nahi hui!",taxed)


# nums = [1, 2, 3, 4, 5]; 
# res = (map(lambda x: x * 2,nums))
# print(res)


# small = [1, 2, 3, 4]
# evens = tuple(filter(lambda x: x % 2 == 0, small))

# print("1st use:", tuple(evens))  # Output: [2, 4] (pointer end tak pahunch gaya)
# print("2nd use:", tuple(evens))

# nums = [1, 2, 3, 4, 5]

# # Pehle wala map + filter combo
# old_way = list(map(lambda x: x * 2, filter(lambda x: x % 2 == 0, nums)))

# # List comprehension se: pehle if check (2, 4), phir x * 2 (4, 8)
# new_way = [x * 2 for x in nums if x % 2 == 0]

# print("Old way:", old_way)  # Output: [4, 8]
# print("New way:", new_way)  # Output: [4, 8]

nums = [1, 2, 3, 4, 5]

def double_it(x):
    print(f"  1) map chala:    {x} -> {x * 2}")
    return x * 2

def check_even(x):
    print(f"  2) filter chala: {x} (even? {x % 2 == 0})")
    return x % 2 == 0

# Is baar map() ko filter() ke ANDAR rakha hai
res = filter(check_even ,nums) #filter karega pehle or true false return karraha hai.
res2= list(map(double_it, res))
print(res2)

# nums = [1, 2, 3, 4, 5]

# def double_it(x):
#     print(f"  1) map chala:    {x} -> {x * 2}")
#     return x * 2

# def check_even(x):
#     print(f"  2) filter chala: {x} (even? {x % 2 == 0})")
#     return x % 2 == 0

# # Is baar map() ko filter() ke ANDAR rakha hai
# res = list(filter(check_even, map(double_it, nums)))
# print("Final:", res)

