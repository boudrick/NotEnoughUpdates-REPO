import requests as rq

#pirx bazaar
#prix item
a = rq.get("https://api.hypixel.net/v2/skyblock/bazaar")
data = a.json()


#item
# id
# name
# npc_sell_price
a = rq.get("https://api.hypixel.net/v2/resources/skyblock/items")
data = a.json()

#craft
#dossier /items recipe (filname id)