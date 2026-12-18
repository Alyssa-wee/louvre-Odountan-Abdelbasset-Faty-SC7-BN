import json
with open("visiteurs.json","r", encoding='utf-8') as f1, open("employes.json","r", encoding='utf-8') as f2:
    donnees1 = json.load(f1)
L1=[]
for i in donnees1 :
    for j in donnees1[i] :
        L1.append(j)
        L1.append(i)
print(L1)
print(type(L1))
L1_t1=tuple(L1)
print(type(L1_t1))
print(L1_t1)

donnees2 = json.load(f2)
L2=[]
for i in donnees2 :
    for j in donnees2[i] :
        L2.append(j)
        L2.append(i)
print(L2)
print(type(L2))
L2_t2=tuple(L2)
print(type(L2_t2))
print(L2_t2)