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


