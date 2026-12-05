age = int(input("yas kac?  "))

if age >= 18:
    print("ehliyet_alırsın")
else:
    print("buyumen_lazim")

birth_year = int(input("dogum yılı?  "))

calculated_age = 2026 - birth_year

print("Hesaplanan Yasiniz: ", calculated_age)
