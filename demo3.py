# fibonacci series
# t1=0
# t2=1
# print(t1)
# print(t2)
# for i in range(8):
#     next=t1+t2
#     print(next)
#     t1=t2
#     t2=next

# list
# *list indices
# *list slicing
# *list methods
# *list operations
# *map,filter,reduce

# list
# list=[1,2,3,45,2]
# print(list[4])

# #list slicing makes a new data
# # syntax#[start index(included):end index(excluded)]
# print(list[1:4])

# #list operations
# #1)concatenation operation(+)
# a=[1,2,3]
# b=[4,5]
# print(a+b)
# #realtime usage:
# #2)repetition operation(*)
# num=[1,2]
# print(num*3)
# #3)membership operations(in,not-in)
# fruits=["apple","banana","citrus"]
# print("apple" in fruits)
# print("grapes" not in fruits)
# #4)comparison operations
# listone=[1,2,3]
# listtwo=[1,2,4]
# print(listone==listtwo)
# print(listone<listtwo)

# #list methods
# #1)append()-element will be merged last
# num=[1,2,3]
# num.append(4)
# print(num)
# #2)insert-inserts an item at specific position
# #syntax
# #insert(index,item)
# num.insert(2,5)
# print(num)
# #3)extend
# a=[1,2]
# b=[3,4]
# a.extend(b)
# print(a)
# #4)remove
# num=[1,2,3,4]
# num.remove(2)
# print(num)
# #5)pop(index)
# num=[10,20,30,40]
# num.pop(2)
# print(num)
# #6)clear-remove all elements
# num.clear()
# print(num)
# #7)index
# num=[10,2,4,5,2,2]
# print(num.index(2))#returns index
# num[2]#returns index value
# #8)count()
# print(num.count(2))
# #9)sort
# a=[4,65,87,5]
# a.sort(reverse=False)
# print(a)
# #10)reverse
# a.reverse()
# print(a)
# #11)copy
# b=a.copy()
# print(b)
#map(),filter() and list()-functional programming-iterates
#should use it on list
# num=[1,2,3,4,5]
# result=list(map(lambda x:x*2,num))
# print(result)

# #map
# def func(x):
#     return x*2
# result=list23. e(map(func,num))
# print(result)

# #filter
# numone=[1,2,3,4,5,6,7,8,9]
# resultone=list(filter(lambda x:x%2==0,numone))
# print(resultone)

# #reduce-convert into a single value-functional tool
# from functools import reduce
# num=[1,2,3,4,5]
# result=reduce(lambda a,b:a+b,num)
# print(result)

# def odd(a):
#     if(a%2!=0):
#         print("odd number")
#     else:
#         print("even number")     
# n=int(input("enter the number"))
# odd(n)

#palindrome-a value that read backward and forward
#list method-slicing
# word=input("enter a word")
# if word==word[::1]:
#     print("it is palindrome")
# else:
#     print("it is not a palindrome")

#without slicing
# w=input("enter a word")
# rev=""
# for ch in w:
#     rev=ch+rev
# if w==rev:
#     print("it is palindrome")
# else:
#     print("it is not palindrome")

#without slicing-only for numbers
# num=int(input("enter number"))
# original=num
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
# print(rev)
# if original==rev:
#     print("palindrome")
# else:
#     print("not palindrome")














