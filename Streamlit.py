import streamlit as st
import requests
import re
from urllib.parse import quote
# 页面设置
st.set_page_config(
    page_title="大肥鱼音乐网",
    page_icon="🎵",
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
st.title('大肥鱼音乐网',text_alignment="center")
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
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36 Edg/155.0.0.0',
        "cookie": "__ac_nonce=06adad36a009c274a5549; __ac_signature=_02B4Z6wo00f01hsj5SgAAIDDlmOcu-1E-E4bA-GAAOwg2a; enter_pc_once=1; web_sign_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ2IjoxLCJpZCI6Ijc2OTk2OTg5NTE5NzY3NjQ5MzciLCJkIjowLCJzIjoiIiwidHMiOjE3OTI3MjU4Njd9.BFjJH7cEQrpLWUEnYqMm_H2uyN_CeU3jLlna8UdZBZI; UIFID_TEMP=c8ccd135b9ded2d8b409ba6e99a2ddb122f28973ec02709632cf5d118e54b4b5dfd7d9937aa5ced8b654f73f60094ec7ea90ecf6f1f3935e9da124bb8d06910578c637d7d0c0b9a5b87f5eff01c91c611732f968b380422ee2be3c33e9622d26daf220fcffb696981c282a956c81adf7; s_v_web_id=verify_mvkep1hw_p9GJdVzc_xF8D_4nt9_AY3J_b12evWY02kBu; douyin.com; device_web_cpu_core=24; device_web_memory_size=16; architecture=amd64; is_support_rtm_web_ts=1; dy_swidth=1707; dy_sheight=1067; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1707%2C%5C%22screen_height%5C%22%3A1067%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A24%2C%5C%22device_memory%5C%22%3A16%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A100%7D%22; strategyABtestKey=%221792725872.176%22; fpk1=U2FsdGVkX1/SyDi5tbV6AhtPp5/wjsI5H4W/cQT0qZkvn9HqSrhfWMdJ2eKrR9CeE2jNqQjkJ7xK2TLgEvaoOw==; fpk2=95579e9093ffdc0626a0f044fc254a2f; passport_csrf_token=57725a112257ea6493b1ec887fff1562; passport_csrf_token_default=57725a112257ea6493b1ec887fff1562; is_dash_user=1; bd_ticket_guard_regenerate_keys_time=2026-10-23/11:24:35; bd_ticket_guard_client_web_domain=2; sdk_source_info=7e276470716a68645a606960273f276364697660272927676c715a6d6069756077273f276364697660272927666d776a68605a607d71606b766c6a6b5a7666776c7571273f275e58272927666a6b766a69605a696c6061273f27636469766027292762696a6764695a7364776c6467696076273f275e582729277672715a646971273f2763646976602729277f6b5a666475273f2763646976602729276d6a6e5a6b6a716c273f2763646976602729276c6b6f5a7f6367273f27636469766027292771273f2734343533323d303732373c3234272927676c715a75776a716a666a69273f2763646976602778; bit_env=FBYLuyN7U8GEeviSqIptsqVfLrfWbmbEiC30ACJiFgs5llenwuFtF0F5JIpZzd97IHcsZfycbbUlB7KCVUPUadZFPXXDZ29EjnkvbUGvtqE-Il9gkZuYvbitpsww_18N3uUMwklVBgEtms3Eiy4RnfL2j_L-YmVmmvqN3MpKy3RYSBWQXawfiO_W2mTxJR5bqdMWLRPR5tfjmPtPDRtmG-3IBvwkrPUmyfaBWPmI2zNK0GIWAMe7BrLn9m2tSSR7ahiMFV_-Dptjz2aJjK89iFxJWESAT-l4-mPS2vH9eV03pzF9zbcjUDoIzq-1d-VNYnGG2UkcVWPpT8OeqZ7eDsocJN4NdiqFYcTiC9_p1WzEhxDEUnMpo8mZ0GZ8aR10jRTbBwXZYSQfIvK7NnjbSZndiwuErV9nsA2lky1a1m16R0KOENddPIlzRmWdaKRZTSDFwxaUP0rjqz2mkSFX1kN6sUlBkLIGz9J5d7vKn34-X-3qg9BNE0CGNg_kS_9_RbzQAqex_TzgTy6SzcP3iR3aCOVcRH4GQb6s76Xftlo%3D; gulu_source_res=eyJwX2luIjoiNzQ3Y2NkNjA3NTljYTg2MTdkZTkzMzU0MTYwNGVkYTc0ZmFkNDE1MGFiNTI2ZTBkYmZkMDA4ZDUxZWE5NzUzZCJ9; passport_auth_mix_state=t43dwkkk334nrws2o7ye1v5r9ovv7b1q; passport_assist_user=CkFNsyAFTGlXbka_30cuGhE_rOrx6cmNmnTYbDEKGpdQ2GMAMtKjbIcFSa_lFjVPWa9dH-2KnpA0Sx0j6wXPyANb0hpKCjwAAAAAAAAAAAAAUQ0PnhKdtNOHCEdGeNQ7tuelx9XDlozLfegxxXslKoAdig0fKIMDNYuLkCqvuXUzF3QQxdOfDhiJr9ZUIAEiAQOyqw0A; n_mh=ADjOvebEuUM6Pv-Wra2LQpiD_M8efs0jEPeWmRfCpqA; uid_tt=738167fc08db61b27e72f501734d83d0; uid_tt_ss=738167fc08db61b27e72f501734d83d0; sid_tt=1241dadcaa9a33bcddc6c6eaaa5b7b6a; sessionid=1241dadcaa9a33bcddc6c6eaaa5b7b6a; sessionid_ss=1241dadcaa9a33bcddc6c6eaaa5b7b6a; is_staff_user=false; has_biz_token=false; bd_ticket_guard_web_domain=2; login_time=1792725893497; publish_badge_show_info=%220%2C0%2C0%2C1792725893868%22; DiscoverFeedExposedAd=%7B%7D; bd_ticket_guide_tool=0; _bd_ticket_crypt_cookie=95497db6b4af37bfcd725d0594e00b5c; __security_mc_1_s_sdk_sign_data_key_web_protect=25eca123-425b-96ef; __security_mc_1_s_sdk_cert_key=b232dae6-43b0-a8d9; __security_mc_1_s_sdk_crypt_sdk=c1e1fe66-4794-90f8; __security_server_data_status=1; UIFID=c8ccd135b9ded2d8b409ba6e99a2ddb122f28973ec02709632cf5d118e54b4b5dfd7d9937aa5ced8b654f73f60094ec7ea90ecf6f1f3935e9da124bb8d0691057e6cbb0af391df34875229330dad758fa9e42cc3a5c432c0c78fef618b65f28db9d2512af6950ff17f1d3436b2a753e91fbd5176826bd2f2ea2af70faa64efa380564639320bef9592491a987ce0cad4aa2a636fa8b7490ccfe82c49316d22d83953ddedb6f2b51ccf6da6e436bdc6890689f049f66be321db47bbd58af6d1b3; SelfTabRedDotControl=%5B%7B%22id%22%3A%227273421482280110140%22%2C%22u%22%3A918%2C%22c%22%3A0%7D%2C%7B%22id%22%3A%227580268409993857051%22%2C%22u%22%3A71%2C%22c%22%3A0%7D%2C%7B%22id%22%3A%227442661107220613159%22%2C%22u%22%3A92%2C%22c%22%3A0%7D%5D; FOLLOW_NUMBER_YELLOW_POINT_INFO=%22MS4wLjABAAAABFbtX6En4K5YEcwktUZYlAATbpfRrUpUxInbD1WCXb03yGGc_i0Q8O5nRvlZ8SqJ%2F1792771200000%2F0%2F1792725896595%2F0%22; sid_guard=1241dadcaa9a33bcddc6c6eaaa5b7b6a%7C1792725898%7C5183996%7CTue%2C+22-Dec-2026+03%3A24%3A54+GMT; session_tlb_tag=sttt%7C13%7CEkHa3KqaM7zdxsbqqlt7av_________gkEBXzLBwoj_F0eKUD8mnergA2cS5q5Eq1dtGxef2ceM%3D; sid_ucp_v1=1.0.0-KDQyNWRhN2MwNzlkMzk3NDY3NGY1YmJjOGNhMWJmZDNjYWM5YmI5ZTIKIQju7NCH4vX_BBCKp-vWBhjvMSAMMMmgiP8FOAdA9AdIBBoCbHEiIDEyNDFkYWRjYWE5YTMzYmNkZGM2YzZlYWFhNWI3YjZh; ssid_ucp_v1=1.0.0-KDQyNWRhN2MwNzlkMzk3NDY3NGY1YmJjOGNhMWJmZDNjYWM5YmI5ZTIKIQju7NCH4vX_BBCKp-vWBhjvMSAMMMmgiP8FOAdA9AdIBBoCbHEiIDEyNDFkYWRjYWE5YTMzYmNkZGM2YzZlYWFhNWI3YjZh; is_dbsc=true; x_tt_token=001241dadcaa9a33bcddc6c6eaaa5b7b6a05496121ff4fff1ed3fba24f01568fd52f2558d3747731a20fdf06aa72aac8453c24394757ba5c37688ee6387aa8f0b752d9b4b185b53e9a5df039b8703c266df234b5981e659ff0079130535b0abd33172--0a490a2045b73a329c8ce378730f04b4e122c5824e0cf0b6c1a8b61ec69a5c9ddd39abdd122068a3919d21d0d2f9c14a9bd672c5f1f8be94f67479646f3b1c1e39bdc1db06ee18f6b4d309-3.0.4; ttwid=1%7Ck5HBcidjlobl-IFemUBu6HXb9a3Z1z6g4cKNPK2a0zc%7C1792725899%7Cbad12ea68f9a8b5172c0b59c8d678f826eb165519cc01e3f911bb3da399d714d; bd_ticket_guard_generate_ticket_time=2026-10-23/11:25:02; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAABFbtX6En4K5YEcwktUZYlAATbpfRrUpUxInbD1WCXb03yGGc_i0Q8O5nRvlZ8SqJ%2F1792771200000%2F0%2F1792725909972%2F0%22; my_rd=2; home_can_add_dy_2_desktop=%221%22; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCQm1yOVJRNUR4YWFSajk3c0dQYzZEVStsYzlXY3gvV01pQ205S1hFRXJkWm9qYkJwcDBqOWhjb01JdkJJeDRxd0FsdWk2c1l5ZktlNW1BRTRlT0J5MEU9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D; biz_trace_id=b6b626ec; odin_tt=19b99a06a9809c6f856c44a6a2992870501e92bc926230dee680611e1035fba54c1f388ed2736587c31cc6b1a1d4ec157c416ffa7601ab13ee1744c1cfe0dcc9; bd-web-sign-page-guard=eyJ0c19zaWduIjoidHMuMi5hOTg2YTJkMmQxNDM5NDRjMDY3YTEwNjI0NWYzNjJhYWMwM2JiOTE0ZDc0YjU2MjJjMTY3MjBjNzNiNDZhODQxYzRmYmU4N2QyMzE5Y2YwNTMxODYyNGNlZGExNDkxMWNhNDA2ZGVkYmViZWRkYjJlMzBmY2U4ZDRmYTAyNTc1ZCIsIndlYl92ZXJzaW9uIjoiMiIsInJlZV9wdWJsaWNfa2V5IjoiQkJtcjlSUTVEeGFhUmo5N3NHUGM2RFUrbGM5V2N4L1dNaUNtOUtYRUVyZFpvamJCcHAwajloY29NSXZCSXg0cXdBbHVpNnNZeWZLZTVtQUU0ZU9CeTBFPSIsIndlYl9zaWduX3R5cGUiOiIxIiwicmVxX2NvbnRlbnQiOiJ0aWNrZXQsZG9tYWluLHRpbWVzdGFtcCIsInJlcV9zaWduIjoibzFsN0x1ZGdkYll1aFdnRWpEb2pCcXNOWmxicmpndXVOeHY3UEZYeFg5dz0iLCJ0aW1lc3RhbXAiOjE3OTI3MjU5NTUsInRfdHJ1c3QiOjF9; IsDouyinActive=true"
    }
    response = requests.get(http, headers=headers)
    r = r'data.*?aweme_info.*?music.*?play_url.*?"url_list":\["(.*?)",.*?\]'
    music_url_list = re.findall(r, response.text)
    return music_url_list
# 搜索栏
music_name = st.text_input('请输入你要搜索的音乐名字')
if music_name:
    st.write('此过程需要等待一会，搜索中······')
    music_url_list = get_music(music_name)
    st.write(f'下列是搜索‘{music_name}’的结果')
    count = 0
    for url in music_url_list:
        count += 1
        st.write(f'搜索结果{count}:')
        st.audio(url)
