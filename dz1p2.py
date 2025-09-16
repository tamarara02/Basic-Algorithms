def START():
    print('Meni sa funkcijama:\n'
          '1. Ispisi unetu matricu\n'
          '2. Dohvati vrednost elementa matrice\n'
          '3. Rotiraj unetu matricu za 90 stepeni u pravcu kazaljke na satu\n'
          '4. Prekid programa\n')
    b = input('Upisite broj zeljene mogucnosti: ')
    return b

def MAKE(m,n):
    mx=[]
    print("Unesite matricu:")
    for i in range(int(m)):
        mx.append(input().split())
        if len(mx[-1])!=int(n):
            ishod='fail'
            print("Pogresan unos matrice!")
            return ishod
    for row in mx:
        row=[str(el) for el in row]
    return mx

def CONV_MTOCSR(mx,m,n,nne):
    nn=0
    V=[]
    C=[]
    R=[]
    I=set()
    for i in range(int(m)):
        for j in range(int(n)):
            if mx[i][j]!='0':
                V.append(mx[i][j])
                C.append(j)
                if i not in I:
                    R.append(nn)
                I.add(i)
                nn+=1
                if nn==nne:
                    R.append(nn)
                    csr=[V,C,R]
                    return csr

def CONV_CSRTOM(csr,m,n):
    mtx=[]
    for i in range(int(m)):
        mt=[]
        for j in range(int(n)):
            mt.append('0')
        mtx.append(mt)

    V=csr[0].copy()
    C=csr[1].copy()
    R=csr[2].copy()
    row=0
    for r in range(len(R)-1):
        if R[r]==0 and r!=0:
            p=R[r+1]-R[r-1]
        else:
            p = R[r + 1] - R[r]
        for red in range(p):
            mtx[row].insert(C[red],V[red])
            mtx[row].pop(C[red]+1)
        row+=1
        for i in range(p):
            C.pop(0)
            V.pop(0)
    return mtx

def ELEMENT(csr,m,n):
    mtx=CONV_CSRTOM(csr,m,n)
    i, j = input("Unesite koordinate elementa (na primer: 3,4): ").split(",")
    el=mtx[int(i)][int(j)]
    return el

def ROTATE_M(csr,m,n):
    mtx = CONV_CSRTOM(csr, m, n)
    newm=[]
    #print(mtx)
    for i in range(int(n)):
        newr=[]
        for j in range(int(m)-1,-1,-1):
            newr.append(mtx[j][i])
        newm.append(newr)
    #print(newm)
    return newm

m,n=input("Unesite dimenzije matrice (na primer: 3x4): ").split("x") #stringovi
nne=int(input("Unesite broj nenultih elemenata: "))
mx=MAKE(m,n)
kraj = False
if mx=='fail':
    kraj = True
csr=CONV_MTOCSR(mx,m,n,nne)
#print(csr)
while kraj == False:
    ib = START()
    if ib == "1":
        matrix = CONV_CSRTOM(csr,m,n)
        for row in matrix:
            print(' '.join(row))
    elif ib == "2":
        el = ELEMENT(csr,m,n)
        print("Zeljeni element: {}\n".format(el))
    elif ib == "3":
        rm = ROTATE_M(csr,m,n)
        print("Rotirana matrica:")
        for row in rm:
            print(' '.join(row))
    elif ib == "4":
        kraj = True