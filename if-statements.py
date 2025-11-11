boy=True
short=False
if boy==True and short==True:
    print('The boy is short')
elif boy==True or short==True:
    print('The person is a boy or the person is short')

value=int(input('Enter a number:'))
if value%5==0:
    print(value,'is divisible by 5')
else:
    print(value,'is not divisible by 5')

sentence=input('Enter a sentence:')

if len(sentence)>10:
    print('The length of the sentence is more than 10.')
else:
    print('Length of the sentence is less than 10.')

number=int(input('Enter a number:'))
if number%2==0:
    print(number,'is an even number.')
else:
    print(number,'is an odd number.')
