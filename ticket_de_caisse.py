article=input("Donner l'article du client: ")
prix=float(input("Donner le prix d'article: "))
quantité=float(input("Donner la quantité: "))

total= prix*quantité
remise= total * 10 / 100
payer = total + remise
print(f"Article:  {article}" )
print(f"Prix:  {prix} ")
print(f"Quantité :   {quantité}")
print(f"Remise en % :  {remise}")
print(f"Total   :  {total} DH")
print(f"À payer :  {payer} DH")

