dosya = open("kalp.png", "rb")

imza = dosya.read(8)
print("Dosya İmzası:", imza.hex())

if imza == b'\x89PNG\r\n\x1a\n':
    print("Bu geçerli bir PNG dosyasıdır.")
else:
    print("PNG dosyası değil.")

print("---")

blok_sayisi = 1

while True:
    uzunluk_bayti = dosya.read(4)
    
    if len(uzunluk_bayti) == 0:
        break
        
    uzunluk = int.from_bytes(uzunluk_bayti, "big")
    blok_adi = dosya.read(4).decode("ascii")
    dosya.read(uzunluk)
    crc = dosya.read(4).hex()
    
    print(blok_sayisi, ". Blok:", blok_adi, "| Boyut:", uzunluk, "bayt | CRC:", crc)
    
    blok_sayisi = blok_sayisi + 1
    
    if blok_adi == "IEND":
        break

dosya.close()
