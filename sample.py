
# d=['hello','python']
# g={}
# for i in d:
#     c=0
#     for j in range (len(i)+1):
#         c=j
#     g[i]=c
# print(g) 


# d=[7,5,3,1,-1,0,2,4,6]
# m=d[0]
# i=0
# while i<len(d):
#     if d[i]<m:
#         m=d[i]
#     i=i+1 
# print(m) 


# d={'hello',10,1.2,'python'} 
# c=0
# g={}
# for i in d:
#     for j in (len(i)):
#         if i==str:
#             c+=i

#         else:
#             g[i]=type(i)
# print(g)                     

#perfect no
# c=0
# d=6
# for i in range(1,6):
#     if d % i == 0:
#         c+=i
# print(c) 

#palindeome
# d='malayalam'
# b=''
# i=len(d)-1
# while i>=0:
#     b=b+d[i]
#     i=i-1
# if b==d:
#     print('palindrome')    

# d='malayalam'
# g={}
# c=0
# for i in d:
#     for j in range (len(d)):
#         c=c+j
#     g[i]=c
# print(g)  

# d='malayalam'
# g={}
# c=0
# for i in d:
#     c=0
#     if i in g:
#         continue
#     for j in d:
#         if i==j:
#             c=c+1
#     g[i]=c
# print(g)

# d='aabbccc'
# g='' 
# for i in d:
#     c=0
#     if i not in g:
#         for j in d:
#             if i==j:
#                 c=c+1
#         g=g+i+str(c)
# print(g)     

# d='malayalam'
# for i in d:
#     if i not in d:
#         d[i]=1
#     else:
#         d[i]+=1
# print(d)     
#
# class collage:
#     def __init__(self,name,addr,sno):
#         self.name=name
#         self.addr=addr
#         self.sno=sno
# s1=collage('mrit','s',1)
# print(s1.name)
# print(s1.addr)    
# print(s1.sno)   
# 
class animals:
    def info (self):
        print("class animals")  
class dog(animals):
    def info1 (self):
        super().info()
        print("dog barking")  
class bird(dog):
    def info2(self):
        super().info1()
        print("bird is cherping")             
obj=bird()
obj.info2()        