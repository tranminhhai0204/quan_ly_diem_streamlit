import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 7.0, 9.0, 7.5, 6.5, 8.5, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.3, 6.3, 9.2, 7.0, 5.5, 8.7, 6.8, 7.3, 9.5],
}

df = pd.DataFrame(data)

# Tính điểm tổng kết: 20% Chuyên cần + 30% Giữa kỳ + 50% Cuối kỳ
df["Tổng kết"] = (
    0.20 * df["Chuyên cần"] + 0.30 * df["Giữa kỳ"] + 0.50 * df["Cuối kỳ"]
).round(2)

# Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# Thống kê
diem_tb = df["Tổng kết"].mean()
max_score = df["Tổng kết"].max()
min_score = df["Tổng kết"].min()
sv_max = ", ".join(df[df["Tổng kết"] == max_score]["Họ tên"].tolist())
sv_min = ", ".join(df[df["Tổng kết"] == min_score]["Họ tên"].tolist())
so_dat = int((df["Tổng kết"] >= 5.0).sum())

st.subheader("Thống kê")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{max_score:.2f}", sv_max)
col3.metric("Điểm thấp nhất", f"{min_score:.2f}", sv_min)
col4.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")

# Danh sách xổ xuống chọn sinh viên
st.subheader("Xem điểm chi tiết từng sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"].tolist())
sv_chon = df[df["Họ tên"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_chon["Chuyên cần"])
c2.metric("Giữa kỳ", sv_chon["Giữa kỳ"])
c3.metric("Cuối kỳ", sv_chon["Cuối kỳ"])
c4.metric("Điểm tổng kết", sv_chon["Tổng kết"])
c5.metric("Xếp loại", sv_chon["Xếp loại"])

# Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(df["Họ tên"], df["Tổng kết"], color="cornflowerblue")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)
st.pyplot(fig)

# Thông tin người tạo ở cuối trang (chữ nhỏ)
st.markdown("---")
st.caption("Họ và tên: Trần Minh Hải | MSSV: [052208002831]")