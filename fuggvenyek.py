def beolvas():
    f=open("be2.txt","r",encoding="utf-8")
    elsosor=f.readline().strip().split(" ")
    k=int(elsosor[1])
    lista=f.readlines()
    f.close()
    szekvencia_lista=[]
    i = 0 
    while i < len(lista):
        sor = lista[i].strip()
        szekvencia_lista.append(sor[0:k])
        i += 1
    print(szekvencia_lista)
    return k,szekvencia_lista


def szotar_eloallitas(k,szl):
    szotar={}
    for i in range (0,len(szl),1):
        vizsgalt=szl[i]
        if len(vizsgalt)==k:
            if vizsgalt in szotar:
                szotar[vizsgalt]+=1
            else:
                szotar[vizsgalt]=1
    return szotar

def maxkereses(szotar):
    max_ertek=0
    max_hely=""
    for kulcs in szotar:
        print(kulcs)
        print(szotar[kulcs])
        if szotar[kulcs]>max_ertek:
           max_ertek=szotar[kulcs]
           max_hely=kulcs
    return max_hely,max_ertek