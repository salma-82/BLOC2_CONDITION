nbr_1=int (input("Premier nombre : "))
nbr_2=int (input("Deuxième nombre : "))
if( nbr_1 >0 and nbr_2 >0) or nbr_1 <0 and nbr_2 <0:
    print("Produit positif")
elif nbr_1 <0 and nbr_2 >0 or nbr_1 >0 and nbr_2 <0:
    print("Produit négatif")
else :
    print("Produit nul")