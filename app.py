import streamlit as st

# 页面标题
st.title("综合小项目：个人信息系统")
st.divider()  # 分割线

# 1. 各类输入组件
name = st.text_input("请输入你的姓名")
gender = st.selectbox("选择性别", ["男生","女生"])
爱好 = st.selectbox("选择爱好", ["打拳击","谈恋爱"])
age = st.number_input("输入年龄", min_value=0.0, max_value=120.0)
height = st.number_input("输入身高(米)", min_value=0.5, max_value=2.5)
mood = st.slider("今日心情指数", 0, 100)

st.divider()

# 2. 按钮 + if 判断
if st.button("点击提交 查看结果"):
    # 成年判断
    if age >= 18:
        status = "已成年"
    else:
        status = "未成年"
    if height >= 1.60:
        st.write("你好高啊")

    # 信息展示
    st.success("✅ 信息提交成功")
    st.write("姓名：", name)
    st.write("性别：", gender)
    st.write("年龄：", age, "｜", status)
    st.write("身高：", height, "米")
    st.write("心情指数：", mood)