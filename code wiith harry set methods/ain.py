st1 = {1,2,3,4}
st2 = {5,6,7,8}
print(st1.union(st2))
st1.update(st2)
print(st1)

cities1 = {'Karachi','hyderabad','Lahore','Islamabad'}
cities2 = {'Karachi','sibbi ','hyderabad','Dehli'}
cities4 = {'Karachi','hyderabad'}
cities5 = {'Karachi','hyderabad'}
print(cities1.union(cities2))
cities3 = cities1.intersection(cities2)
print(cities3)
print(cities1.difference(cities2))
print(cities1.isdisjoint(cities2))
print(cities1.issuperset(cities2))
print(cities4.issubset(cities1))
cities1.add('Bengal')
print(cities1)
cities1.remove('Bengal')
print(cities1)
cities1.discard('Lahorkekene') #it does not give  an error
print(cities1)
cities1.pop() #it does not give  an error
print(cities1)
del cities5
# print(cities5)