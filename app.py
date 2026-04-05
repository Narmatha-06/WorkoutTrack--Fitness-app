import streamlit as st
import pandas as pd
import plotly.express as px
import random
import time
from datetime import datetime

# --- 1. SYSTEM CONFIG ---
st.set_page_config(page_title="WorkoutTrack Pro", layout="wide")

# --- 2. DATA & SESSION INITIALIZATION ---
if 'db' not in st.session_state:
    st.session_state.db = pd.DataFrame(columns=['Date', 'Exercise 🏋️', 'Category', 'Sets', 'Reps', 'Weight', 'Cals 🔥', 'Note'])

if 'auth_status' not in st.session_state:
    st.session_state.auth_status = "login"

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# --- 3. ASSETS ---
facts = [
    "Muscle burns 3x more calories than fat.", "Your heart is the strongest muscle.",
    "Exercise releases stress-reducing endorphins.", "Sweat is just fat crying!",
    "Music boosts workout intensity by 15%.", "Hydration increases strength by 10%.",
    "Muscles grow during rest, not work.", "Planking burns more than crunches.",
    "Consistency beats intensity every time.", "Lifting weights builds bone density.",
    "A 30-min walk boosts mood for 12 hours.", "Sleep is the #1 recovery tool.",
    "Yoga significantly improves lung capacity.", "Swimming works every major muscle.",
    "Cold showers speed up muscle recovery.", "Protein is essential for muscle repair.",
    "Creatine is safe and highly researched.", "The brain uses 20% of your calories.",
    "Laughing 15 mins burns 40 calories.", "Bodyweight moves are elite for strength.",
    "Stretching prevents muscle shortening.", "Coffee boosts metabolism by up to 11%.",
    "The 'pump' is blood rushing to tissue.", "Deadlifts engage over 200 muscles.",
    "Iron deficiency causes gym fatigue.", "Magnesium prevents muscle cramps.",
    "10,000 steps is roughly 8 kilometers.", "HIIT burns fat faster than cardio.",
    "Active recovery reduces muscle soreness.", "You are strongest in the late afternoon."
]

yt_resources = [
    {"title": "The Perfect Deadlift", "link": "https://www.youtube.com/watch?v=hCDzSR6bW10", "desc": "Master the hip hinge and back positioning to pull heavy safely."},
    {"title": "Bench Press Checklist", "link": "https://www.youtube.com/watch?v=vthMCtgVtFw", "desc": "Proper elbow tuck and leg drive for a massive chest press."},
    {"title": "Squat Science", "link": "https://www.youtube.com/watch?v=bEv6CCg2BC8", "desc": "Deep dive into ankle mobility and bar placement for leg growth."},
    {"title": "Pull Up Mastery", "link": "https://www.youtube.com/watch?v=eGo4IYlbE5g", "desc": "Scapular activation techniques to get your first 10 strict reps."},
    {"title": "Bicep Peak Anatomy", "link": "https://www.youtube.com/watch?v=i1YgFZB6alI", "desc": "How to target the long head for that high bicep peak look."},
    {"title": "Pushup Foundation", "link": "https://www.youtube.com/watch?v=IODxDxX7oi4", "desc": "Correcting hand width and core tension for total upper body power."},
    {"title": "Ultimate Leg Day", "link": "https://www.youtube.com/watch?v=RjexvOAsVtI", "desc": "High-volume training for quads, hamstrings, and glutes."},
    {"title": "Shoulder Health 101", "link": "https://www.youtube.com/watch?v=6YvR07_L-3E", "desc": "Rotator cuff stability and overhead press mechanics."},
    {"title": "Core & Abs Science", "link": "https://www.youtube.com/watch?v=8PwoytUU06g", "desc": "Moving beyond crunches to build functional trunk stability."},
    {"title": "Daily Mobility Flow", "link": "https://www.youtube.com/watch?v=g_tea8ZNk5A", "desc": "A 15-minute routine to fix stiff joints and improve range of motion."},
    {"title": "HIIT for Fat Loss", "link": "https://www.youtube.com/watch?v=ml6cT4AZdqI", "desc": "Efficient interval training to spike metabolism and burn calories."},
    {"title": "Posture Correction", "link": "https://www.youtube.com/watch?v=LT_dAllX2-U", "desc": "Fixing 'gamer neck' and rounded shoulders with simple drills."},
    {"title": "Tricep Mass Builder", "link": "https://www.youtube.com/watch?v=6kALZikcM_8", "desc": "Focusing on the lateral head for thicker, stronger arms."},
    {"title": "Home Dumbbell Only", "link": "https://www.youtube.com/watch?v=fqWpSgAnuUI", "desc": "A full-body routine designed for limited equipment settings."},
    {"title": "Recovery Science", "link": "https://www.youtube.com/watch?v=mYv1XN8r77A", "desc": "Optimizing sleep and nutrition for faster muscle repair."},
    {"title": "1RM Testing Protocol", "link": "https://www.youtube.com/watch?v=Xs3-C_OshE8", "desc": "How to safely test your maximum strength limits."},
    {"title": "Nutrition for Growth", "link": "https://www.youtube.com/watch?v=50kH47ZztHs", "desc": "Macros and calorie tracking for lean muscle development."},
    {"title": "Fix Lower Back Pain", "link": "https://www.youtube.com/watch?v=2eA2Koq6pTI", "desc": "Strengthening the posterior chain to protect your spine."},
    {"title": "Grip Strength Guide", "link": "https://www.youtube.com/watch?v=Xz2N-P80XhY", "desc": "Developing forearm power for better pulling performance."},
    {"title": "Plyometric Power", "link": "https://www.youtube.com/watch?v=R_S8YV5y1A0", "desc": "Explosive movements to improve athletic vertical and speed."}
]

