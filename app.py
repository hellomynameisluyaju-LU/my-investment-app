import streamlit as st
import pandas as pd
from FinMind.data import DataLoader

st.title("📊 專業投資研究員 - 自動化試算工作台")

# 1. 數據抓取設定
stock_id = st.text_input("輸入台股代號", value="2330")

@st.cache_data # 增加這行可以加速，避免重複抓取
def get_data(sid):
    dl = DataLoader()
    df = dl.taiwan_stock_financial_statement(stock_id=sid, start_date='2024-01-01')
    return df

try:
    raw_data = get_data(stock_id)
    
    # 顯示最近一季的毛利率或營收 (範例)
    latest_revenue = raw_data[raw_data['type'] == 'Revenue'].iloc[-1]['value']
    st.success(f"已成功抓取 {stock_id} 最新季報營收：{latest_revenue:,.0f}")
    
except:
    st.warning("請輸入正確的台股代號，或 API 流量已達上限")

# 2. 產品組合試算區
st.header("📝 產品組合預估")
st.write("請根據 Call Memo 填寫下表：")

# 預設資料
data = {
    "產品名稱": ["產品A", "產品B", "其他"],
    "去年同期營收": [100.0, 50.0, 20.0],
    "預估YoY (%)": [10.0, 5.0, 0.0]
}
input_df = pd.DataFrame(data)

# 讓使用者直接在網頁改數字
edited_df = st.data_editor(input_df)

# 計算邏輯
edited_df["預估營收"] = edited_df["去年同期營收"] * (1 + edited_df["預估YoY (%)"] / 100)
total_est = edited_df["預估營收"].sum()

st.metric("預估總營收", f"{total_est:.2f} 億")
