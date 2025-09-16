def Ucitavanje_el():
    s,d=map(int,input().split())
    if s<=0 or d<=0:
        quit()
    m=[]
    for _ in range(s):
        r=[int(x) for x in input().split()]
        if len(r)!=d:
            quit()
        m.append(r)
    sl,dl=map(int,input().split())
    if not(sl in range(s) and dl in range(d)):
        quit()
    return s,d,m,sl,dl

def Dijagonale(s,d,m,sl,dl):
    b1=sl+1
    b2=dl-1
    rez1=[]
    while b1<s and b2>=0:
        cl=m[b1][b2]
        rez1.insert(0,cl)
        b1+=1
        b2-=1
    b1=sl-1
    b2=dl+1
    while b1>=0 and b2<d:
        cd=m[b1][b2]
        rez1.append(cd)
        b2+=1
        b1-=1
    d1=rez1
    b1=sl-1
    b2=dl-1
    rez2=[]
    while b1>=0 and b2>=0:
        cl=m[b1][b2]
        rez2.insert(0,cl)
        b1-=1
        b2-=1
    b1=sl+1
    b2=dl+1
    while b1<s and b2<d:
        cd=m[b1][b2]
        rez2.append(cd)
        b1+=1
        b2+=1
    d2=rez2
    return d1,d2

def Stampanje(p,d):
    print(*p,sep=',')
    print(*d,sep=',',end='')

s,d,m,sl,dl=Ucitavanje_el()
d1,d2=Dijagonale(s,d,m,sl,dl)
Stampanje(d1,d2)