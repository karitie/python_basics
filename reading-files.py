'''
count_file=open('C:/Users/ADMIN/Desktop/Python/countries','r')
print(count_file.readlines()[2])
for lines in count_file.readlines():
    print(lines)
count_file.close()

count_file=open('C:/Users/ADMIN/Desktop/Python/countries','a')
#w is used for writing new text 
#a is used to append text
#count_file.write('This is the new text')
count_file.write('\nThis is a new line')
'''
count_file=open('C:/Users/ADMIN/Desktop/Python/new.py','w')
count_file.write('print(\'This is a new file\')')