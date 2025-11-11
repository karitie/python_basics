square = lambda num : num*num 
print(square(5))

addTwo=lambda num: num+12
print(addTwo(5)) 

sum_total=lambda a,b:a+b
print(sum_total(5,7))

def a(x):
    return lambda num:num+x

addTen=a(10)
b=a(20)
print(addTen(5))
print(b(20))

#Higher Order Functions.
# 1. map function.
numbers=[2,3,4,5]
squared_nums = map(lambda num:num*num,numbers)
print(list(squared_nums))
# 2. filter function.
digits=[2,3,4,5]
odd_digits = filter(lambda num:num%2!=0,digits)
print(list(odd_digits))
# 3. reduce function.
from functools import reduce
numbers=[1,2,3,4,5,1]
total=reduce(lambda acc,curr:acc+curr,numbers,10)
print(total)
print(sum(numbers,10))

names=['Samuel Karitie','Teresia Kuria']
char_count=reduce(lambda acc,curr:acc+len(curr),names,0)
print(char_count)