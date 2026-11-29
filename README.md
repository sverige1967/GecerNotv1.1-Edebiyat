# 🦄 GeçerNot v1.1 – Edebiyat

GeçerNot, Türk Dili ve Edebiyatı dersinde öğrencilerin ikinci sınavlarda almaları gereken minimum notu hesaplamalarına yardımcı olan Python ve Streamlit tabanlı bir uygulamadır.

## 📚 Özellikler

- Birinci yazılı, dinleme ve konuşma notlarını girme
- İkinci sınavlarda üç bölümden de alınması gereken en düşük ortak notu hesaplama
- 50 puanlık başarı hedefine göre sonuç gösterme

## ⚖️ Not Ağırlıkları

| Sınav türü | Ağırlık |
| ---------- | ------- |
| Yazılı     | %70     |
| Dinleme    | %15     |
| Konuşma    | %15     |

Ağırlıklar, MEB [Yazılı ve Uygulamalı Sınavlar Yönergesi](https://www.meb.gov.tr/yazili-ve-uygulamali-sinavlar-yonergesi-yayimlandi/haber/31189/tr)'ndeki Türk Dili ve Edebiyatı dersi oranlarına dayanır.

## 🧮 Nasıl Hesaplanır?

Hesaplama, bir dönemde **iki sınav** yapıldığını ve her bölümün (yazılı, dinleme, konuşma) iki sınavın ortalaması olduğunu varsayar. Birinci sınav notlarınız girildikten sonra, ikinci sınavların üçünden de alınması gereken en düşük ortak not bulunur.

**Örnek:** Birinci yazılı 40, dinleme 60, konuşma 70 ise ikinci sınavların her birinden en az **53** almanız gerekir. 53 ile toplam 50,25 puan olur, 52 ile 49,75 olur.

> Dersiniz için ikiden fazla sınav yapılıyorsa (örneğin haftalık ders saati 6 ve üzeri olan derslerde zümre kararıyla üçüncü bir sınav) bu hesaplama geçerli olmaz.

## 🚀 Nasıl Çalıştırılır?

1. Depodaki `unicorn.py` dosyasını açın.
2. Kodun tamamını kopyalayın.
3. [Streamlit Playground](https://streamlit.io/playground) sayfasını açın.
4. Kopyaladığınız kodu Playground'a yapıştırın.
5. Uygulamayı çalıştırın.

## 📁 Dosyalar

- `unicorn.py` – Uygulama kodu
- `requirements.txt` – Gerekli kütüphaneler (`streamlit`)

## 🛠️ Kullanılan Teknolojiler

- Python
- Streamlit

## 👨‍💻 Geliştirici

GitHub: [@sverige1967](https://github.com/sverige1967)

## ⚠️ Uyarı

GeçerNot, bilgilendirme ve tahmini hesaplama amacıyla geliştirilmiştir. Resmî not hesaplama sistemi değildir. Kesin bilgi için okulunuza ve güncel yönetmeliğe başvurun.
