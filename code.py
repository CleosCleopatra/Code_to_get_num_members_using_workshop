# API base URL: 	https://finance.izettle.com/v2
#Authorisation URL: https://oauth.zettle.com/authorize
#Token URL: 	https://oauth.zettle.com/token
from dotenv import load_dotenv
import os
import requests



load_dotenv()
client_id = os.getenv("ZETTLE_OAUTH_CLIENT_ID") #env
client_secret = os.getenv("ZETTLE_OAUTH_CLIENT_SECRET") #env

auth_url = "https://oauth.zettle.com/token"

auth_response =requests.post(auth_url, data={"grant_type": "client_credentials", "client_id": client_id, "client_secret": client_secret})

print(auth_response.status_code)
print(auth_response.text)

token = auth_response.json()["access_token"]


url = "https://finance.izettle.com/purchases/v2"

import http.client

conn = http.client.HTTPSConnection("finance.izettle.com")

headers = {'Authorization' : f"Bearer {token}"}

conn.request("GET", "/purchases/v2", headers=headers)

res = conn.getresponse()
data = res.read()

data_decoded = data.decode("utf-8")
print(data_decoded)
"""
purchase_list = data_decoded.get("purchases", [])

people_that_have_bought_code = {"Metal": [], "Wood": [], "Rapid": [], "Textile": [], "Other": []}

material_types = {"Plywood": "Rapid"}

people_have_bought_date = {"Metal": [], "Wood": [], "Rapid": [], "Textile": [], "Other": []}

for purchase in purchase_list:

    conn.request("GET", "/purchases/v2/" + purchase, headers=headers)

    res = conn.getresponse()
    data_for_purchase = res.read()

    data_for_purchase_decoded = data_for_purchase.decode("utf-8")

    timestamp_loc = data_for_purchase_decoded.timestamp()
    amount_loc = data_for_purchase_decoded.amount()
    masked_card_loc = data_for_purchase_decoded.attributes.maskedPan()

    product_loc = data_for_purchase_decoded.product()

    if product_loc in material_types.keys():
        material_type = material_types[product_loc]
        people_that_have_previously_bought = people_that_have_bought_code[material_type]
        if masked_card_loc not in people_that_have_previously_bought:
            people_that_have_bought_code[material_type].append(masked_card_loc)
            people_have_bought_date[material_type].append(timestamp_loc)
    













people_that_have_bought = {"Metal": ["1891", "4845", "1152", "1152", "7699", "0641"], "Wood": ["2629", "3446", "2192", "9609", "4308", "1764"], "Rapid": ["6285", "4160", "9609", "3759", "5479", "6804", "6864", "2192", "1427", "1233", "4200", "5082", "9401", "0455", "3759", "1390", "5530", "1891", "6503", "8435", "1072", "9906", "6031", "1072", "1729", "5023", "5023", "1360", "6537", "2294", "1729", "2715", "0769", "0336", "8301", "9736", "1072", "5082", "3759", "2715", "6941", "2597", "1451"], "Textile": ["0016", "2597", "4982", "3759", "0154", "5689"], "Other": ["5014", "1600", "4061", "9420", "4061", "9508"]}

"""