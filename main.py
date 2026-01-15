import fuggvenyek

k,szl=fuggvenyek.beolvas()

szotar=fuggvenyek.szotar_eloallitas(k,szl)
print(szotar)
max_ertek, max_hely=fuggvenyek.maxkereses(szotar)
print(max_hely,max_ertek)

