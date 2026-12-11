import streamlit as st
def welcome_page():
    st.set_page_config(
        page_title="大肥鱼工具箱",
        page_icon="🐋",
        layout="centered",
        initial_sidebar_state="expanded",
        menu_items={
            'Get Help': None,
            'Report a bug': None,
            'About': None
        }
    )
    st.title('欢迎来到由Xie-if开发的网站',text_alignment='center')
    st.subheader('在这里你几乎可以下载抖音大部分视频（包括其背景音乐）、图集、动图',text_alignment='center',divider='blue')
    st.subheader('跟随左边的导航开始吧',text_alignment='center',divider='blue')
    st.caption('更多想法正在开发中······',text_alignment='center')
pg = st.navigation([
    st.Page(welcome_page, title="Welcome", icon="🐋"),
    st.Page(
        "Streamlit音乐.py",
        title="大肥鱼音乐网",
        icon="🎵",
    ),
    st.Page(
        'Streamlit视频.py',
        title='大肥鱼爬虫工具',
        icon='🐞'
    )
])
pg.run()
