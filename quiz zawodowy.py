policjant = 0
lekarz = 0
weterynarz = 0
odp1 = input(
"Wolisz pracę:\n"
"A.pełną adrenaliny\n"
"B. spokojną i ustatkowaną\n").upper()
if odp1 == "A":
        policjant += 2
        weterynarz += 2
elif odp1 == "B":
        lekarz += 1
else:
    print("nie ma takiej opcji")
odp2 = input(         
        "Czy lubisz pomagać ludzioma:\n"
        "A.Tak, bardzo\n"
        "B.Nie przeszkadza mi to\n").upper()
if odp2 == "A":
      lekarz += 2
elif odp2 == "B":
        policjant += 1
else:
        print("nie ma takiej opcji")
odp3 = input("Lubisz zwierzęta:\n" \
    "A.tak,kocham\n"
    "b.Lubię\n").upper()
if odp3 == "A":    
        weterynarz += 2
elif odp3 == "B":
       weterynarz += 1
else:
        print("nie ma takiej opcji")
if  weterynarz > policjant and weterynarz > lekarz:
        print("będziesz dobrym weterynarzem")
elif policjant > lekarz and policjant > weterynarz:
        print("będziesz dobrym policjantem")
elif lekarz > policjant and lekarz > weterynarz:
    print("będziesz dobrym lekarzem")
else: 
        print("jesteś uzdolniony pod każdym względem!")


