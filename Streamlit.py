import streamlit as st
import requests
st.set_page_config(
    page_title="Streamlit 测试",
    page_icon="🧊",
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
# 大标题
st.write('警告：此网站为编程练习，内容无任何关联，其次，点开这个网站不给我微信发送111，不是la就是gay（别侥幸，我看得到）')
st.header('基于Streamlit开发的音乐网站')
# 段落文字
st.write('布偶猫，被誉为“猫中仙女”，以其优雅的外表和温顺的性格成为最受欢迎的宠物猫之一。')
st.write('它们体型较大，成年后可达10-20斤，拥有深邃的蓝色眼眸和柔顺的中长毛，\
毛色多为双色、手套色或重点色，宛如戴着一副可爱的面具。最迷人的是其松弛柔软的体态，当你抱起它时，\
它会像布偶一样全身放松，信赖地偎依在主人怀中，“布偶"之名便由此而来。')
st.write('性格是布偶猫最大的魅力。它们极度温顺、安静且粘人，被称为”小狗猫”，喜欢跟随主人走动，享受陪伴。\
它们通常脾气极好，忍耐力强，能与儿童和其他宠物友好相处，是理想的家庭伴侣。\
其轻柔的叫声和爱撒娇的天性，能带给主人无尽的温暖与治愈。')
st.write('养护方面，需要定期梳理其丰厚毛发以防止打结，并提供足够的关注与互动。\
拥有一只布偶猫，就如同拥有了一位温柔优雅、终生依恋的毛茸茸家人。')

# # 图片
# st.image('streamlit素材/2026-06-25_20.54.34.png',width=500,)
# # 音频
st.write('我好想你')
st.audio('https://sf11-cdn-tos.douyinstatic.com/obj/ies-music/7703137104792210186.mp3')
# # 视频
# http = r'https://v11-weba.douyinvod.com/9d45781a82194668c3bc33c1811b0c76/6b16df7d/video/tos/cn/tos-cn-ve-15/oUmlDwLIDIfs6n0lAPFgCE99YBfsqmAQEBg0A5/?a=6383\u0026ch=11\u0026cr=3\u0026dr=0\u0026lr=all\u0026cd=0%7C0%7C0%7C3\u0026cv=1\u0026br=504\u0026bt=504\u0026cs=0\u0026ds=4\u0026ft=4TMWc6DhppftafLBMsR.C_fauVq0In_eDV2c6BhuidCv7QdHDDsEqK7xczi0cusZ.\u0026mime_type=video_mp4\u0026qs=0\u0026rc=ZzRlNTtoaTw2NjY5Z2dmaUBpamZkOXQ5cnlqZTMzNGkzM0AwYzQ1MS0xXzUxX2EwLTEuYSNiY2YvMmRjZmdhLS1kLS9zcw%3D%3D\u0026btag=80000e00030000\u0026cquery=100K_100o_101n_100B_100H\u0026dy_q=1796650004\u0026feature_id=37f92ebd2877ae8e7eba995d406c5150\u0026l=2026120721264495C9D8D50EED38C7706E'
# headers = {
#         'referer': http,
#         'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36 Edg/155.0.0.0',
#         "cookie": "__ac_nonce=06adad36a009c274a5549; __ac_signature=_02B4Z6wo00f01hsj5SgAAIDDlmOcu-1E-E4bA-GAAOwg2a; enter_pc_once=1; web_sign_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ2IjoxLCJpZCI6Ijc2OTk2OTg5NTE5NzY3NjQ5MzciLCJkIjowLCJzIjoiIiwidHMiOjE3OTI3MjU4Njd9.BFjJH7cEQrpLWUEnYqMm_H2uyN_CeU3jLlna8UdZBZI; UIFID_TEMP=c8ccd135b9ded2d8b409ba6e99a2ddb122f28973ec02709632cf5d118e54b4b5dfd7d9937aa5ced8b654f73f60094ec7ea90ecf6f1f3935e9da124bb8d06910578c637d7d0c0b9a5b87f5eff01c91c611732f968b380422ee2be3c33e9622d26daf220fcffb696981c282a956c81adf7; s_v_web_id=verify_mvkep1hw_p9GJdVzc_xF8D_4nt9_AY3J_b12evWY02kBu; douyin.com; device_web_cpu_core=24; device_web_memory_size=16; architecture=amd64; is_support_rtm_web_ts=1; dy_swidth=1707; dy_sheight=1067; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1707%2C%5C%22screen_height%5C%22%3A1067%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A24%2C%5C%22device_memory%5C%22%3A16%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A100%7D%22; strategyABtestKey=%221792725872.176%22; fpk1=U2FsdGVkX1/SyDi5tbV6AhtPp5/wjsI5H4W/cQT0qZkvn9HqSrhfWMdJ2eKrR9CeE2jNqQjkJ7xK2TLgEvaoOw==; fpk2=95579e9093ffdc0626a0f044fc254a2f; passport_csrf_token=57725a112257ea6493b1ec887fff1562; passport_csrf_token_default=57725a112257ea6493b1ec887fff1562; is_dash_user=1; bd_ticket_guard_regenerate_keys_time=2026-10-23/11:24:35; bd_ticket_guard_client_web_domain=2; sdk_source_info=7e276470716a68645a606960273f276364697660272927676c715a6d6069756077273f276364697660272927666d776a68605a607d71606b766c6a6b5a7666776c7571273f275e58272927666a6b766a69605a696c6061273f27636469766027292762696a6764695a7364776c6467696076273f275e582729277672715a646971273f2763646976602729277f6b5a666475273f2763646976602729276d6a6e5a6b6a716c273f2763646976602729276c6b6f5a7f6367273f27636469766027292771273f2734343533323d303732373c3234272927676c715a75776a716a666a69273f2763646976602778; bit_env=FBYLuyN7U8GEeviSqIptsqVfLrfWbmbEiC30ACJiFgs5llenwuFtF0F5JIpZzd97IHcsZfycbbUlB7KCVUPUadZFPXXDZ29EjnkvbUGvtqE-Il9gkZuYvbitpsww_18N3uUMwklVBgEtms3Eiy4RnfL2j_L-YmVmmvqN3MpKy3RYSBWQXawfiO_W2mTxJR5bqdMWLRPR5tfjmPtPDRtmG-3IBvwkrPUmyfaBWPmI2zNK0GIWAMe7BrLn9m2tSSR7ahiMFV_-Dptjz2aJjK89iFxJWESAT-l4-mPS2vH9eV03pzF9zbcjUDoIzq-1d-VNYnGG2UkcVWPpT8OeqZ7eDsocJN4NdiqFYcTiC9_p1WzEhxDEUnMpo8mZ0GZ8aR10jRTbBwXZYSQfIvK7NnjbSZndiwuErV9nsA2lky1a1m16R0KOENddPIlzRmWdaKRZTSDFwxaUP0rjqz2mkSFX1kN6sUlBkLIGz9J5d7vKn34-X-3qg9BNE0CGNg_kS_9_RbzQAqex_TzgTy6SzcP3iR3aCOVcRH4GQb6s76Xftlo%3D; gulu_source_res=eyJwX2luIjoiNzQ3Y2NkNjA3NTljYTg2MTdkZTkzMzU0MTYwNGVkYTc0ZmFkNDE1MGFiNTI2ZTBkYmZkMDA4ZDUxZWE5NzUzZCJ9; passport_auth_mix_state=t43dwkkk334nrws2o7ye1v5r9ovv7b1q; passport_assist_user=CkFNsyAFTGlXbka_30cuGhE_rOrx6cmNmnTYbDEKGpdQ2GMAMtKjbIcFSa_lFjVPWa9dH-2KnpA0Sx0j6wXPyANb0hpKCjwAAAAAAAAAAAAAUQ0PnhKdtNOHCEdGeNQ7tuelx9XDlozLfegxxXslKoAdig0fKIMDNYuLkCqvuXUzF3QQxdOfDhiJr9ZUIAEiAQOyqw0A; n_mh=ADjOvebEuUM6Pv-Wra2LQpiD_M8efs0jEPeWmRfCpqA; uid_tt=738167fc08db61b27e72f501734d83d0; uid_tt_ss=738167fc08db61b27e72f501734d83d0; sid_tt=1241dadcaa9a33bcddc6c6eaaa5b7b6a; sessionid=1241dadcaa9a33bcddc6c6eaaa5b7b6a; sessionid_ss=1241dadcaa9a33bcddc6c6eaaa5b7b6a; is_staff_user=false; has_biz_token=false; bd_ticket_guard_web_domain=2; login_time=1792725893497; publish_badge_show_info=%220%2C0%2C0%2C1792725893868%22; DiscoverFeedExposedAd=%7B%7D; bd_ticket_guide_tool=0; _bd_ticket_crypt_cookie=95497db6b4af37bfcd725d0594e00b5c; __security_mc_1_s_sdk_sign_data_key_web_protect=25eca123-425b-96ef; __security_mc_1_s_sdk_cert_key=b232dae6-43b0-a8d9; __security_mc_1_s_sdk_crypt_sdk=c1e1fe66-4794-90f8; __security_server_data_status=1; UIFID=c8ccd135b9ded2d8b409ba6e99a2ddb122f28973ec02709632cf5d118e54b4b5dfd7d9937aa5ced8b654f73f60094ec7ea90ecf6f1f3935e9da124bb8d0691057e6cbb0af391df34875229330dad758fa9e42cc3a5c432c0c78fef618b65f28db9d2512af6950ff17f1d3436b2a753e91fbd5176826bd2f2ea2af70faa64efa380564639320bef9592491a987ce0cad4aa2a636fa8b7490ccfe82c49316d22d83953ddedb6f2b51ccf6da6e436bdc6890689f049f66be321db47bbd58af6d1b3; SelfTabRedDotControl=%5B%7B%22id%22%3A%227273421482280110140%22%2C%22u%22%3A918%2C%22c%22%3A0%7D%2C%7B%22id%22%3A%227580268409993857051%22%2C%22u%22%3A71%2C%22c%22%3A0%7D%2C%7B%22id%22%3A%227442661107220613159%22%2C%22u%22%3A92%2C%22c%22%3A0%7D%5D; FOLLOW_NUMBER_YELLOW_POINT_INFO=%22MS4wLjABAAAABFbtX6En4K5YEcwktUZYlAATbpfRrUpUxInbD1WCXb03yGGc_i0Q8O5nRvlZ8SqJ%2F1792771200000%2F0%2F1792725896595%2F0%22; sid_guard=1241dadcaa9a33bcddc6c6eaaa5b7b6a%7C1792725898%7C5183996%7CTue%2C+22-Dec-2026+03%3A24%3A54+GMT; session_tlb_tag=sttt%7C13%7CEkHa3KqaM7zdxsbqqlt7av_________gkEBXzLBwoj_F0eKUD8mnergA2cS5q5Eq1dtGxef2ceM%3D; sid_ucp_v1=1.0.0-KDQyNWRhN2MwNzlkMzk3NDY3NGY1YmJjOGNhMWJmZDNjYWM5YmI5ZTIKIQju7NCH4vX_BBCKp-vWBhjvMSAMMMmgiP8FOAdA9AdIBBoCbHEiIDEyNDFkYWRjYWE5YTMzYmNkZGM2YzZlYWFhNWI3YjZh; ssid_ucp_v1=1.0.0-KDQyNWRhN2MwNzlkMzk3NDY3NGY1YmJjOGNhMWJmZDNjYWM5YmI5ZTIKIQju7NCH4vX_BBCKp-vWBhjvMSAMMMmgiP8FOAdA9AdIBBoCbHEiIDEyNDFkYWRjYWE5YTMzYmNkZGM2YzZlYWFhNWI3YjZh; is_dbsc=true; x_tt_token=001241dadcaa9a33bcddc6c6eaaa5b7b6a05496121ff4fff1ed3fba24f01568fd52f2558d3747731a20fdf06aa72aac8453c24394757ba5c37688ee6387aa8f0b752d9b4b185b53e9a5df039b8703c266df234b5981e659ff0079130535b0abd33172--0a490a2045b73a329c8ce378730f04b4e122c5824e0cf0b6c1a8b61ec69a5c9ddd39abdd122068a3919d21d0d2f9c14a9bd672c5f1f8be94f67479646f3b1c1e39bdc1db06ee18f6b4d309-3.0.4; ttwid=1%7Ck5HBcidjlobl-IFemUBu6HXb9a3Z1z6g4cKNPK2a0zc%7C1792725899%7Cbad12ea68f9a8b5172c0b59c8d678f826eb165519cc01e3f911bb3da399d714d; bd_ticket_guard_generate_ticket_time=2026-10-23/11:25:02; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAABFbtX6En4K5YEcwktUZYlAATbpfRrUpUxInbD1WCXb03yGGc_i0Q8O5nRvlZ8SqJ%2F1792771200000%2F0%2F1792725909972%2F0%22; my_rd=2; home_can_add_dy_2_desktop=%221%22; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCQm1yOVJRNUR4YWFSajk3c0dQYzZEVStsYzlXY3gvV01pQ205S1hFRXJkWm9qYkJwcDBqOWhjb01JdkJJeDRxd0FsdWk2c1l5ZktlNW1BRTRlT0J5MEU9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D; biz_trace_id=b6b626ec; odin_tt=19b99a06a9809c6f856c44a6a2992870501e92bc926230dee680611e1035fba54c1f388ed2736587c31cc6b1a1d4ec157c416ffa7601ab13ee1744c1cfe0dcc9; bd-web-sign-page-guard=eyJ0c19zaWduIjoidHMuMi5hOTg2YTJkMmQxNDM5NDRjMDY3YTEwNjI0NWYzNjJhYWMwM2JiOTE0ZDc0YjU2MjJjMTY3MjBjNzNiNDZhODQxYzRmYmU4N2QyMzE5Y2YwNTMxODYyNGNlZGExNDkxMWNhNDA2ZGVkYmViZWRkYjJlMzBmY2U4ZDRmYTAyNTc1ZCIsIndlYl92ZXJzaW9uIjoiMiIsInJlZV9wdWJsaWNfa2V5IjoiQkJtcjlSUTVEeGFhUmo5N3NHUGM2RFUrbGM5V2N4L1dNaUNtOUtYRUVyZFpvamJCcHAwajloY29NSXZCSXg0cXdBbHVpNnNZeWZLZTVtQUU0ZU9CeTBFPSIsIndlYl9zaWduX3R5cGUiOiIxIiwicmVxX2NvbnRlbnQiOiJ0aWNrZXQsZG9tYWluLHRpbWVzdGFtcCIsInJlcV9zaWduIjoibzFsN0x1ZGdkYll1aFdnRWpEb2pCcXNOWmxicmpndXVOeHY3UEZYeFg5dz0iLCJ0aW1lc3RhbXAiOjE3OTI3MjU5NTUsInRfdHJ1c3QiOjF9; IsDouyinActive=true"
#     }
# response = requests.get(http, headers=headers)
# st.write('我好想你')
# st.video(response.content)
# 表格
employees = {
    '姓名':['王秀英','张宇轩','刘志强'],
    '部门':['财务部','财务部','财务部'],
    '职位':['财务分析员','出纳','会计'],
    '入职日期':['2021-03-15','2023-07-01','2020-05-10'],
    '月薪':['18000','7500','12000'],
    '绩效分':['82','91','78']
}
st.table(employees)
# 输入框
name = st.text_input('请输入姓名：')
st.write(f'你输入的姓名为{name}')

password = st.text_input('请输入密码：',type='password')
st.write(f'你输入的姓名为{password}')
# 单选按钮
gender = st.radio('请选择您的性别',['男','女','未知'],index=2)
st.write(f'您的性别是{gender}')
# 运行程序
# 需要在终端输入'streamlit run xxx.py'
