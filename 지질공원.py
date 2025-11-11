import streamlit as st
import pandas as pd
import numpy as np

## 🏞️ 앱 기본 설정
st.set_page_config(
    page_title="대한민국 국가지질공원 지도",
    page_icon="🌍",
    layout="wide"
)

st.title("🇰🇷 대한민국 국가지질공원 위치 안내")
st.write("Streamlit을 사용하여 주요 국가지질공원의 위치를 지도에 표시합니다.")

# --- 가상의 국가지질공원 데이터 생성 ---
# 실제 데이터를 사용하시려면 이 부분을 실제 데이터 로드 코드로 대체해야 합니다.
# (예: 공공데이터포털에서 다운로드 받은 CSV/JSON 파일 로드)

# 지질공원 데이터 (이름, 위도, 경도)
# 위도(latitude)와 경도(longitude) 컬럼명이 'lat'과 'lon'이면 st.map에서 자동 인식됩니다.
data = {
    '지질공원': ['제주도', '청송', '무등산권', '한탄강', '부산', '강원평화지역', '경북 동해안'],
    'lat': [33.3617, 36.4385, 35.1227, 38.0069, 35.1796, 38.2500, 36.8000],
    'lon': [126.5517, 128.9880, 126.9650, 127.2435, 129.0756, 128.1800, 129.4000],
    '면적(km²)': [1849, 1050.5, 963.8, 1165.6, 680.7, 5000, 2000] # 가상의 면적 데이터
}

df = pd.DataFrame(data)

# --- 사이드바 필터링 기능 ---
st.sidebar.header("🗺️ 지도 설정")
st.sidebar.markdown("지도에 표시할 지질공원을 선택하거나 데이터를 필터링하세요.")

# 지질공원 선택 멀티셀렉트
selected_parks = st.sidebar.multiselect(
    '표시할 지질공원 선택',
    options=df['지질공원'].unique(),
    default=df['지질공원'].tolist() # 기본적으로 모두 선택
)

# 선택된 공원만 필터링
df_filtered = df[df['지질공원'].isin(selected_parks)]

# 면적 슬라이더 필터링
min_area = df['면적(km²)'].min()
max_area = df['면적(km²)'].max()

area_range = st.sidebar.slider(
    '면적 범위 선택 (km²)',
    min_value=float(min_area),
    max_value=float(max_area),
    value=(float(min_area), float(max_area))
)

df_filtered = df_filtered[
    (df_filtered['면적(km²)'] >= area_range[0]) & 
    (df_filtered['면적(km²)'] <= area_range[1])
]

# --- 지도 표시 ---
st.subheader("📍 지질공원 위치")

if not df_filtered.empty:
    # st.map을 사용하여 지도에 표시
    # 위도(latitude)와 경도(longitude) 컬럼명이 'lat'과 'lon'이면 st.map에서 자동 인식됨
    st.map(df_filtered, zoom=7)
    
    st.markdown("---")
    
    st.subheader("📊 데이터 테이블")
    # 필터링된 데이터프레임 표시
    st.dataframe(df_filtered, use_container_width=True)
else:
    st.warning("선택된 필터 조건에 해당하는 국가지질공원이 없습니다.")

# --- Github 정보 제공 ---
st.sidebar.markdown("---")
st.sidebar.info(
    "**이 코드를 GitHub에 올려보세요!**\n\n"
    "1. `geopark_app.py` 파일을 저장합니다.\n"
    "2. GitHub에 새 리포지토리를 만들고 파일을 업로드합니다.\n"
    "3. `requirements.txt` 파일에 `streamlit`, `pandas`, `numpy`를 추가합니다."
)
