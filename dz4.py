def Obrada(l):
    n1=[]
    for j in l: #j-reci u listi
        s=[]
        n=''
        d=1
        for i in range(len(j)): #i-indeks slova u reci
            sl=j[i]
            if not sl.isalpha():
                quit()
            s.append(sl)
            if i==0:
                n=sl
            else:
                if j[i-1]!=sl:
                    if d!=1:
                        n+=str(d)
                    n+=sl
                    d=1
                else:
                    d+=1
        if len(j)==d:
            n+=str(d)
        if d!=1:
            n+=str(d)
        n1.append(n)
    return n1


l1=input()
if ',' in l1:
    l=l1.split(',')
else:
    l=l1.split(' ')
for r in l:
    if not r.isalpha():
        quit()
    else:
        r.strip()
print(' '.join(Obrada(l)),end='')