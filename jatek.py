import random

def gep_valaszt(lista=[]):
    valasztas_lista=[]
    while len(valasztas_lista) < 4:
        szin=random.choice(lista)
        valasztas_lista.append(szin)
        lista.remove(szin)
    return valasztas_lista


def jatekos_tippel():
    tipp_lista=[]
    while len(tipp_lista) < 4:
        tipp_szin=input("Mi a tipped: ")
        tipp_lista.append(tipp_szin)
    return tipp_lista


def ellenorzes_feher(gep_lista=[], jatekos_lista=[]):
    feher=0
    i=0
    while len(jatekos_lista) > i:
        if jatekos_lista[i] == gep_lista[i]:
            feher+=0
        else:
            f=0
            while len(gep_lista) > f:
                if gep_lista[f] == jatekos_lista[i]:
                        feher+=1
                f+=1
        i+=1
    print(f"A te tippjeid: {jatekos_lista}")
    print(f"Fehér: {feher}")



def ellenorzes_fekete(gep_lista=[], jatekos_lista=[]):
    fekete=0
    i=0
    while len(jatekos_lista) > i:
        if jatekos_lista[i] == gep_lista[i]:
            fekete+=1
        
        i+=1
    print(f"fekete: {fekete}")
    return fekete
    

        




def jatek():
    szin_lista=["piros","kék","zöld","sárga","narancs","lila"]
    valasztas_lista=gep_valaszt(szin_lista)
    print("A gép választott 4 színt, találd ki őket sorrendben.\nLehetséges színek: piros, kék, zöld, sárga, narancs, lila")
    print("Nincs két egyforma szín benne!\nVIGYÁZZ, csak 9 lehetőséged van!")
    kor=9
    while kor!=0:
        tipp_lista=jatekos_tippel()
        ellenorzes_feher(valasztas_lista,tipp_lista)
        fekete=ellenorzes_fekete(valasztas_lista,tipp_lista)
        kor-=1
        if fekete==4 and kor!=0:
            print("Gratulálok nyertél!")
            print(valasztas_lista)
            kor=0
        elif kor==0 and fekete!=4:
            print("Sajnálom, de vesztettél!")
            print(valasztas_lista)
        else:
            print("Sajnos nem talált, próbáld újra.")
        
jatek()
