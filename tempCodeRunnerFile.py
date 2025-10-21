try:
    panjang_input = int(input("Memasukan panjang (cm):"))
    lebar_input = int(input("Masukan lebar (cm):"))

    pp = PersegiPanjang(panjang_input, lebar_input)
    print("Keliling:", pp.keliling(), "cm")
    print("Luas:", pp.luas(), "cm^2")


except ValueError:
    print("Input harus berupa angka. ")
