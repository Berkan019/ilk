urunler = {
    "apple": 3,
    "banana": 5,
    "bread": 2,
    "milk": 4
}
print("alınabilir ürünler:", urunler)
#input("Sepete eklemek istediğiniz ürünleri girin (örn: apple, banana, bread): ")

sepet = {}

urun1 = input("Birinci ürünü girin: ")
urun2 = input("İkinci ürünü girin: ")
urun3 = input("Üçüncü ürünü girin: ")

if urun1 in urunler:
    sepet[urun1] = urunler[urun1]
else:
    print("Ürün bulunamadı!")

if urun2 in urunler:
    sepet[urun2] = urunler[urun2]
else:
    print("Ürün bulunamadı!")

if urun3 in urunler:
    sepet[urun3] = urunler[urun3]
else:
    print("Ürün bulunamadı!")

toplam = 0

if urun1 in urunler:
    toplam = toplam + urunler[urun1]

if urun2 in urunler:
    toplam = toplam + urunler[urun2]

if urun3 in urunler:
    toplam = toplam + urunler[urun3]

print("Your basket:", sepet)
print("Total price:", toplam, "TL")