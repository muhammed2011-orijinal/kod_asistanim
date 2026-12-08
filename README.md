# kod_asistanim

proje yazarı: Muhammed Çifçi

# proje adı: Kod-Asistan v0.1

## proje amacı:Günlük sorunlara çözüm 

## projenin hedefleri:
** v0.1 : ** Temel selamlama ve kritik eşik
** v1.0 : ** Akıllı menü ve çoklu hesaplama modülü
** V2.0 : ** Veri saklama ve kullanıcı geçmişi özelliği
  
## proje kapsamı (Kritik Eşik Sözde Kodu)

**adım1 :** Başla

**adım2 :** saat oku

**adım3 :** yükseklik oku

**adım4 :** h>50 ise adım 7'e değilse adım 5'ye git

**adım5 :** saat=saat+1

**adım6 :** Adım 2'ye git

**adım7 :** Kapakları aç

**adım8 :** Tahliye saati ve kritik su miktarını ekrana yazdır

**adım9 :** Bitir

## Kaynakça 

* meb_programlama_temelleri_ders_kitabı (9. sınıf)

## 7. Uygulama: Kod-Asistan Basit Kayıt Akışı
```mermaid
flowchart TD
A([Başla])-->B[/Ad Oku,Soyad Oku/]
B-->C[TamAd=Ad+Soyad]
C-->D[/"Merhaba"+ TamAd/]
D-->E([Bitir])
```
