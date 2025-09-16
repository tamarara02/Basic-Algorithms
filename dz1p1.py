def START():
    print('\n'
          'Meni sa funkcijama:\n'
          '1. Stvaranje novog studenta\n'
          '2. Dodavanje polozenog predmeta za odredjenog studenta\n'
          '3. Prikaz svih predmeta sa odredjenom ocenom studenta\n'
          '4. Ponistavanje polozenog predmeta za odredjenog studenta\n'
          '5. Brisanje cele liste polozenih predmeta za odredjenog studenta\n'
          '6. Dohvatanje broja polozenih predmeta za studenta\n'
          '7. Ispisivanje svih polozenih predmeta odredjenog studenta\n'
          '8. Presek polozenih predmeta dva studenta\n'
          '9. Prekid programa\n')
    b = input('Upisite broj zeljene mogucnosti: ')
    return b


class predmet:
    def __init__(self, sifra=None, ocena=None):
        self.sifra = sifra
        self.ocena = ocena
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def insert(self, sifra, ocena):
        currentnode = self.head
        prevnode = None
        if currentnode == None:
            predmetTemp = predmet(sifra,ocena)
            self.head = predmetTemp
        else:
            newnode = predmet(sifra,ocena)
            while currentnode != None:
                if currentnode == sifra:
                    print("Vec postoji predmet sa istom sifrom")
                    return
                if str(currentnode.sifra)>str(sifra):
                    if currentnode==self.head: #pocetak liste
                        newnode.next = self.head
                        self.head = newnode
                    else: #sredina iste
                        prevnode.next = newnode
                        newnode.next = currentnode
                    return
                prevnode = currentnode
                currentnode = currentnode.next
            #slucaj da dodajemo na kraj liste (prevnode jer nije none)
            prevnode.next = newnode
            newnode.next = None
    #LEKSIKOGRAFSKI POREDAK

    def delete(self, pr):
        currentnode = self.head
        if currentnode==None:
            return print("Nema polozenih predmeta")
        while True:
            lastnode = currentnode
            currentnode = currentnode.next
            if currentnode.sifra == pr:
                lastnode.next = currentnode.next
                self.size -= 1
                return

    def mark(self,oc):
        subj=[]
        currentnode = self.head
        if currentnode==None:
            return
        while True:
            if currentnode.next==None:
                if currentnode.ocena==oc:
                    subj.append(currentnode.sifra)
                return subj
            if currentnode.ocena == oc:
                subj.append(currentnode.sifra)
            currentnode = currentnode.next

    def len(self):
        l=self.size
        return l

    def pasub(self):
        subjs = []
        currentnode = self.head
        if currentnode==None:
            return subjs
        while True:
            if currentnode.next == None:
                subjs.append(currentnode.sifra)
                return subjs
            subjs.append(currentnode.sifra)
            currentnode = currentnode.next

    def printLinkedList(self):
        curnode = self.head
        while curnode != None:
            print(curnode.sifra, curnode.ocena)
            curnode = curnode.next
        print("None")


def NEW_1(st,max):
    if len(st)==max:
        print("Dostignut je maksimalan broj studenata!\n")
        return st
    ist = input("Indeks studenta: ")
    for s in st:
        if s[0]==ist:
            print("Postoji student sa istim indeksom!\n")
            return st
    st.append([str(ist), None])
    st[-1][1] = LinkedList()
    return st

def PASSED_2(st):
    ind = input("Unesite indeks studenta: ")
    for i in range(len(st)):
        if st[i][0] == str(ind):
            pr = input("Unesite sifru predmeta: ")
            oc = input("Unesite dobijenu ocenu: ")
            st[i][1].insert(pr,oc)
            #st[i][1].printLinkedList()
    return st

def MARK_3(st):
    ind = input("Unesite indeks studenta: ")
    for i in range(len(st)):
        if st[i][0] == str(ind):
            oc = input("Unesite ocenu: ")
            subj=st[i][1].mark(oc)
            if len(subj)==0:
                print("Nema polozenih predmeta")
                return st
            print("Predmeti sa ocenom {} su:".format(oc))
            print(', '.join(subj))
            #print(sub for sub in subj)
            #st[i][1].printLinkedList()
    return st

def DELETE_4(st):
    ind = input("Unesite indeks studenta: ")
    for i in range(len(st)):
        if st[i][0] == str(ind):
            pr = input("Unesite sifru predmeta: ")
            st[i][1].delete(pr)
            #st[i][1].printLinkedList()
    return st

def CLEAR_5(st):
    ind = input("Unesite indeks studenta: ")
    for i in range(len(st)):
        if st[i][0] == str(ind):
            st[i]=[str(ind),None]
            st[i][1] = LinkedList()
            #st[i][1].printLinkedList()
    return st

def LEN_6(st):
    ind = input("Unesite indeks studenta: ")
    for i in range(len(st)):
        if st[i][0] == str(ind):
            uk = st[i][1].len()
            print("Student je polozio {} predmeta".format(uk))

def PASUB_7(st):
    ind = input("Unesite indeks studenta: ")
    for i in range(len(st)):
        if st[i][0] == str(ind):
            subjs = st[i][1].pasub()
            print("Polozeni predmeti su:")
            if len(subjs)==0:
                print("Nema polozenih predmeta")
                return st
            print(', '.join(subjs))
            #st[i][1].printLinkedList()
    return st

def INTERS_8(st):
    ind1 = input("Unesite indeks prvog studenta: ")
    ind2 = input("Unesite indeks drugog studenta: ")
    p1=[]
    p2=[]
    for i in range(len(st)):
        if st[i][0] == str(ind1):
            p1 = st[i][1].pasub()
            p1=set(p1)
            #print(p1)
            #st[i][1].printLinkedList()
        if st[i][0] == str(ind2):
            p2 = st[i][1].pasub()
            p2=set(p2)
            #print(p2)
            #st[i][1].printLinkedList()
    subjs=p1.intersection(p2)
    if len(subjs)==0:
        print("Nema zajednickih polozenih predmeta")
    else:
        print("Polozeni predmeti od strane oba studenta su:")
        print(', '.join(subjs))


st = []
max=int(input("Maksimalan broj studenata: "))
if max<=0:
    print("Broj mora biti pozitivan!\n")
kraj = False
while kraj == False:
    ib = START()
    if ib == "1":
        rez = NEW_1(st,max)
        #print("Lista studenata: ", rez)
    elif ib == "2":
        rez = PASSED_2(st)
        #print("Lista studenata: ", rez)
    elif ib == "3":
        rez = MARK_3(st)
        #print("Lista studenata: ", rez)
    elif ib == "4":
        rez = DELETE_4(st)
        #print(rez)
    elif ib == "5":
        rez = CLEAR_5(st)
        #print(rez)
    elif ib == "6":
        LEN_6(st)
    elif ib == "7":
        rez = PASUB_7(st)
        #print(rez)
    elif ib == "8":
        rez = INTERS_8(st)
        #print(rez)
    elif ib == "9":
        kraj = True
