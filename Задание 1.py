a="ABCAABC"
k=1
b=[]
for i in range(len(a)-1):
    if a[i]=="A" and a[i+1]=="A":
        k+=1
        b.append(k)
    elif a.count("A")==0:
        k=0
        b.append(k)
        break
    else:
        k=1
        b.append(k)
print(max(b))
