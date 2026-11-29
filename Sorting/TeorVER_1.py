from itertools import *
var = ['M','M','M','M','M',         'W','W','W', 'W','W']

al_var_sit = len(list(permutations(var)))

k=0 
for el in permutations(var):
    ls = []
    ls.append(el)
    if el[0] != el[-1]:
        for new_el in ls:
            new_ls = ''.join(new_el)
            print(new_ls)
            break 