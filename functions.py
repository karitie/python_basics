def greetings():
    print('Welcome User!')
greetings()

def hi(name, age):
    print('Welcome',name,'You are',age,'years old.')
hi('Sam',21)

def people(*names):# *-Used when there is tuple.
    print('Welcome',names[1])
people('Sam','Dennis','Bill','Malcom')

def details(name,age):
    print('Welcome',name,'. You are',age,'years old.')

name=input('Enter your name:')
age=input('Enter your age:')
details(name,age)

