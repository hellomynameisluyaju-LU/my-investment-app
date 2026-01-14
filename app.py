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

# --- 3. 產品組合預估模型 ---
st.header("📝 產品組合預估")
st.write("點擊表格下方的 **+** 號可新增產品項：")

# 建立初始資料
initial_data = [
    {"產品名稱": "產品A", "去年同期營收": 100.0, "預估YoY (%)": 10.0},
]
df = pd.DataFrame(initial_data)

# 【關鍵修改點】：加上 num_rows="dynamic"
edited_df = st.data_editor(
    df, 
    num_rows="dynamic",  # 這行讓你可以在網頁上自由新增/刪除列
    use_container_width=True, # 讓表格填滿畫面寬度
    column_config={
        "預估YoY (%)": st.column_config.NumberColumn(format="%.1f%%")
    }
)

# 確保數據是數字格式，避免使用者輸入文字導致錯誤
edited_df["去年同期營收"] = pd.to_numeric(edited_df["去年同期營收"], errors='coerce').fillna(0)
edited_df["預估YoY (%)"] = pd.to_numeric(edited_df["預估YoY (%)"], errors='coerce').fillna(0)

# 計算預估營收
edited_df["預估營收"] = edited_df["去年同期營收"] * (1 + edited_df["預估YoY (%)"] / 100)

# 顯示總計
total_est = edited_df["預估營收"].sum()
st.metric("預估總營收", f"{total_est:,.2f} 億")
