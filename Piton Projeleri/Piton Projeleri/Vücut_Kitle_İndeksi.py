
isim = input ("isim giriniz: ")
kilo = float (input ("Kilo giriniz: "))
boy = int(input("Boy giriniz (cm): ")) / 100
vki = round(kilo/((boy)**2), 2)
kisi = {isim:vki}
print(list(kisi.keys())[0], list(kisi.values())[0])








