# PNG Dosya Yapısı Analizi

Bu projede, kendi oluşturduğum bir PNG dosyasının (`kalp.png`) ikili (binary) düzeydeki iç yapısı **Python** ve **Hex Editör** kullanılarak incelenmiştir.

## 1. PNG Blok Yapısı Şeması

PNG dosyaları, en başta bulunan 8 baytlık sabit imzanın ardından gelen ve her biri `Uzunluk (4 bayt) + Blok Adı (4 bayt) + Veri + CRC (4 bayt)` formatında dizilen bloklardan (chunks) oluşur. İncelenen `kalp.png` dosyasının blok yapısı şöyledir:

```text
+-------------------------------------------------------------------+
|                     PNG DOSYA İMZASI (8 Bayt)                     |
|                       89 50 4E 47 0D 0A 1A 0A                     |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
| 1. BLOK: IHDR (Başlık Bilgisi)                                    |
| [Uzunluk: 13 Bayt] | [Tip: IHDR] | [Genişlik, Yükseklik...] | [CRC]|
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
| 2. YARDIMCI BLOKLAR: sRGB, gAMA, pHYs                             |
| [Renk Uzayı, Gama Parlaklığı ve Piksel Çözünürlük Bilgileri]      |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
| 3. BLOK: IDAT (Sıkıştırılmış Piksel Verisi)                       |
| [Uzunluk: X Bayt]  | [Tip: IDAT] | [Sıkıştırılmış Görüntü]  | [CRC]|
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
| 4. BLOK: IEND (Dosya Sonu)                                        |
| [Uzunluk: 0 Bayt]  | [Tip: IEND] | [Veri Yok]               | [CRC]|
+-------------------------------------------------------------------+
