# dictionary={
#     'name':'Sam',
#     'nationality':'African',
#     'degree':'software engineering',
#     'age':21,
#     'tall':True,
#     'friends':['Dennis','Bill','Malcom']
# }
# print(dictionary['friends'])
# x= dictionary['name']
# print(x)

band={
    'name':'The Beatles',
    'genre':'Rock',
}
band2= dict(name='The Beatles',genre='Rock')

print(band)
print(band2)
 
print(band['name'])
print(band.keys())#gets all keys
print(band.values())#gets all values
band['genre']='Type'
print(band) #prints the updated dictionary
band.update({'bass':'JPJ'})
print(band) #prints the updated dictionary 