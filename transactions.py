import json
import csv

def lire():
    with open("transactions.csv",mode="r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file,delimiter=";"))

def analyser(dictionnaire):
    flux,suspect = {},{}
    for element in dictionnaire :
        if element["montant"].isdigit():
            if int(element["montant"]) > 500000:
                suspect [element["id"]] = {"expediteur":element["expediteur"],"destinataire":element["destinataire"],"type":element["type"],"montant":element["montant"]}
            if bool(element["expediteur"]):
                if element["expediteur"] not in flux.keys():
                    flux[element["expediteur"]] = {"recu":0,"envoye":0,"flux":0}
                flux[element["expediteur"]]["envoye"] += int(element["montant"])
            if bool(element["destinataire"]):
                if element["destinataire"] not in flux.keys():
                    flux[element["destinataire"]] = {"recu":0,"envoye":0,"flux":0}
                flux[element["destinataire"]]["recu"] += int(element["montant"])
    for f in flux.keys():
        flux[f]["flux"] = flux[f]["recu"]-flux[f]["envoye"]
    return {"Transactions Suspectes": suspect, "Flux":flux}

def ecrireRapport():
    transactions = lire()
    resultats = analyser(transactions)
    with open("rapport.json","w",encoding="utf-8") as f:
        json.dump(resultats,f,ensure_ascii=False,indent=4)
    print(f"Le rapport est prest dans le fichier")

if __name__=="__main__":
    ecrireRapport()