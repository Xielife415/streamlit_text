import streamlit as st
from DrissionPage import ChromiumPage
from urllib.parse import quote
# 页面设置
st.set_page_config(
    page_title="Music",
    page_icon="🧊",
    # 布局(wide占满全屏，centered居中布局，None默认占位 居中)
    layout="centered",
    # 控制的是侧边的状态栏
    initial_sidebar_state="expanded",
    # 本质是超链接
    menu_items={
        'Get Help': None,
        'Report a bug': None,
        'About': None
    }
)
# 标题
st.title('基于Streamlit开发的音乐平台')
st.subheader('说明：音频来源于',text_alignment='center')
st.subheader('在抖音的搜索列表结果视频',text_alignment='center')
st.subheader('对应的背景音乐，请注意甄别，音频可下载''',divider='blue',text_alignment='center')
st.subheader('==音频来源于爬虫链接==',text_alignment='center',divider='blue')
music_name = st.text_input('请输入你要搜索的音乐名字')
# 搜索栏
if music_name:
    st.write('搜索过程可能要等待几分钟')
    st.write('搜索中······')
    # 打开浏览器
    page = ChromiumPage()
    # 在此索引下找索引
    page.listen.start('/aweme/v1/web/general/search/single')
    # 将搜索列表的名字转换我url编码
    http = f'https://www.douyin.com/search/' + quote(music_name)
    # 打开变量http下的网站
    page.get(http)
    # 通过监听超时来退出while循环
    while True:
        try:
            # 设置监听时长
            data = page.listen.wait(timeout=10)
            alldata = data.response.body
            music_data = alldata['data']
            count = 0
            st.write(f'以下是搜索‘{music_name}’的结果：')
            for i in music_data[:5]:
                music_data1 = i.get('aweme_info').get('music')
                if music_data1:
                    play_url = music_data1.get('play_url')
                    if play_url:
                        url_list = play_url.get('url_list')
                        if url_list:
                            count += 1
                            music_url = url_list[0]
                            st.write(f'搜索结果{count}:')
                            st.audio(music_url)

        except Exception as e:
            st.write('搜索完成')
            break
