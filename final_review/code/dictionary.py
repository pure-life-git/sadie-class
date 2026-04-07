drinks = {"soda": "coke", "tea": "peppermint", "milk": "whole"}

print(drinks["soda"])

drinks["soda"] = "pepsi"

print(drinks["soda"])

drinks["la croix"] = "pamplemousse"

if "la croix" in drinks:
    print("Sparkling water!")
