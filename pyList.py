thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2])
print(thislist[-3])

print(thislist[2:5])  #The search will start at index 2 (included) and end at index 5 (not included).

print(thislist[:4]) #By leaving out the start value, the range will start at the first item

print(thislist[2:]) #By leaving out the end value, the range will go on to the end of the list

print(thislist[-3:-1])

# to change a value in the list
thislist[2] = "blackcurrant"
print(thislist)

#To change the value of items within a specific range
thislist[1:3] = ["blueberry" , "watermelon"]
print(thislist)

print("--------------------------")

#insert()
cars = ["BMW", "RangeRover", "Defender"]
cars.insert(1, "Baleno")
print(cars)

#append()
flowers = ["rose", "jasmine","ixora"]
flowers.append("portuca")
print(flowers)

cars.extend(flowers)
print(cars)

print("\n-----------removing items---------------")


l1 = ["cat","book", "pen","eraser", "paper","cat"]

#remove()
l1.remove("eraser")
print(l1)

#more that one occurance
l1.remove("cat")
print(l1)

#to remove the specified index.
l1.pop(3)
print(l1)

#not specified the index number, removes the last item
l1.pop()
print(l1)

# del l1
# print(l1)

#clears the list
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)

# Loop Through a List
# -------------------
print("\n-----------Loop Through a List---------------")

print("\n-----------For Loop---------------")
list1 = ["john", "navya", "kevin", "bhagya"]
for x in list1:
    print(x)

print("--------------------------")

#loopin the list by index number
for i in range(len(cars)):
    print(cars[i])

print("\n-----------while Loop---------------")
a = 0
while a < len(cars):
    print(cars[a])
    a = a+1

print("\n----------- list comprehension---------------")

newlist = []
for m in cars:
  if "a" in m:
    newlist.append(m)
print(newlist)

# list comprehension way
names = ["appu", "manu", "veni", "ridhi"]
newList = [x for x in names if 'a' in x]
print(newList)

#only accepts item that are not apple
fruits = ["apple", "banana","orange","kiwi"]
newFruit = [x for x in fruits if x!= "apple"]
print(newFruit)

#accepts only numbers lower that 5
numbers = [21,3,29,45,33,10,2]
newNumb = [x for x in numbers if x<5]
print(newNumb)

#set the values in the newlist to uppercase
newFruit = [x.upper() for x in newFruit]
print(newFruit)

#set all values in the new list to 'hello'
newFruit = ['hello' for x in newFruit ]
print(newFruit)

#return orange instead of banana
frts = ["guava","apple","chico", "banana","lemon","kiwi"]
newLst = [x if x!='banana' else 'orange' for x in frts]
print(newLst)

#sort the list
frts.sort()
print(frts)

numbers.sort()
print(numbers)

#sort descending
frts.sort(reverse= True)
print(frts)

numbers.sort(reverse= True)
print(numbers)

names.reverse()
print(names)


newfrts = frts.copy()
print(newfrts)

nme = list(names)
print(nme)

num = numbers[:]
print(num)

# To join two lists- using + operator
l3 = nme + num
print(l3)

# To join two lists- using append()
for x in frts:
   fruits.append(x)
print(fruits)


