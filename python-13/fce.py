def filtr_primy(seznam):
    platne= []
    index = 0
    while index < len(seznam):
        prvek = s[index]
        if prvek >=0:
            platne.append(prvek)
        index +=1
    return platne

s = [1,-5,4,5,2,-3,-5,0]
print("Puvodni seznam:",s)
print("vystup:",filtr_primy(s))