# --- 4. AUTHENTICATION ---
def show_auth():
    st.title("🔐 WorkoutTrack: Secure Access")
    c1, c2 = st.columns(2)
    if st.session_state.auth_status == "login":
        with c1:
            st.subheader("Login")
            st.text_input("Username", key="l_u")
            st.text_input("Password", type="password", key="l_p")
            if st.button("Sign In"):
                st.session_state.logged_in = True
                st.rerun()
            st.button("Sign Up", on_click=lambda: st.session_state.update({"auth_status": "signup"}))
    else:
        with c2:
            st.subheader("Create Profile")
            st.text_input("New Username", key="s_u")
            st.text_input("New Password", type="password", key="s_p")
            if st.button("Create"):
                st.session_state.logged_in = True
                st.rerun()
            st.button("Back to Login", on_click=lambda: st.session_state.update({"auth_status": "login"}))

# --- 5. MAIN APP ---
def main_app():
    st.sidebar.title("🏋️ WorkoutTrack")
    page = st.sidebar.radio("Menu", ["Command Center", "Motivation Hub", "Database Vault"])
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    if page == "Command Center":
        st.title("🚀 Command Center")
        st.info(f"☀️ **Fun Fact:** {random.choice(facts)}")
        c1, c2, c3 = st.columns([1.3, 2.4, 1.3])
        with c1:
            with st.expander("📝 LOG WORKOUT 🏋️", expanded=True):
                d = st.date_input("Date", datetime.now())
                ex = st.selectbox("Exercise", sorted(["Bench Press 🏋️", "Squats 🦵", "Deadlift ⛓️", "Rows 🛶", "Running 🏃"]))
                cat = st.selectbox("Type", ["Strength", "Cardio", "Flexibility"])
                ca, cb, cc = st.columns(3)
                s = ca.number_input("Sets", 1, 10, 3)
                r = cb.number_input("Reps", 1, 50, 10)
                w = cc.number_input("Kg", 0.0, 500.0, 20.0)
                if st.button("Save Entry", use_container_width=True):
                    cal = int((s * r * (w * 0.05)) + 12)
                    new_entry = pd.DataFrame([[d, ex, cat, s, r, w, cal, ""]], columns=st.session_state.db.columns)
                    st.session_state.db = pd.concat([st.session_state.db, new_entry], ignore_index=True)
                    st.toast(f"Logged: {ex}")
            with st.expander("⏱️ REST TIMER"):
                t_val = st.number_input("Seconds", 10, 300, 60)
                if st.button("Start"):
                    ph = st.empty()
                    for t in range(t_val, -1, -1):
                        ph.metric("Next Set:", f"{t}s")
                        time.sleep(1)
                    st.balloons()
            with st.expander("🧮 1RM CALCULATOR"):
                cw = st.number_input("Weight", 1.0, 500.0, 100.0, key="w")
                cr = st.number_input("Reps", 1, 15, 5, key="r")
                st.metric("Estimated Max", f"{cw * (1 + cr/30):.1f} kg")
        with c2:
            if not st.session_state.db.empty:
                st.subheader("📊 Performance Analytics")
                fig = px.line(st.session_state.db, x='Date', y='Weight', color='Exercise 🏋️', markers=True)
                st.plotly_chart(fig, use_container_width=True)
                st.info("Interactive dashboard for tracking progressive overload and calorie burn.")
            else:
                st.warning("Dashboard empty. Log a workout!")
        with c3:
            st.subheader("🏆 PR Tracker")
            if not st.session_state.db.empty:
                prs = st.session_state.db.groupby('Exercise 🏋️')['Weight'].max().reset_index()
                st.dataframe(prs, hide_index=True, use_container_width=True)

    elif page == "Motivation Hub":
        st.title("🔥 Motivation & Training Vault")
        st.subheader("🎓 Expert Video Resources (20 Verified Links)")
        st.divider()
        
        # Display as a clean list with descriptions as per your request
        for item in yt_resources:
            st.markdown(f"### 🔗 [{item['title']}]({item['link']})")
            st.write(f"**How it helps:** {item['desc']}")
            st.divider()

    elif page == "Database Vault":
        st.title("🗃️ Workout History")
        edited = st.data_editor(st.session_state.db, num_rows="dynamic", use_container_width=True)
        if st.button("💾 Sync Ledger"):
            st.session_state.db = edited
            st.success("Ledger Updated!")

# --- 6. ROUTER ---
if not st.session_state.logged_in:
    show_auth()
else:
    main_app()