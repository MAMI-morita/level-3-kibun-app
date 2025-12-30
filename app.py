import streamlit as st

st.title("😊 今日の気分チェッカー")

st.write("今日の気分はどう？")

kibun = st.select_slider(
    "えらんでね！",
    options=["😢 かなしい", "😟 ちょっとかなしい", "😐 ふつう", "😊 うれしい", "🤩 とってもうれしい"]
)

if st.button("けっかを見る"):
    if "とっても" in kibun:
        st.success("🎉 さいこう！その気分をたいせつにしてね！")
        st.balloons()
    elif "うれしい" in kibun:
        st.success("😊 いいね！今日もがんばろう！")
    elif "ふつう" in kibun:
        st.info("😐 ふつうもだいじだよ！")
    elif "ちょっと" in kibun:
        st.warning("😟 だいじょうぶ？今日は好きなことしよう！")
    else:
        st.error("😢 元気出して！明日はいい日になるよ！")
