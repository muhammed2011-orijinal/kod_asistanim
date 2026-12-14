# Uzay Gemisi Görevi Oyunu
print("=== UZAY GEMİSİ GÖREVİNE HOŞ GELDİN ===")

gemi_adi = input(" Orion ")
baslangic_yakit = 100
baslangic_puan = 0
print("f\nKaptan, {gemi_adi} gemisi kalkışa hazır! Başlangıç yakıtın: {baslangic_yakit} ")

# 1. Aşama: Asteroit Kuşağı (İşlem Önceliği ve operatör kullanımı)
print("\n--- 1. BÖLGE: ASTEROİT KUŞAĞI ---")
hiz = float(input("Motor hızını seç (1 ile 10 arası bir sayı): "))
kalkan = float(input("Kalkan gücünü seç (1 ile 10 arası bir sayı): "))

# Parantez kullanarak önce toplam enerjiyi hesaplıyoruz
harcanan_yakit = (hiz + kalkan) * 2,5
kalan_yakit = baslangic_yakit - harcanan_yakit

# Puan hesaplama (hızın karesi + kalkan bonusu)
kazanilan_puan = (hiz * hiz) + (kalkan * 5)
toplam_puan = baslangic_puan + kazanilan_puan

print(f"\Asteroit kuşağını geçtin! Harcanan yakıt: {harcanan_yakit} ")
print(f"Kalan yakıt: {kalan_yakit} | Güncel puan: {toplam_puan:.2f}")

# 2. Aşama: Karadelik Çekimi ve Görev Sonu Kontrolü
if kalan_yakit > 0
   print(f\n--- 2. BÖLGE: YENİ GEZEGEN İNİŞİ ---")
   inis_acisi = float(input("İniş açışını gir (10 ile 90 arası): "))
   son_yakit = kalan_yakit - (inis_acisi / 3)
   final_puan = toplam_puan + (son_yakit * 2)
if son_yakit > 0
   print(f"\nTEBRİKLER! {gemi_adi} gezegene başarıyla indi. ")
   print(f"Kalan yakıt: {son_yakit:.2f} | Final skoru: {final_puan:.2f}
 else:
      print(f"\nOYUN BİTTİ! İniş sırasında {gemi_adi} gemisinin yakıtı tükendi. ")
else:
     print(f"\nOYUN BİTTİ! Asteroit kuşağında yakıtın bitti ve uzayda mahsur kaldın. ")
 
