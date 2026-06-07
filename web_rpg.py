import streamlit as st
import random
import time

# --- ตั้งค่าหน้าเว็บ ---
st.set_page_config(page_title="429 Tower RPG", page_icon="⚔️", layout="centered")

# --- สไตล์เพิ่มเติม (CSS) ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; font-weight: bold; }
    .status-box { padding: 20px; border-radius: 15px; background-color: #161b22; border: 1px solid #30363d; margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

# --- ระบบจัดการ State (หัวใจของเกมบนเว็บ) ---
if "hp" not in st.session_state:
    st.session_state.hp = 100
    st.session_state.gold = 0
    st.session_state.stage = 1
    st.session_state.logs = ["🏰 ยินดีต้อนรับสู่หอคอยแห่งเซิร์ฟเวอร์! เลือกประตูเพื่อเริ่มการเดินทาง..."]
    st.session_state.game_over = False


def add_log(msg):
    st.session_state.logs.insert(0, msg)  # เพิ่มข้อความใหม่ไว้ด้านบน


def handle_choice(choice_name):
    if st.session_state.game_over: return

    st.session_state.stage += 1
    event = random.choice(['monster', 'treasure', 'quota_trap', 'heal'])

    if event == 'monster':
        dmg = random.randint(15, 30)
        st.session_state.hp -= dmg
        add_log(f"👾 [ประตู {choice_name}] เจอ 'บั๊กค้าง'! โดนโจมตีเสีย HP -{dmg}")
    elif event == 'quota_trap':
        dmg = random.randint(10, 20)
        st.session_state.hp -= dmg
        add_log(f"⚠️ [ประตู {choice_name}] ตกหลุมพราง 'โค้ด 429'! กระเด็นออกมาเสีย HP -{dmg}")
    elif event == 'treasure':
        earned = random.randint(20, 50)
        st.session_state.gold += earned
        add_log(f"💰 [ประตู {choice_name}] พบกล่องสมบัติ! ได้รับ {earned} Gold")
    elif event == 'heal':
        st.session_state.hp = min(100, st.session_state.hp + 25)
        add_log(f"🥤 [ประตู {choice_name}] เจอกาแฟสด! ฟื้นฟู HP +25")

    if st.session_state.hp <= 0:
        st.session_state.game_over = True
        add_log("💀 คุณสลบคาคีย์บอร์ดเนื่องจากโดน 429 ถล่มยับ!")


# --- หน้าตา UI ---
st.title("⚔️ 429 Tower & Server Guardian")
st.write("ภารกิจ: ฝ่าด่าน 5 ชั้นเพื่อไปรีเซ็ตเซิร์ฟเวอร์กูเกิลให้หายล่ม!")

# แสดงสถานะผู้เล่น
with st.container():
    col1, col2, col3 = st.columns(3)
    col1.metric("🩸 พลังชีวิต (HP)", f"{st.session_state.hp}%")
    col2.metric("💰 ทอง (Gold)", f"{st.session_state.gold}")
    col3.metric("🏰 ชั้นที่", f"{st.session_state.stage}/5")

    # แถบเลือด
    hp_color = "green" if st.session_state.hp > 50 else "orange" if st.session_state.hp > 20 else "red"
    st.progress(max(0, st.session_state.hp) / 100)

# ส่วนการตัดสินใจ
if not st.session_state.game_over and st.session_state.stage <= 5:
    st.markdown("### 🚪 เลือกประตูถัดไปของคุณ:")
    c1, c2, c3 = st.columns(3)
    if c1.button("🚪 ประตูซ้าย"): handle_choice("ซ้าย")
    if c2.button("🚪 ประตูตรงกลาง"): handle_choice("กลาง")
    if c3.button("🚪 ประตูขวา"): handle_choice("ขวา")
elif st.session_state.stage > 5 and not st.session_state.game_over:
    st.success("🏆 ชนะอย่างยิ่งใหญ่! คุณรีเซ็ตเซิร์ฟเวอร์สำเร็จแล้ว พรุ่งนี้ 2.5 Pro จะไม่ขึ้น 429 แน่นอน!")
    if st.button("เริ่มการผจญภัยใหม่ 🔄"):
        st.session_state.clear()
        st.rerun()
else:
    st.error("💀 GAME OVER: ภารกิจล้มเหลว...")
    if st.button("ลองใหม่อีกครั้ง 🔄"):
        st.session_state.clear()
        st.rerun()

# บันทึกเหตุการณ์ (Logs)
st.markdown("---")
st.subheader("📜 บันทึกการเดินทาง")
for log in st.session_state.logs[:5]:
    st.write(log)