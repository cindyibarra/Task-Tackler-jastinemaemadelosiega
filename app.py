import streamlit as st
import datetime
import time
import random
from streamlit.components.v1 import html

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to match the original design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Segoe+UI:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    .main .block-container {
        padding: 0;
        max-width: 100%;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    /* Sidebar Styles */
    .css-1d391kg {
        background: white;
        padding: 25px 20px;
        box-shadow: 0 0 25px rgba(0,0,0,0.1);
    }
    
    /* Main Content */
    .main .block-container {
        padding: 25px;
    }
    
    /* Custom Components */
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
    }
    
    .nav-item {
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 15px 20px;
        margin-bottom: 5px;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.3s ease;
        text-decoration: none;
        color: #333;
        background: #f8f9fa;
    }
    
    .nav-item:hover {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    
    .card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin-bottom: 25px;
    }
    
    .card-title {
        font-size: 20px;
        font-weight: 600;
        color: #333;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #f8f9fa;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    .deadline-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .deadline-item:last-child {
        border-bottom: none;
    }
    
    .deadline-badge {
        background: #ff6b6b;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    .hours-badge {
        background: #667eea;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    .week-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 10px;
        margin-top: 15px;
    }
    
    .day-cell {
        background: #f8f9fa;
        padding: 15px 10px;
        border-radius: 10px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .day-cell:hover {
        background: #667eea;
        color: white;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: 700;
        color: #333;
        margin: 30px 0;
        font-family: 'Courier New', monospace;
        text-align: center;
    }
    
    .timer-controls {
        display: flex;
        gap: 15px;
        justify-content: center;
        margin-top: 20px;
    }
    
    .timer-btn {
        padding: 15px 30px;
        border: none;
        border-radius: 25px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 16px;
        min-width: 120px;
    }
    
    .timer-btn.start {
        background: #51cf66;
        color: white;
    }
    
    .timer-btn.pause {
        background: #ffd43b;
        color: white;
    }
    
    .timer-btn.reset {
        background: #ff6b6b;
        color: white;
    }
    
    .daily-quote {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #667eea;
    }
    
    .quote-text {
        font-size: 20px;
        font-style: italic;
        color: #495057;
        line-height: 1.6;
        margin-bottom: 15px;
    }
    
    .streak-motivation {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
        margin-top: 20px;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-value {
        font-size: 32px;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 10px;
    }
    
    .stat-label {
        font-size: 14px;
        color: #6c757d;
        font-weight: 600;
    }
    
    /* Calendar Styles */
    .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 8px;
        margin-bottom: 20px;
    }
    
    .calendar-day {
        padding: 15px 5px;
        text-align: center;
        border-radius: 8px;
        font-size: 14px;
        transition: all 0.3s ease;
        min-height: 60px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
    }
    
    .calendar-day.header {
        font-weight: 600;
        background: #f8f9fa;
        font-size: 12px;
        color: #6c757d;
        min-height: auto;
        padding: 10px 5px;
    }
    
    .calendar-day.today {
        background: #667eea;
        color: white;
        font-weight: bold;
    }
    
    .calendar-day.other-month {
        color: #ccc;
    }
    
    .schedule-item {
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 12px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .schedule-item:last-child {
        border-bottom: none;
    }
    
    .schedule-time {
        font-weight: 600;
        color: #333;
        min-width: 80px;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_section' not in st.session_state:
    st.session_state.current_section = 'dashboard'
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'current_date' not in st.session_state:
    st.session_state.current_date = datetime.datetime.now()

# Sample data
deadlines = [
    {"subject": "System Fundamentals", "date": "Oct 5, 2025", "badge": "Tomorrow"},
    {"subject": "Application Devt.", "date": "Oct 6, 2025", "badge": "2 days"},
    {"subject": "Rizal", "date": "Oct 4, 2025", "badge": "Today"}
]

study_history = [
    {"date": "Sept 29", "subject": "System Fundamentals", "hours": "4h"},
    {"date": "Oct 2", "subject": "Application Devt.", "hours": "7h"},
    {"date": "Oct 1", "subject": "Rizal", "hours": "2h"}
]

weekly_hours = [
    {"day": "Mon", "hours": "4h"},
    {"day": "Tue", "hours": "5h"},
    {"day": "Wed", "hours": "6h"},
    {"day": "Thu", "hours": "7h"},
    {"day": "Fri", "hours": "8h"},
    {"day": "Sat", "hours": "9h"},
    {"day": "Sun", "hours": "10h"}
]

schedule = [
    {"time": "10:00 AM", "task": "System Fundamentals"},
    {"time": "01:00 PM", "task": "Application Making"},
    {"time": "07:00 PM", "task": "Rizal History"},
    {"time": "09:00 PM", "task": "Review & Planning"}
]

quotes = [
    "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "The only way to do great work is to love what you do.",
    "Don't watch the clock; do what it does. Keep going.",
    "The future belongs to those who believe in the beauty of their dreams."
]

# Sidebar
with st.sidebar:
    # Logo and Title
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 40px; padding: 0 10px;">
        <div style="width: 40px; height: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; font-size: 18px;">TT</div>
        <h1 style="font-size: 24px; font-weight: 700; color: #333; margin: 0;">Task Tackler</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak Card
    st.markdown("""
    <div class="streak-card">
        <div style="font-size: 14px; opacity: 0.9; margin-bottom: 5px;">Current Streak</div>
        <div style="font-size: 32px; font-weight: 700; margin-bottom: 10px;">3 Days</div>
        <div style="font-size: 24px;">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown('<div style="font-size: 12px; color: #6c757d; text-transform: uppercase; font-weight: 600; margin-bottom: 15px; padding: 0 10px;">Main Menu</div>', unsafe_allow_html=True)
    
    if st.button("📊 Dashboard", key="nav_dashboard", use_container_width=True):
        st.session_state.current_section = 'dashboard'
        st.rerun()
    
    if st.button("📅 AI Smart Calendar", key="nav_calendar", use_container_width=True):
        st.session_state.current_section = 'calendar'
        st.rerun()
    
    if st.button("⏱️ Focus Timer", key="nav_timer", use_container_width=True):
        st.session_state.current_section = 'timer'
        st.rerun()
    
    if st.button("💪 Motivation Zone", key="nav_motivation", use_container_width=True):
        st.session_state.current_section = 'motivation'
        st.rerun()

# Main Content
# Header
col1, col2 = st.columns([3, 1])
with col1:
    section_titles = {
        'dashboard': 'Dashboard',
        'calendar': 'AI Smart Calendar',
        'timer': 'Focus Timer',
        'motivation': 'Motivation Zone'
    }
    st.markdown(f'<h1 style="font-size: 28px; font-weight: 700; color: #333; margin: 0;">{section_titles[st.session_state.current_section]}</h1>', unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 10px; padding: 8px 15px; background: #f8f9fa; border-radius: 25px; float: right;">
        <div style="width: 35px; height: 35px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; font-size: 14px;">JS</div>
        <span style="font-weight: 600; color: #333;">Jastine Mae Siega</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Dashboard Section
if st.session_state.current_section == 'dashboard':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 Upcoming Deadlines</h2>
        """, unsafe_allow_html=True)
        
        for deadline in deadlines:
            st.markdown(f"""
            <div class="deadline-item">
                <div style="display: flex; flex-direction: column; gap: 5px;">
                    <div style="font-weight: 600; color: #333;">{deadline['subject']}</div>
                    <div style="font-size: 14px; color: #6c757d;">Due: {deadline['date']}</div>
                </div>
                <span class="deadline-badge">{deadline['badge']}</span>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Study History
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📚 Study History</h2>
            <table style="width: 100%; border-collapse: collapse;">
                <thead>
                    <tr style="background: #f8f9fa; font-weight: 600; color: #495057;">
                        <th style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Date</th>
                        <th style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Subject</th>
                        <th style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Hours</th>
                    </tr>
                </thead>
                <tbody>
        """, unsafe_allow_html=True)
        
        for record in study_history:
            st.markdown(f"""
            <tr style="border-bottom: 1px solid #e9ecef;">
                <td style="padding: 12px 15px;">{record['date']}</td>
                <td style="padding: 12px 15px;">{record['subject']}</td>
                <td style="padding: 12px 15px;"><span class="hours-badge">{record['hours']}</span></td>
            </tr>
            """, unsafe_allow_html=True)
        
        st.markdown("""
                </tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📊 Weekly Study Hours</h2>
            <div class="week-grid">
        """, unsafe_allow_html=True)
        
        for day in weekly_hours:
            st.markdown(f"""
            <div class="day-cell">
                <div style="font-size: 12px; color: #6c757d; margin-bottom: 5px;">{day['day']}</div>
                <div style="font-size: 16px; font-weight: 600; color: #333;">{day['hours']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Mini Calendar
        st.markdown("""
        <div class="card">
            <h2 class="card-title">🤖 AI Smart Calendar</h2>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px;">
                <div style="font-weight: 600; color: #333; font-size: 18px;">October 2025</div>
                <div style="display: flex; gap: 10px;">
                    <button style="background: #f8f9fa; border: none; padding: 8px 12px; border-radius: 8px; cursor: pointer; font-weight: bold;">‹</button>
                    <button style="background: #f8f9fa; border: none; padding: 8px 12px; border-radius: 8px; cursor: pointer; font-weight: bold;">›</button>
                </div>
            </div>
            <div class="calendar-grid">
        """, unsafe_allow_html=True)
        
        # Calendar days
        days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
        for day in days:
            st.markdown(f'<div class="calendar-day header">{day}</div>', unsafe_allow_html=True)
        
        # Sample calendar days (simplified)
        for i in range(1, 32):
            if i == 3:  # Today
                st.markdown(f'<div class="calendar-day today">{i}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="calendar-day">{i}</div>', unsafe_allow_html=True)
        
        st.markdown("""
            </div>
        </div>
        """, unsafe_allow_html=True)

# Calendar Section
elif st.session_state.current_section == 'calendar':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 AI Smart Calendar</h2>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px;">
                <div style="font-weight: 600; color: #333; font-size: 18px;">October 2025</div>
                <div style="display: flex; gap: 10px;">
                    <button style="background: #f8f9fa; border: none; padding: 8px 12px; border-radius: 8px; cursor: pointer; font-weight: bold;">‹</button>
                    <button style="background: #f8f9fa; border: none; padding: 8px 12px; border-radius: 8px; cursor: pointer; font-weight: bold;">›</button>
                </div>
            </div>
            <div class="calendar-grid">
        """, unsafe_allow_html=True)
        
        # Calendar days
        days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
        for day in days:
            st.markdown(f'<div class="calendar-day header">{day}</div>', unsafe_allow_html=True)
        
        # Sample calendar days
        for i in range(1, 32):
            if i == 3:  # Today
                st.markdown(f'<div class="calendar-day today">{i}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="calendar-day">{i}</div>', unsafe_allow_html=True)
        
        st.markdown("""
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📋 Today's Schedule</h2>
            <div style="margin-top: 20px;">
        """, unsafe_allow_html=True)
        
        for item in schedule:
            st.markdown(f"""
            <div class="schedule-item">
                <div class="schedule-time">{item['time']}</div>
                <div style="color: #495057; font-size: 14px;">{item['task']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
            </div>
        </div>
        """, unsafe_allow_html=True)

# Timer Section
elif st.session_state.current_section == 'timer':
    st.markdown("""
    <div class="card">
        <div style="text-align: center; padding: 40px 0;">
            <h2 class="card-title">⏱️ Focus Timer</h2>
            <div style="font-size: 18px; color: #6c757d; margin-bottom: 30px; font-style: italic;">Focus now, succeed later!</div>
    """, unsafe_allow_html=True)
    
    # Timer display
    minutes = st.session_state.timer_time // 60
    seconds = st.session_state.timer_time % 60
    timer_display = f"{minutes:02d}:{seconds:02d}"
    st.markdown(f'<div class="timer-display">{timer_display}</div>', unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Start", key="start_timer", use_container_width=True):
            st.session_state.timer_running = True
            st.rerun()
    
    with col2:
        if st.button("Pause", key="pause_timer", use_container_width=True):
            st.session_state.timer_running = False
            st.rerun()
    
    with col3:
        if st.button("Reset", key="reset_timer", use_container_width=True):
            st.session_state.timer_time = 25 * 60
            st.session_state.timer_running = False
            st.rerun()
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Timer logic
    if st.session_state.timer_running:
        time.sleep(1)
        if st.session_state.timer_time > 0:
            st.session_state.timer_time -= 1
            st.rerun()
        else:
            st.session_state.timer_running = False
            st.success("Focus session completed! 🎉")
            st.rerun()

# Motivation Section
elif st.session_state.current_section == 'motivation':
    st.markdown("""
    <div class="card">
        <div style="text-align: center;">
            <h2 class="card-title">💪 Motivation Zone</h2>
    """, unsafe_allow_html=True)
    
    # Daily Quote
    quote = random.choice(quotes)
    st.markdown(f"""
    <div class="daily-quote">
        <div class="quote-text">{quote}</div>
        <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak Motivation
    st.markdown("""
    <div class="streak-motivation">
        <div style="font-size: 24px; font-weight: 700; margin-bottom: 10px;">Day 3 Streak - Keep going! 🔥</div>
        <div>You're building amazing habits!</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats Grid
    st.markdown("""
    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-value">2</div>
            <div class="stat-label">Tasks Completed</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">9</div>
            <div class="stat-label">Total Study Time</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">87%</div>
            <div class="stat-label">Focus Rate</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">12</div>
            <div class="stat-label">Goals Achieved</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
