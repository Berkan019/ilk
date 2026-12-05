kutuphane = {
    "python101": "Available",
    "datascience": "Borrowed",
    "algorithms": "Available"
}
print("Welcome to the Library!")


secim = input("1- Add Book\n2- Borrow Book\n3- Return Book\n4- View Books\n5- Exit\n")

if secim == "1":
    kitap = input("Book name: ").lower()

    if kitap not in kutuphane:
        kutuphane[kitap] = "Available"
        print("Book added!")
    else:
        print("Book already exists!")

elif secim == "2":
    kitap = input("Book name: ").lower()

    if kitap in kutuphane:
        kutuphane[kitap] = "Borrowed"
        print("Book borrowed!")
    else:
        print("Book not found!")

elif secim == "3":
    kitap = input("Book name: ").lower()

    if kitap in kutuphane:
        kutuphane[kitap] = "Available"
        print("Book returned!")
    else:
        print("Book not found!")

elif secim == "4":
    print(kutuphane)

elif secim == "5":
    print("Goodbye!")

print("Thank you for using the Library System!\n ","Current book statuses:", kutuphane)