list=[3,2,1,5,6,4]
for i in range(len(list)):
    for j in range(len(list)):
        if list[i]<list[j]:
           temp=list[i]
           list[i]=list[j]
           list[j]=temp
print(list)

