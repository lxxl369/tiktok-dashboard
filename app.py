import streamlit as st
import pandas as pd

# 设置网页基本信息
st.set_page_config(page_title="泰国店铺销量看板", layout="wide", page_icon="📊")

st.title("📊 泰国店铺 - Top 10 销量互动看板")
st.write("欢迎查看最新商品销量数据！本页面数据自动从系统抓取并渲染。")

# 1. 读取数据 (注意这里使用的是相对路径，也就是和代码在同一个文件夹下的 data.xlsx)
@st.cache_data
def load_data():
    file_path = "data.xlsx" # 如果您的文件名不同，请修改这里
    try:
        df = pd.read_excel(file_path)
    except Exception:
        df = pd.read_csv(file_path)
    
    df['[28天]销量'] = pd.to_numeric(df['[28天]销量'], errors='coerce').fillna(0)
    top_10 = df.sort_values(by='[28天]销量', ascending=False).head(10)
    return top_10

df_top10 = load_data()

# 2. 绘制顶部柱状图
st.subheader("📈 销量趋势一览")
# 为了让图表更好看，我们将标题设为索引
chart_data = df_top10[['商品标题', '[28天]销量']].set_index('商品标题')
st.bar_chart(chart_data)

st.divider() # 分割线

# 3. 动态展示带图片的商品详情
st.subheader("📦 排行榜详细图文")
rank = 1
for index, row in df_top10.iterrows():
    # 使用 Streamlit 的列布局，左边放图片，右边放文字
    col1, col2 = st.columns([1, 4]) 
    
    with col1:
        img_url = row.get('商品图片链接', '')
        if pd.notna(img_url) and str(img_url).startswith('http'):
            st.image(img_url, use_container_width=True)
        else:
            st.info("暂无图片")
            
    with col2:
        st.markdown(f"### Top {rank}")
        st.write(f"**商品标题:** {row.get('商品标题', '未知')}")
        st.write(f"**28天总销量:** <span style='color:red; font-size:20px; font-weight:bold;'>{int(row['[28天]销量'])}</span> 件", unsafe_allow_html=True)
    
    st.markdown("---")
    rank += 1