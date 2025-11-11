'''
countries= ['USA','Kenya','Rwanda','Uganda','Tanzania','Somalia']
print(countries)
print(countries[0][1])#gets index number 1(S) from index 0(USA)
print(countries[1:])#gets from index 1 onwards
print(countries[1:4])#gets from index 1 to 3 not 4
print(type(countries))
countries[0]='Spain'
print(countries)
countries[3]='Ethopia'
print(countries)
print(countries[5])
print(countries[-1])
print(len(countries))

names=['Sam','Malcom',23,'Dennis',True,'Bill']
print(names)
print(names[2])
print(names[4])
print(type(names[0]))
print(type(names[2]))
print(type(names[4]))

hostels= list(('Execuive',12,'Joslian',False))#another way of creating a list
print(hostels)
print(type(hostels))
'''
list1=[4,2,8,6,1]
list2=['banana','apples','mangoes','oranges']
list1.extend(list2)
print(list1)
list2.append('cherry')#inserts the item at the end of the list
print(list2)
print(len(list2))
list2.insert(1, 'grapes')
print(list2)
list2.remove('banana')
print(list2)
#list2.clear()- This clears the items in the list
print(list2.index('mangoes'))
print(list2.count('mangoes'))
list2.append('mangoes')
print(list2.count('mangoes'))
list=[8,4,6,2,]
list.sort()
print(list)
list2.reverse()
print(list2)
list3=list2.copy()
print(list3)
list2.pop()
print(list2)
list2.pop(1)
print(list2)
del list2[0]
print(list2)
#del list2 - this deletes the list and when you print list2 it's not defined since it is inavailable as it is deleted.