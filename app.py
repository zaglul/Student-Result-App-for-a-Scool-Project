import utils.clients
import utils.http_session
import utils.transport
import utils.session
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Result App", page_icon="🎓", layout="wide")

def calculate_grade(mark):
    if mark >= 80:
        return "A+"
    elif mark >= 70:
        return "A"
    elif mark >= 60:
        return "A-"
    elif mark >= 50:
        return "B"
    elif mark >= 40:
        return "C"
    elif mark >= 33:
        return "D"
    return "F"

def calculate_gpa(mark):
    if mark >= 80:
        return 5.00
    elif mark >= 70:
        return 4.00
    elif mark >= 60:
        return 3.50
    elif mark >= 50:
        return 3.00
    elif mark >= 40:
        return 2.00
    elif mark >= 33:
        return 1.00
    return 0.00

def result_status(marks):
    return "Pass" if all(m >= 33 for m in marks) else "Fail"

st.title("🎓 Student Result App")
st.write("বাংলায় তৈরি একটি সহজ Streamlit project - ছাত্র/ছাত্রীর নম্বর, গ্রেড, GPA এবং ফলাফল দেখার জন্য।")

with st.sidebar:
    st.header("অ্যাপ তথ্য")
    st.info(
        "এই অ্যাপে আপনি ছাত্রের নাম, রোল, বিষয়ভিত্তিক নম্বর দিয়ে মোট নম্বর, গড়, গ্রেড, GPA এবং Pass/Fail দেখতে পারবেন।"
    )
    st.write("প্রস্তুত করেছেন: Harry-এর জন্য ChatGPT")

st.subheader("ছাত্রের তথ্য দিন")

col1, col2 = st.columns(2)

with col1:
    student_name = st.text_input("ছাত্রের নাম", value="Rahim")
    roll = st.text_input("রোল নম্বর", value="101")
    class_name = st.text_input("শ্রেণি / ক্লাস", value="10")

with col2:
    bangla = st.number_input("Bangla", min_value=0, max_value=100, value=75)
    english = st.number_input("English", min_value=0, max_value=100, value=68)
    math = st.number_input("Math", min_value=0, max_value=100, value=82)
    science = st.number_input("Science", min_value=0, max_value=100, value=71)
    ict = st.number_input("ICT", min_value=0, max_value=100, value=88)

if st.button("ফলাফল তৈরি করুন", type="primary"):
    subjects = {
        "Bangla": bangla,
        "English": english,
        "Math": math,
        "Science": science,
        "ICT": ict,
    }

    rows = []
    for subject, mark in subjects.items():
        rows.append({
            "Subject": subject,
            "Marks": mark,
            "Grade": calculate_grade(mark),
            "GPA": calculate_gpa(mark)
        })

    df = pd.DataFrame(rows)
    total_marks = df["Marks"].sum()
    average_marks = round(df["Marks"].mean(), 2)
    overall_gpa = round(df["GPA"].mean(), 2)
    status = result_status(list(subjects.values()))

    st.success("ফলাফল সফলভাবে তৈরি হয়েছে।")

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("মোট নম্বর", total_marks)
    k2.metric("গড় নম্বর", average_marks)
    k3.metric("সামগ্রিক GPA", overall_gpa)
    k4.metric("ফলাফল", status)

    st.subheader("বিষয়ভিত্তিক ফলাফল")
    st.dataframe(df, use_container_width=True)

    st.subheader("ছাত্রের সারসংক্ষেপ")
    st.write(f"**নাম:** {student_name}")
    st.write(f"**রোল:** {roll}")
    st.write(f"**ক্লাস:** {class_name}")

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "CSV Download করুন",
        data=csv,
        file_name=f"{student_name.lower().replace(' ', '_')}_result.csv",
        mime="text/csv"
    )

    if status == "Pass":
        st.balloons()
else:
    st.caption("উপরের তথ্য পূরণ করে 'ফলাফল তৈরি করুন' বাটনে ক্লিক করুন।")
