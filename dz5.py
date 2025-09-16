def provera(date,wage,min):
    try:
        date=int(date)
        wage=float(wage)
        min=int(min)
    except ValueError:
        print('PODACI_GRESKA')
        exit()


def datum(date,pdat,kdat):
    pd, pm = pdat.split('.')
    kd, km = kdat.split('.')
    pd = int(pd)
    pm = int(pm)
    kd = int(kd)
    km = int(km)
    o = int(date[4:6])
    q = int(date[6:])
    if o<pm or o>km:
        return False
    elif pm==km and o==pm:
        if q<pd or q>kd:
            return False
    elif o==pm and o!=km:
        if q<pd:
            return False
    elif o==km and o!=pm:
        if q>kd:
            return False
    return True

def rasp(file):
    mecevi = {}
    pdat = input()
    kdat = input()
    for line in file:
        line = [i.strip() for i in line.split(',')]
        tid, tn, s, date, wid, wn, wh, wht, wc, wage, lid, ln, lh, lht, lc, lage, score, bo, min = line
        provera(date,wage,min)
        prip=datum(date,pdat,kdat)
        if not prip:
            continue
        if wn not in mecevi:
            mecevi[wn] = [['W'], [ln], [min]]
            if ln not in mecevi:
                mecevi[ln] = [['L'], [wn], [min]]
            else:
                mecevi[ln][0].append('L')
                mecevi[ln][1].append(wn)
                mecevi[ln][2].append(min)
        else:
            mecevi[wn][0].append('W')
            mecevi[wn][1].append(ln)
            mecevi[wn][2].append(min)
        if ln not in mecevi:
            mecevi[ln] = [['L'], [wn], [min]]
        else:
            mecevi[ln][0].append('L')
            mecevi[ln][1].append(wn)
            mecevi[ln][2].append(min)
    return mecevi

def sorted(m):
    newm={}
    for key in m.items():
        if len(key[1][2])>2:
            newm[key[0]]=key[1]
    return newm

pocetni,zavrsni=input().split()
try:
    with open(pocetni, 'r') as file:
        next(file)
        m = rasp(file)
        rezm=sorted(m)
except OSError:
    print('DAT_GRESKA')
    exit()

for pl,val in rezm.items():
    z=zip(*val)
    l=list(z)
    l.sort(key=lambda x:int(x[2]))
    l=l[-3:]
    l.reverse()
    val.clear()
    val.extend(l)
print(rezm)
zav=[]
print(rezm)
for key in rezm.keys():
    pn=key
    s=''
    s1=''
    s2=''
    s3=''
    for tor in rezm[key]:
        res,ln,mt=tor
        s3+=res
        s2+=ln+'|'
        s1+=mt+'|'
    s+=pn+','+s1[:-1]+','+s2[:-1]+','+s3
    zav.append(s)
zav.sort()
print(zav)
zav.insert(0,'player_name,top_3_length,top_3_length_opponents,top_3_length_results')
try:
    with open(zavrsni, 'w') as rfile:
        for it in zav:
            rfile.write('{}\n'.format(it))
except OSError:
    print('DAT_GRESKA')
    exit()
'''    
atp_few_2021.csv izlaz3_1.csv
1.3
1.7
'''