import json
with open("visiteurs.json","r", encoding='utf-8') as f1, open("employes.json","r", encoding='utf-8') as f2:
    donnees = json.load(f1)
t1=()
for element in donnees:
    print
