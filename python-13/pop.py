def filtr_primy(seznam):
    index = 0
    while index < len(seznam):
        prvek = seznam[index]
        if prvek < 0:
            seznam.pop(index)
        else:
            index +=1
    return seznam

s = [1,-5,-4,5,2,-3,-5,0]
print("Puvodni seznam:",s)
print("vystup:",filtr_primy(s))

s = [1,-5,-4,5,2,-3,-5,0]
print("Puvodni seznam:",s)
print("vystup:",filtr_primy(s))