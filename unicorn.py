import math

import streamlit as st

# --- Ayarlar: hedef ve ağırlıklar tek yerden değişir -------------------
HEDEF_PUAN = 50
AGIRLIKLAR = {"yazili": 0.70, "dinleme": 0.15, "konusma": 0.15}


def hesapla(y1, d1, k1, hedef=HEDEF_PUAN, agirliklar=AGIRLIKLAR):
    """İkinci sınavlarda üç bileşenden de alınması gereken en düşük ortak notu verir.

    Her bileşenin (yazılı, dinleme, konuşma) iki sınavın ortalaması olduğu varsayılır.
    """
    ilk = {"yazili": y1, "dinleme": d1, "konusma": k1}
    ilk_katki = sum(agirliklar[ad] / 2 * ilk[ad] for ad in ilk)
    ikinci_katsayi = sum(agirliklar.values()) / 2
    return math.ceil(round((hedef - ilk_katki) / ikinci_katsayi, 9))


def yuzde(ad):
    return round(AGIRLIKLAR[ad] * 100)


st.set_page_config(
    page_title="GeçerNot v1.1",
    page_icon="🦄",
    layout="centered",
)

st.title("🦄 GeçerNot v1.1")
st.subheader("Türk Dili ve Edebiyatı")

st.write(
    "İlk sınav notlarınızı girin. "
    "Program ikinci yazılı, dinleme ve konuşma "
    "sınavlarından almanız gereken en düşük ortak notu hesaplasın."
)

st.info(
    f"Yazılı %{yuzde('yazili')} | "
    f"Dinleme %{yuzde('dinleme')} | "
    f"Konuşma %{yuzde('konusma')}"
)
st.caption(f"Başarı hedefi: {HEDEF_PUAN} puan")

st.divider()

st.subheader("Birinci sınav notları")

y1 = st.number_input("Birinci yazılı", min_value=0, max_value=100, value=50)
d1 = st.number_input("Birinci dinleme", min_value=0, max_value=100, value=50)
k1 = st.number_input("Birinci konuşma", min_value=0, max_value=100, value=50)

if st.button("Hedefimi Hesapla", use_container_width=True):
    gereken = hesapla(y1, d1, k1)

    st.divider()
    st.subheader("İkinci sınav hedefiniz")

    if gereken <= 0:
        st.success(
            "İkinci yazılı, dinleme ve konuşma sınavlarından "
            f"0 alsanız bile {HEDEF_PUAN} puan hedefini karşılıyorsunuz."
        )
    elif gereken <= 100:
        st.write(f"**İkinci yazılı:** En az {gereken}")
        st.write(f"**İkinci dinleme:** En az {gereken}")
        st.write(f"**İkinci konuşma:** En az {gereken}")
        st.success(
            f"Üç sınavdan da {gereken} alırsanız "
            f"{HEDEF_PUAN} puan hedefine ulaşırsınız."
        )
    else:
        st.error(
            "İkinci yazılı, dinleme ve konuşma sınavlarından "
            f"100 alsanız bile {HEDEF_PUAN} puan hedefine ulaşamıyorsunuz."
        )

st.divider()

st.caption("GeçerNot v1.1 | 🦄")
st.caption("GitHub: @sverige1967")
st.caption("Basitleştirilmiş hesaplama aracıdır.")
