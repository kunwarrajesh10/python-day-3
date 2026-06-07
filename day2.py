# gender="M"
# data= "Male" if gender=="M" else "Female"
# print (data)


# a,b=1,10
# print(a)
# print(b)

# data= "BroadWay"
# print(data.upper())
# # print(data.lower())
# # print(data.title())

#LIST
# list is amutuable data//can chage while working
# data=[1,2,3,4,5]
# print(data)
# print(len(data))
# print(data[0])
# print(data[-1])

# data=['hello','test','broadway']
# print(data)
# print(len(data))
# print(data[0])
# print(data[-1])

# range -3 to 2 otherwise outof range error
# we can use mixed datatypes in list

# data=[1,2,3,"hello",1.2]
# print(data)

# #slicing

# print(data[1:5])
# print(data[1:])
# print(data[:4])
# print(data[:])

#method of adding items in list

#append
#only one data can add item in list at a time by append
# data=[1,2,3,4,5]
# data.append(7)
# print(data)
# data.append(6)
# data.append(8)
# print(data)
# data.append(7,9)
# print(data)


#insert
# data=[1,2,3,4,6]
# data.insert(1,1.5)
# print(data)


#extend
# uses only given memory spaces donot creates extra memory space
# a=[1,2,3,4,5]
# b=[7,8,9]
# a.extend(b)
# print(a)
# b.extend(a)
# print(b)

#concate(+)
# creates new memory space

# print(a+b)
# print(b+a)

# methods of removing items from list
# del
# remove
# pop
# clear

# del
# data=[1,2,3,4,5]
# del data[2]
# print (data)

# remove
# remove items based on given values in list
# data=[1,2,3,4,5]
# data.remove(2)
# print(data)

# pop

data=[1,2,3,4,5]
# data.pop()
# print(data)

data.pop(3)
print(data)

# clear
data=[1,2,3,4,5]
data.clear()
print(data)