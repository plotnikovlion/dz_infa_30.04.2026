f=open(r"").readline()
a=[i for i in f]
k=0
b=[]
s="QWERTYUIOPASDFGHJKLZXCVBNM"
num=["0","1","2","3","4","5","6","7","8","9"]
for i in range(len(a)):
    if a[i] not in num:
        s=s.replace(a[i],"")
        k+=1
    else:
        s="QWERTYUIOPASDFGHJKLZXCVBNM"
        k=0
    if s=="":
        b.append(k)
print(max(b))
