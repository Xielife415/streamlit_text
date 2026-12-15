import streamlit as st
import requests
import re
from urllib.parse import quote
# 页面设置
st.set_page_config(
    page_title="大肥鱼音乐网",
    page_icon="🎵",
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
# 标题
st.caption('网站由 Xie-if 开发',text_alignment='center')
st.title('🐋大肥鱼音乐网',text_alignment="center")
st.subheader('说明：音频来源于',text_alignment='center')
st.subheader('“在抖音的搜索列表结果视频”',text_alignment='center')
st.subheader('对应的背景音乐，请注意甄别',text_alignment='center')
st.subheader('音频不一定是对应音乐的完整版，音频可下载',text_alignment='center',divider='blue')
st.caption('注:音频来源于爬虫链接',text_alignment='center')
@st.cache_data()
def get_music(music_name):
    url_name = quote(music_name)
    http = f'https://www.douyin.com/aweme/v1/web/general/search/stream/?aid=6383&browser_language=zh-CN&browser_name=Edge&browser_online=true&browser_platform=Win32&browser_version=158.0.0.0&channel=channel_pc_web&cookie_enabled=true&count=10&cpu_core_num=24&device_memory=16&device_platform=webapp&disable_rs=0&downlink=10&effective_type=4g&enable_history=1&engine_name=Blink&engine_version=158.0.0.0&from_group_id=&is_filter_search=0&keyword={url_name}&list_type=single&need_filter_settings=1&offset=0&os_name=Windows&os_version=10&pc_client_type=1&pc_libra_divert=Windows&pc_search_top_1_params=%7B%22enable_ai_search_top_1%22%3A1%7D&platform=PC&query_correct_type=1&round_trip_time=150&screen_height=1067&screen_width=1707&search_channel=aweme_general&search_source=normal_search&support_dash=1&support_h265=0&uifid=c8ccd135b9ded2d8b409ba6e99a2ddb122f28973ec02709632cf5d118e54b4b5dfd7d9937aa5ced8b654f73f60094ec7ea90ecf6f1f3935e9da124bb8d0691057e6cbb0af391df34875229330dad758fa9e42cc3a5c432c0c78fef618b65f28db9d2512af6950ff17f1d3436b2a753e91fbd5176826bd2f2ea2af70faa64efa380564639320bef9592491a987ce0cad4aa2a636fa8b7490ccfe82c49316d22d83953ddedb6f2b51ccf6da6e436bdc6890689f049f66be321db47bbd58af6d1b3&update_version_code=0&version_code=190600&version_name=19.6.0&webid=7699698951976764937&msToken=BCYLmPXB20axhtGDN8zfqoXRnqILQzK_qr3OR3s2cA0JuZhVQP8pFrRGxr5I1QksJVaqgGdz720YIXMAlIzhhn_Px7t3KY2NnRaTEI5FWofIB2hQ70zsEhhLGSD4xuZ67ohnoUMND3-zwxo5dTXvQdcyGg7o81WzPJm6dUY9qj7OdZaEBs7MXyU%3D&a_bogus=YX0RgFtLmZmVOdKtmCcEt9rldXglrPWyNpTdbwlltxihLw0c9WPUuNGIroLfsijsBmpiiHV7NEt%2FYExcZzthpCHpFmkDuB0Ws055VgmL2qw2PewkLqRgeL0FLwszU5Xia55JiAsvZU791VQWE3QY%2F-AJSC9KQRgZMqC6kozcEIGV10glE3clPpGdThaPUU2G&verifyFp=verify_mvkep1hw_p9GJdVzc_xF8D_4nt9_AY3J_b12evWY02kBu&fp=verify_mvkep1hw_p9GJdVzc_xF8D_4nt9_AY3J_b12evWY02kBu'
    headers = {
        'referer': http,
        'user-agent': st.secrets['USER_AGENT'],
        "cookie": st.secrets['DOUYIN_COOKIE']
}
    response = requests.get(http, headers=headers)
    r = r'data.*?aweme_info.*?music.*?play_url.*?"url_list":\["(.*?)",.*?\]'
    music_url_list = re.findall(r, response.text)
    return music_url_list
# 搜索栏
col1,col2 = st.columns([0.9,0.1],vertical_alignment='bottom',width='stretch')
with col1:
    music_name = st.text_input('搜索栏',placeholder='请输入你要搜索的音乐')
with col2:
    btn1 = st.button('搜索',width=70)
if music_name and btn1:
    st.write('此过程需要等待一会，搜索中······')
    music_url_list = get_music(music_name)
    st.write(f'下列是搜索‘{music_name}’的结果')
    count = 0
    for url in music_url_list:
        count += 1
        st.write(f'搜索结果{count}:')
        st.audio(url)
