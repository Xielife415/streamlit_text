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
    st.html("""
    <style>
    /* ① 右上角三个点主菜单 */
    #MainMenu,
    [data-testid="stMainMenu"] { display: none !important; }

    /* ② 右上角 Fork：只藏“带文字”的按钮，纯图标那个（GitHub）保留 */
    [data-testid="stToolbarActions"]
      [data-testid="stToolbarActionButton"]:has([data-testid="stToolbarActionButtonLabel"]) {
      display: none !important;
    }

    /* ③ 右下角 “Made with Streamlit / 社区” 徽标 */
    #viewerBadge,
    [class*="viewerBadge"],
    [data-testid="stViewerBadge"],
    a[href*="streamlit.io"] { display: none !important; }
    </style>
    """)
    st.title('欢迎来到由Xie-if开发的网站',text_alignment='center')
    st.subheader('在这里你几乎可以下载抖音大部分视频（包括其背景音乐）、图集、动图',text_alignment='center',divider='blue')
    st.subheader('跟随左上角的>>导航开始吧',text_alignment='center',divider='blue')
    st.caption('更多想法正在开发中······',text_alignment='center')
    st.subheader('注：此网站仅作为前端开发使用',text_alignment='center')
pg = st.navigation([
    st.Page(welcome_page, title="Welcome", icon="🐋"),
    st.Page(
        "Streamlit音乐.py",
        title="大肥鱼音乐网",
        icon="🎵",
    ),
    # st.Page(
    #     'Streamlit视频.py',
    #     title='大肥鱼爬虫工具(不可用,streamlit那边出了问题)',
    #     icon='🐞'
    # )
    st.Page(
        "使用DrissionPage爬取主页内容",
        title='使用DrissionPage爬取主页内容',
        icon='🐞'
    )
])
pg.run()
