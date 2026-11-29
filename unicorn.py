
import streamlit as st
import math

st.set_page_config(
    page_title="GeçerNot v1.1",
    page_icon="🦄",
    layout="centered"
)

st.title("🦄 GeçerNot v1.1")
st.subheader("Türk Dili ve Edebiyatı")

st.write(
    "İlk sınav notlarınızı girin. "
    "Program ikinci yazılı, dinleme ve konuşma "
    "sınavlarından almanız gereken en düşük ortak notu hesaplasın."
)

st.info("Yazılı %70 | Dinleme %15 | Konuşma %15")

st.divider()

st.subheader("Birinci sınav notları")

y1 = st.number_input("Birinci yazılı", min_value=0, max_value=100, value=50)
d1 = st.number_input("Birinci dinleme", min_value=0, max_value=100, value=50)
k1 = st.number_input("Birinci konuşma", min_value=0, max_value=100, value=50)

if st.button("Hedefimi Hesapla", use_container_width=True):

    gereken = math.ceil(
        (50 - 0.35*y1 - 0.075*d1 - 0.075*k1) / 0.5
    )

    st.divider()
    st.subheader("İkinci sınav hedefiniz")

    if gereken <= 0:
        st.success(
            "İkinci yazılı, dinleme ve konuşma sınavlarından "
            "0 alsanız bile 70 hedefini karşılıyorsunuz."
        )

    elif gereken <= 100:
        st.write(f"**İkinci yazılı:** En az {gereken}")
        st.write(f"**İkinci dinleme:** En az {gereken}")
        st.write(f"**İkinci konuşma:** En az {gereken}")

        st.success(
            f"Üç sınavdan da {gereken} alırsanız "
            "70 puan hedefine ulaşırsınız."
        )

    else:
        st.error(
            "İkinci üç sınavdan 100 alsanız bile "
            "70 hedefine ulaşamıyorsunuz."
        )

st.divider()

st.caption("GeçerNot v1.1 | 🦄")
st.caption("GitHub: @sverige1967")
st.caption("Basitleştirilmiş hesaplama aracıdır.")
