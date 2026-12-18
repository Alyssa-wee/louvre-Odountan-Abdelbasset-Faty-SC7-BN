import json
with open("visiteurs.json","r", encoding='utf-8') as f1, open("employes.json","r", encoding='utf-8') as f2:
    donnees1 = json.load(f1)
L1=[]
for i in donnees1 :
    for j in donnees1[i] :
        L1.append(j)
        L1.append(i)
t1=L1