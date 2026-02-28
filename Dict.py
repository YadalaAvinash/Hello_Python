dict0={1:"Avinash",2:"PYTHON",3:"GOOGLE", 4:"MICROSOFT"}
print(dict0)
print(type(dict0))
print(" = "*2)

dict1={1:"Avinash",2:"PYTHON",3:"GOOGLE", 4:"MICROSOFT"}
print(dict1[1])
print(" = "*4)

dict2={1:"Avinash",2:"PYTHON",3:"GOOGLE", 4:"MICROSOFT",1:"Avinash"}
print(dict2)
print(" = "*6)

dict3={1:"Avinash",2:"PYTHON",3:"GOOGLE", 4:"MICROSOFT"} # its used to finding the how items or parent dict
print(len(dict3))
print(" = "*8)

dict4={1:100,2:200,3:300} # its is used for accesing perticular iteam is dict
print(dict4[1])
print(" = "*10)

dict5={1:100,2:200,3:300}
x=dict5.get(3)
print(x)
print(" = "*12)

dict6={1:100,2:200,3:300,5:"Avinash"} # its is user for changing value in dict
dict6[1]="PYTHON"
print(dict6)
print(" = "*14)

dict7={'a':'python','b':'java','c':'google'} # it is using for checking value is parent or not
if "google" in dict7:
    print("yes")






































