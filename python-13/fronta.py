def filtr_fronta(seznam):
    pocitadlo = 0
    pocet = len(seznam)
    while pocitadlo < pocet:
        prvek = seznam.pop(0)  
        if prvek >= 0:           # vybírej první na řadě (FIFO)
            seznam.append(prvek)
        pocitadlo += 1
    return seznam

s = [1,-5,-4,5,2,-3,-5,0]
print("Puvodni seznam:",s)
print("vystup:",filtr_fronta(s))