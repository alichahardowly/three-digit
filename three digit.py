c=[]
b=set()
for i in range(100,999):
    ii=i
    b=set()
    for j in range(3):
      a=i%10
      i=i//10
      b.add(a)
    if 0 in b:
        pass
    elif len(b)==2:
        c.append(ii)
print(len(c))