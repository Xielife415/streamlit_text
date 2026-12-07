import streamlit as st
st.set_page_config(
    page_title="Streamlit 测试",
    page_icon="🧊",
)
# 大标题
st.title('警告，此网站为编程练习，内容无任何关联，其次，点开这个网站不给我发1就是gay')
st.title('再次警告，千万别点：https://b23.tv/BV1GJ411x7h7')
st.title('Streamlit 测试')
st.header('Streamlit 一级标题')
st.subheader('Streamlit二级标题')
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
st.video('https://v11-weba.douyinvod.com/9d45781a82194668c3bc33c1811b0c76/6b16df7d/video/tos/cn/tos-cn-ve-15/oUmlDwLIDIfs6n0lAPFgCE99YBfsqmAQEBg0A5/?a=6383\u0026ch=11\u0026cr=3\u0026dr=0\u0026lr=all\u0026cd=0%7C0%7C0%7C3\u0026cv=1\u0026br=504\u0026bt=504\u0026cs=0\u0026ds=4\u0026ft=4TMWc6DhppftafLBMsR.C_fauVq0In_eDV2c6BhuidCv7QdHDDsEqK7xczi0cusZ.\u0026mime_type=video_mp4\u0026qs=0\u0026rc=ZzRlNTtoaTw2NjY5Z2dmaUBpamZkOXQ5cnlqZTMzNGkzM0AwYzQ1MS0xXzUxX2EwLTEuYSNiY2YvMmRjZmdhLS1kLS9zcw%3D%3D\u0026btag=80000e00030000\u0026cquery=100K_100o_101n_100B_100H\u0026dy_q=1796650004\u0026feature_id=37f92ebd2877ae8e7eba995d406c5150\u0026l=2026120721264495C9D8D50EED38C7706E.mp4')
#         https://v11-weba.douyinvod.com/9d45781a82194668c3bc33c1811b0c76/6b16df7d/video/tos/cn/tos-cn-ve-15/oUmlDwLIDIfs6n0lAPFgCE99YBfsqmAQEBg0A5/?a=6383\u0026ch=11\u0026cr=3\u0026dr=0\u0026lr=all\u0026cd=0%7C0%7C0%7C3\u0026cv=1\u0026br=504\u0026bt=504\u0026cs=0\u0026ds=4\u0026ft=4TMWc6DhppftafLBMsR.C_fauVq0In_eDV2c6BhuidCv7QdHDDsEqK7xczi0cusZ.\u0026mime_type=video_mp4\u0026qs=0\u0026rc=ZzRlNTtoaTw2NjY5Z2dmaUBpamZkOXQ5cnlqZTMzNGkzM0AwYzQ1MS0xXzUxX2EwLTEuYSNiY2YvMmRjZmdhLS1kLS9zcw%3D%3D\u0026btag=80000e00030000\u0026cquery=100K_100o_101n_100B_100H\u0026dy_q=1796650004\u0026feature_id=37f92ebd2877ae8e7eba995d406c5150\u0026l=2026120721264495C9D8D50EED38C7706E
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
