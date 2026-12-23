import time
import requests as rq
import csv
import json


BAZAAR_URL = "https://api.hypixel.net/v2/skyblock/bazaar"
ITEMS_URL = "https://api.hypixel.net/v2/resources/skyblock/items"

#pirx bazaar
#prix item
# "products" -> xxxx -> "quick_status" -> "sellPrice" | "buyPrice"
bazaar_rqt = rq.get(BAZAAR_URL)
bazaar_json = bazaar_rqt.json()
bazaar = bazaar_json["products"]

#pause entre requete
time.sleep(1)

#item
# id
# name
# npc_sell_price
items_rqt = rq.get(ITEMS_URL)
items_json = items_rqt.json()

#agencement du dictionnaire
items = {}
for item in items_json["items"]:
    items[item["id"]] = item

#craft
#dossier /items recipe (filname id)

"""
"recipe": {
    "A1": "ENCHANTED_ACACIA_LOG:8",
    "A2": "ENCHANTED_ACACIA_LOG:8",
    "A3": "ENCHANTED_ACACIA_LOG:8",
    "B1": "ENCHANTED_ACACIA_LOG:8",
    "B2": "ACACIA_GENERATOR_7:1",
    "B3": "ENCHANTED_ACACIA_LOG:8",
    "C1": "ENCHANTED_ACACIA_LOG:8",
    "C2": "ENCHANTED_ACACIA_LOG:8",
    "C3"
"""


if False:
    #traitement
    #mise en csv des info du bazaar

    with open('items.csv', 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["ID", "Achat", "Vente", "Vente NPC", "Gain bazaar", "Gain npc"])

        for item in bazaar.values():
            quick = item["quick_status"]
            id = quick["productId"]
            bazaar_buy = quick["buyPrice"]
            bazaar_sell = quick["sellPrice"]
            npc_sell = 0
            #est vendu par les npc
            if id in items.keys():
                if "npc_sell_price" in items[id].keys():
                    npc_sell = items[id]["npc_sell_price"]
            writer.writerow([id, bazaar_buy, bazaar_sell, npc_sell, bazaar_sell - bazaar_buy if bazaar_buy else 0, npc_sell - bazaar_buy  if bazaar_buy else 0])

def lire_items():
    with open('items.csv', 'w', newline='') as csvfile:
        pass

def lire_fichier(chemin_fichier):
    recipe_key = "recipe"
    recipes_key = "recipes"

    with open(chemin_fichier, 'r') as file:
        data = json.load(file)
        id = data["internalname"]
        if recipe_key in data.keys():
            recipe = data[recipe_key]
        if recipes_key in data.keys():
            print(f"{id} a plusieurs craft")
            #recipes = data[recipes_key]
