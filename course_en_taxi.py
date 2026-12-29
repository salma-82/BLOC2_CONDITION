Prix_compteur=int(input("Prix au compteur :"))
Heure=int(input("Heure (0 à 23) :"))
if((Prix_compteur<0) and (Prix_compteur<23 and Prix_compteur>0)):

   if Heure<=20 and Heure>=6:
    Prix_compteur=Prix_compteur*1.5
    print("prix apayer:",Prix_compteur)
   else: 
        print("prix apayer:",Prix_compteur)
else:
  print("Erreur ")
