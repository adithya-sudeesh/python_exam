keys=input("enter the keys:").split()
values=list(map(int,input("enter the values:").split()))
d={}
for i in range(len(keys)):
    d[keys[i]]=values[i]
print("dictionary:",d)

value_list=list(d.values())
value_list.sort()
sorted_d={}
for v in value_list:
    for k in d:
        if d[k]==v and k not in sorted_d:
            sorted_d[k]=v
print("sorted dictionary:",sorted_d)

keys2=input("enter the keys:").split()
values2=list(map(int,input("enter the values2:").split()))
d2={}
for i in range(len(keys2)):
    d2[keys2[i]]=values2[i]
print("dictionary:",d2)

merged=d.copy()
merged.update(d2)
print("merged dictionary",merged)

text=input("enter the string")
f={}
for ch in text:
    if ch in f:
        f[ch]+=1
    else:
        f[ch]=1
print("frequency dictionary:",f)
set1=set(map(int,input("enter the elements in set 1:").split()))
set2=set(map(int,input("enter the elements in set 2:").split()))
vals=set1-(set1.intersection(set2))
vals2=set2-(set1.intersection(set2))
print("common elements",set1.intersection(set2))
print("unique elements in set1",vals)
print("unique elements in set2",vals2)


