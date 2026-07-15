import streamlit as st

st.set_page_config(layout="wide")


st.header("인화여고 도서관 공식 행사 안내")

col1, col2 = st.columns([7,3])
with col1:
    keyword = st.text_input(
        "Hidden Label", label_visibility="collapsed",
        placeholder="검색어를 입력해주세요")
    with st.container() :
        title, subTitle, poster = st.columns([2,1,1])
        with title:
            st.subheader("여름맞이 책표지 창작 공모전")
            st.write("📅 2026-07-01 14:00")
        with subTitle:
            st.write("2026-07-01, 학생부")
        with poster:
            st.image("dog.jpg", width=100)        

    with st.container() :
        title2, subTitle2, poster2 = st.columns([2,1,1])
        with title2:
            st.subheader("여름맞이 책표지 창작 공모전")
            st.write("📅 2026-07-01 14:00")
        with subTitle2:
            st.write("2026-07-01, 학생부")
        with poster2:
            st.image("dog.jpg", width=100)  

    with st.container() :
        title3, subTitle3, poster3 = st.columns([2,1,1])
        with title3:
            st.subheader("여름맞이 책표지 창작 공모전")
            st.write("📅 2026-07-01 14:00")
        with subTitle3:
            st.write("2026-07-01, 학생부")
        with poster3:
            st.image("dog.jpg", width=100)  
with col2:
    st.button("행사 검색")
    st.date_input("행사 날짜")


st.page_link("/pages/board.py", label="공지사항")
