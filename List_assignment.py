#Creating empty list
my_list = []
print("initial list:", my_list)

#Appending element
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("After appending 10, 20, 30, 40:", my_list)

#Inserting value
my_list.insert(1, 15)
print("after inserting:", my_list)

#Extending list
my_list.extend([50, 60, 70])
print("After extending:", my_list)

#Removing last elemt
my_list.pop()
print("After removing last element:", my_list)

#Sorting in ascending order
my_list.sort()
print("After sorting:", my_list)

#finding index value
index_30 = my_list.index(30)
print("index of 30:", index_30)