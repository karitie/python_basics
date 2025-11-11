try:
    x=int(input('Enter an interger:'))
    print(x)
except ValueError:
    print('Value not an interger')
else:
    print('No exception was raised')
finally:
    print('Try except finished')