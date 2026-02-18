import streamlit as st
import pandas as pd
from datetime import datetime
import uuid

# --- 1. CONFIGURATION & SETUP ---
st.set_page_config(
    page_title="LuxeFinder | ศูนย์รวมของหาย-เก็บได้",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. CUSTOM CSS (THEME: VIVID LUXURY - Fixed for Deployment) ---
def local_css():
    st.markdown("""
    <style>
        /* General Background */
        .stApp {
            background-color: #0F172A; /* Dark Navy */
            color: #E2E8F0;
        }
        
        /* Headers */
        h1, h2, h3 {
            font-family: 'Helvetica Neue', sans-serif;
            color: #D4AF37 !important; /* Metallic Gold */
            text-shadow: 0px 0px 10px rgba(212, 175, 55, 0.3);
        }
        
        /* Inputs - Fix text color for visibility */
        .stTextInput > div > div > input, .stTextArea > div > div > textarea {
            background-color: #1E293B;
            color: #ffffff;
            border: 1px solid #334155;
            border-radius: 10px;
        }
        
        /* Selectbox Fix */
        div[data-baseweb="select"] > div {
            background-color: #1E293B;
            color: white;
        }
        
        /* Buttons */
        .stButton > button {
            background: linear-gradient(45deg, #D4AF37, #F59E0B);
            color: #000000;
            font-weight: bold;
            border: none;
            border-radius: 25px;
            padding: 0.5rem 2rem;
            width: 100%;
            transition: all 0.3s ease;
        }
        .stButton > button:hover {
            transform: scale(1.02);
            box-shadow: 0 0 15px rgba(212, 175, 55, 0.6);
        }

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background-color: #020617;
            border-right: 1px solid #334155;
        }
        
        /* Custom Badge */
        .badge-lost {
            background-color: #EF4444;
            color: white;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.8em;
            font-weight: bold;
            display: inline-block;
        }
        .badge-found {
            background-color: #10B981;
            color: white;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.8em;
            font-weight: bold;
            display: inline-block;
        }

        /* Card Container */
        .card-container {
            background-color: #1E293B;
            border: 1px solid #D4AF37;
            padding: 20px;
            border-radius: 15px;
            margin-bottom: 20px;
            transition: transform 0.2s;
        }
        .card-container:hover {
            border-color: #F59E0B;
            box-shadow: 0 4px 20px rgba(0,0,0,0.3);
        }
    </style>
    """, unsafe_allow_html=True)

local_css()

# --- 3. SESSION STATE (MOCK DATABASE) ---
if 'data' not in st.session_state:
    # Dummy Data creation
    st.session_state.data = [
        {
            "id": str(uuid.uuid4()),
            "type": "ของหาย (Lost)",
            "item_name": "iPhone 15 Pro Max สีไทเทเนียม",
            "category": "อิเล็กทรอนิกส์",
            "description": "ทำหล่นไว้บริเวณหน้าห้างฯ ใส่เคสสีดำ มีสติ๊กเกอร์แมว",
            "location": "สยามพารากอน",
            "date": "2023-10-25",
            "contact": "089-123-xxxx",
            "status": "Active"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "เก็บได้ (Found)",
            "item_name": "กระเป๋าสตางค์ Chanel",
            "category": "ของใช้ส่วนตัว",
            "description": "เก็บได้ที่ลานจอดรถ ชั้น 3 พบเงินสดและบัตรจำนวนหนึ่ง",
            "location": "เซ็นทรัลเวิลด์",
            "date": "2023-10-26",
            "contact": "ติดต่อเคาน์เตอร์ประชาสัมพันธ์",
            "status": "Active"
        }
    ]

# --- 4. FUNCTIONS ---
def add_item(type_item, name, category, desc, loc, contact):
    new_item = {
        "id": str(uuid.uuid4()),
        "type": type_item,
        "item_name": name,
        "category": category,
        "description": desc,
        "location": loc,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "contact": contact,
        "status": "Active"
    }
    st.session_state.data.insert(0, new_item) # Add to top

# --- 5. MAIN APP LAYOUT ---
def main():
    
    # Header Section
    col1, col2 = st.columns([1, 4])
    with col1:
        # ใช้ Emoji แทนรูปภาพ External เพื่อความรวดเร็วและลด Error
        st.markdown("<div style='font-size: 80px; text-align: center;'>💎</div>", unsafe_allow_html=True)
    with col2:
        st.title("LuxeFinder")
        st.markdown("<h3 style='color: #94A3B8 !important;'>ศูนย์รวมแจ้งของหาย-เก็บได้ ระดับพรีเมียม</h3>", unsafe_allow_html=True)
    
    st.markdown("---")

    # Sidebar Navigation
    st.sidebar.title("💎 Navigation")
    menu = st.sidebar.radio("เลือกเมนู", ["หน้าแรก (Feed)", "แจ้งของหาย", "แจ้งเจอของ", "เกี่ยวกับเรา"])
    
    # --- PAGE: FEED ---
    if menu == "หน้าแรก (Feed)":
        st.subheader("📢 รายการล่าสุด")
        
        # Search & Filter
        c1, c2 = st.columns([3, 1])
        with c1:
            search_query = st.text_input("🔍 ค้นหา (ชื่อของ, สถานที่)", placeholder="พิมพ์เพื่อค้นหา...")
        with c2:
            filter_type = st.selectbox("ตัวกรอง", ["ทั้งหมด", "ของหาย (Lost)", "เก็บได้ (Found)"])

        # Display Logic
        df = pd.DataFrame(st.session_state.data)
        
        if not df.empty:
            # Filtering
            if filter_type != "ทั้งหมด":
                df = df[df['type'] == filter_type]
            
            if search_query:
                try:
                    df = df[df['item_name'].str.contains(search_query, case=False) | df['location'].str.contains(search_query, case=False)]
                except Exception as e:
                    st.error("เกิดข้อผิดพลาดในการค้นหา")

            # Card Display
            for index, row in df.iterrows():
                badge_class = "badge-lost" if "หาย" in row['type'] else "badge-found"
                
                # Card HTML Structure
                st.markdown(f"""
                <div class="card-container">
                    <div style="display: flex; justify-content: space-between; align-items: start;">
                        <div>
                            <h3 style="margin: 0; color: white !important; font-size: 1.3em;">{row['item_name']}</h3>
                            <p style="color: #94A3B8; font-size: 0.9em; margin-top: 5px;">📍 {row['location']} | 📅 {row['date']}</p>
                        </div>
                        <span class="{badge_class}">{row['type']}</span>
                    </div>
                    <div style="background: rgba(0,0,0,0.2); padding: 10px; border-radius: 8px; margin: 10px 0;">
                        <p style="color: #E2E8F0; margin: 0;">{row['description']}</p>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 10px;">
                        <span style="color: #64748B; font-size: 0.8em;">Category: {row['category']}</span>
                        <span style="color: #D4AF37; font-weight: bold;">📞 {row['contact']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("ยังไม่มีข้อมูลในระบบ")

    # --- PAGE: REPORT LOST ---
    elif menu == "แจ้งของหาย":
        st.subheader("🚨 แจ้งของหาย (Report Lost)")
        with st.form("lost_form"):
            col_a, col_b = st.columns(2)
            with col_a:
                name = st.text_input("ชื่อของที่หาย")
                category = st.selectbox("หมวดหมู่", ["อิเล็กทรอนิกส์", "เอกสาร/บัตร", "กระเป๋า", "กุญแจ", "สัตว์เลี้ยง", "เครื่องประดับ", "อื่นๆ"])
            with col_b:
                loc = st.text_input("สถานที่หาย (ระบุให้ชัดเจน)")
                contact = st.text_input("เบอร์โทร/Line (สำหรับติดต่อกลับ)")
            
            desc = st.text_area("รายละเอียด (สี, ตำหนิ, ลักษณะพิเศษ)")
            
            submitted = st.form_submit_button("บันทึกแจ้งของหาย")
            if submitted:
                if name and contact and loc:
                    add_item("ของหาย (Lost)", name, category, desc, loc, contact)
                    st.success("บันทึกข้อมูลเรียบร้อยแล้ว! ข้อมูลจะปรากฏที่หน้าแรก")
                else:
                    st.error("กรุณากรอกชื่อของ, สถานที่ และข้อมูลติดต่อ")

    # --- PAGE: REPORT FOUND ---
    elif menu == "แจ้งเจอของ":
        st.subheader("🎁 แจ้งเจอของ (Report Found)")
        st.info("ขอบคุณที่คุณเป็นพลเมืองดี! ข้อมูลของคุณจะช่วยส่งของคืนเจ้าของ")
        with st.form("found_form"):
            col_a, col_b = st.columns(2)
            with col_a:
                name = st.text_input("สิ่งของที่เก็บได้")
                category = st.selectbox("หมวดหมู่", ["อิเล็กทรอนิกส์", "เอกสาร/บัตร", "กระเป๋า", "กุญแจ", "สัตว์เลี้ยง", "เครื่องประดับ", "อื่นๆ"])
            with col_b:
                loc = st.text_input("สถานที่เก็บได้")
                contact = st.text_input("ช่องทางติดต่อ (เบอร์/จุดประชาสัมพันธ์)")
            
            desc = st.text_area("รายละเอียดสภาพของ")
            
            submitted = st.form_submit_button("บันทึกการเจอของ")
            if submitted:
                if name and contact:
                    add_item("เก็บได้ (Found)", name, category, desc, loc, contact)
                    st.balloons()
                    st.success("ขอบคุณความดีของคุณ! บันทึกข้อมูลเรียบร้อย")
                else:
                    st.error("กรุณากรอกข้อมูลให้ครบถ้วน")

    # --- PAGE: ABOUT ---
    elif menu == "เกี่ยวกับเรา":
        st.subheader("💎 เกี่ยวกับ LuxeFinder")
        st.write("""
        **LuxeFinder** คือเว็บแอปพลิเคชันสำหรับเป็นสื่อกลางในการติดตามของหายและส่งคืนของที่เก็บได้
        
        **สถานะระบบ:**
        - ✅ Core System: Online
        - ✅ Database: Session Storage (Reset เมื่อรีเฟรช)
        - ✅ Theme: Vivid Luxury v1.2
        """)
        st.warning("หมายเหตุ: นี่เป็นเวอร์ชัน Demo ข้อมูลจะหายไปเมื่อปิดเบราว์เซอร์ หากต้องการระบบฐานข้อมูลถาวร ต้องเชื่อมต่อกับ Firebase หรือ Google Sheets เพิ่มเติม")

if __name__ == "__main__":
    main()
