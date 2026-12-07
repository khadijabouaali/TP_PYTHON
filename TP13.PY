montant_mad = float(input("Montant en MAD : ")) 
taux = float(input("Taux de conversion MAD -> EUR : ")) 
montant_eur = montant_mad * taux 
print(montant_mad, "MAD =", montant_eur, "EUR")