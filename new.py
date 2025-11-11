from random import choice

name='Sam'
age=21

def different_names():
    names=[
        'John',
        'Sam',
        'Tom',
        'Alex'
    ]
    selected_name=choice('0123')
    # print(names[0])
    # print(names[1])
    # print(names[2])
    # print(names[3])
    #print('Selected name is:')
    print(names[int(selected_name)])

if __name__ == '__main__':
    different_names()
