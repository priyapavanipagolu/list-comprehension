#list comprehension
'''a=["codegnan","python","coures"]
b=str(a)
print(b.upper())'''


'''for i in a:
    print(i.upper(),end=" ")'''

#syntax
#a=[expr for var in collection/range]
'''b=[i.upper() for i in a]
print(b)'''

'''a=["vij","hyd","vzg"]
b=[i.title() for i in a]
print(b)'''

'''a=[2,3,4,5,6,7,8,12.13]
b=[i*i for i in a]
b=[pow(i,2) for i in a]
b=[i*2 for i in a]
print(b)'''


#if-usage in list comprehension
'''a=[i for i in range(16)]
print(a)'''

'''a=[i for i in range(16) if i%2==0]
print(a)'''

'''a=[i for i in range(16) if i%2!=0]
print(a)'''


'''fruits=["apple","grapes","mango","kiwi","dragon"]
a=[i for i in fruits if "a" in i]
print(a)'''

'''fruits=["apple","grapes","mango","kiwi","dragon"]
a=[i for i in fruits if "a" not in i]
print(a)'''



#if-else usage in list comprehension

'''a=[i**2 if i%2==0 else i*5 for i in range(21)]
print(a)'''


'''a=[1,2,3,4,5]
b=[5,4,3,2,1]    #o/p:[6,6,6,6,6]
c=[a[i] + b[i] for i in range(len(a))]
c=[a[i] + b[i] for i in range(5)]
print(c)'''







