list0=["Avinash","python","Java","25LPA"]  # list ,list os order data type
print(list0)
print(type(list0)) # date type 
print(" = "*15)


list1=["Avinash","python","Java","25LPA","python","java"] # allow to duplicates
print(list1)
print(" = "*15)

list2=["Avinash","python","java"]  # length of the list is :3
print(len(list2))
print(" = "*15)

list3=[10,20,True,False,"python"] # i we can  store any date type in  a list
print(list3)
print(" = "*16)

a=list(("Avinash",'java','python')) # other way to declare the list
print(a)
print(" = "*18)

list4=['avinash','python','google','microsoft'] # list items we accesing item according to index start from zero
print(list4[0])
print(list4[3])
print(list4[-1])
print(" = "*18)

list5 = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"] # can accessing items sicling  also we do in list
print(list5[:4])
print(list5[0:5])
print(" = "*18)

list6=[10,20,'Avinash','python','Java'] # checking items is parent or not  using if conditon
if "Avinash" in list6:
    print("yes")
print(" = "*18)

list7=[10,20,'Avinash','python','java'] # change item using the index value 
list7[2]='google'
print(list7)
print(" = "*20)

list8 = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"] # changing the items using range 
list8[1:4]=['google','microsoft','python']
print(list8)
print(" = "*22)

list9=['google','wipro','microoft',"25LPA"] # it is insert items using indexs postions
list9.insert(2,"Avinash")
print(list9)
print(" = "*24)

list10=['apple','banana','cherry'] # this method is using for append the item in end of the list
list10.append("orange")
print(list10)
print(" = "*26)


list11=['apple','banana','cherry'] # using this keyworld  we extend the list items
list12=['Avinash','python','java']
list11.extend(list12)
print(list11)
print(" = "*26)

list13=["apple", "banana", "cherry"] # its using for remove items from list. remove item using item name
list13.remove("apple")
print(list13)
print(" = "*26)

list14=["apple", "banana", "cherry"] # pop is remove the perfect index item in the list
list14.pop(2)
print(list14)
print(" = "*26)

list15=['avinash','python','java'] # this method is clear whole list  items
list15.clear()
print(list15)
print(" = "*26)

list16=['Avinash','python','java','google','microsoft']
for i in list16:
    print(i)
print(" = "*26)


list17=['Avinash','python','java','google','microsoft']
for i in range (len(list17)):
    print(list17[i])
print(" = "*26)

list18=['Avinash','python','java','google','microsoft',"25LPA"] # Looping Using List Comprehension
[print (x) for x in list18]

















































