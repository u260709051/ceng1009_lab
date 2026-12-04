# def combine_lists(list1,list2):
#     combined = list1 + list2
#     print(combined)
#
# a=(1,2,3,4)
# b=("red","yellow","blue","green")
# combine_lists(a,b)
from encodings import normalize_encoding

from setuptools.dist import assert_string_list


# def print_common_elements(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a=(1,2,3,4,5)
# b=(4,5,6,7,8,9)
# print_common_elements(a,b)


# def is_palindrome(s):
#     reversed_list=[]
#     for elem in alist:
#         reversed_list.insert(0,elem)
#     if s==reversed_list:
#         print("palindrome")
#     else:
#         print("not palindrome")
# alist=(1,2,3,2,1)
# is_palindrome(alist)


# def second_largest(alist):
#     largest=max(alist)
#     second= None
#     for elem in alist:
#         if elem != largest:
#             if second==None or elem > second:
#                 second=elem
#     return second
# print(second_largest([10,3,8,10,2]))
#
# def filter_range(alist):
#     rangelist=[]
#     for i in alist:
#         if i>10 and i<50:
#             rangelist.append(i)
#
#     return rangelist
# somelist=[1,2,3,40]
# print(filter_range(somelist))


# def inverseleaveString(s,s2):
#     result=""
#     for i in range(len(s)):
#         result+=s[i]+s2[i]
#     return result
# a="CAT"
# b="DOG"
# print(inverseleaveString(a,b))

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total=0
#     for digit in str(n):
#         total=total+factorial(int(digit))
#     return total==n
# print(isStrong(145))

# passed=0
# failed=0
# count=0
# total=0
# score=int(input("Enter score: "))
# while score!=-1:
#     if score>=60:
#         passed+=1
#     else:
#         failed+=1
#     total=total+score
#     count=count+1
#     score=int(input("Enter score: "))
#
#
# print("Passed: ",passed)
# print("Failed: ",failed)
# if count==0:
#     print("no scores entered")
# else:
#     print("Avarege: ",total/count)

# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)