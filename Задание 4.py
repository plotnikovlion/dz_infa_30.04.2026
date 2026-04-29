for n in range(1,10000):
    a=bin(n)[2:]
    a=a+str(a.count("1")%2)
    a=a+str(a.count("1")%2)
    r=int(a,2)
    if r>43:
        print(r)
        break
