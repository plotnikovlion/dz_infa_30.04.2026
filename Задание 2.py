a="ABCAABAKLD"
k=1
b=[]
for i in range(len(a)-1):
    if (a[i]=="K" and a[i+1]=="L") or (a[i]=="L" and a[i+1]=="K"):
        k=1
        b.append(k)
    else:
        k+=1
        b.append(k)
print(max(b))
