import streamlit as st
from datetime import datetime
import pytz

# Page Configuration
st.set_page_config(
    page_title="LCCDxWPPD JB Teambuilding",
    page_icon="🌏",
    layout="centered"
)

# Custom CSS for clean cards and badges
st.markdown("""
<style>
    .event-card {
        background-color: #f8f9fa;
        border-left: 5px solid #ff4b4b;
        padding: 15px 20px;
        border-radius: 8px;
        margin-bottom: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .event-card.transport { border-left-color: #3b82f6; }
    .event-card.food { border-left-color: #f59e0b; }
    .event-card.activity { border-left-color: #10b981; }
    .time-badge {
        font-weight: 700;
        color: #1f2937;
        font-size: 1.05rem;
    }
    .category-tag {
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        padding: 2px 8px;
        border-radius: 12px;
        background-color: #e5e7eb;
        color: #374151;
        float: right;
    }
    .event-title {
        font-size: 1.2rem;
        font-weight: 700;
        margin: 5px 0;
        color: #111827;
    }
    .event-desc {
        color: #4b5563;
        font-size: 0.95rem;
        margin-bottom: 8px;
    }
    @media (prefers-color-scheme: dark) {
        .event-card { background-color: #1e293b; }
        .time-badge, .event-title { color: #f8fafc; }
        .event-desc { color: #cbd5e1; }
    }
    
    /* Smaller text and labels inside expanders */
    [data-testid="stExpander"] [data-testid="stExpanderDetails"] p,
    [data-testid="stExpander"] [data-testid="stExpanderDetails"] div,
    [data-testid="stExpander"] [data-testid="stMetricLabel"] {
        font-size: 0.85rem !important; ;
    }
    /* Smaller metric numbers inside expanders */
    [data-testid="stExpander"] [data-testid="stMetricValue"] {
        font-size: 1.05rem !important;
    }
</style>
""", unsafe_allow_html=True)

# Header Section
st.title("🌏 LCCDxWPPD Teambuilding - 20pax")
st.subheader("📅 Tuesday, 8 December 2026 • Johor Bahru")

# Countdown / Date Status (SGT)
sg_tz = pytz.timezone("Asia/Singapore")
now = datetime.now(sg_tz)
event_date = sg_tz.localize(datetime(2026, 12, 8, 10, 20))
days_left = (event_date.date() - now.date()).days

if days_left > 0:
if days_left > 0:
    st.info(f"⏳ **{days_left} days to go!** Don't forget your Passport, Travel Insurance, Overseas Roaming and Sign BCA Indemnity Form.")
elif days_left == 0:
    st.success("🎉 **Today is the day!** Have a great time in JB!")
else:
    st.caption("Archive itinerary from 8 December 2026.")

# Attach / Download PDF file stored in the same GitHub folder
pdf_filename = "BCA Letter of Indemnity.pdf"
try:
    with open(pdf_filename, "rb") as pdf_file:
        st.download_button(
            label="📄 Download BCA Letter of Indemnity PDF",
            data=pdf_file.read(),
            file_name=pdf_filename,
            mime="application/pdf"
        )
except FileNotFoundError:
    st.caption(f"PDF file (`{pdf_filename}`) not yet uploaded to repository.")

st.divider()


st.divider()

# Itinerary Data
itinerary = [
    {
        "time": "10:20 AM",
        "title": "Meet Up",
        "category": "Transport",
        "desc": "Meet at Woodlands Train Checkpoint for LCCD Folks. WPPD Folks bus in.",
        "link": "https://share.google/tpjS46reXPhvir4iy",
        "link_text": "📍 Open in Google Maps"
    },
    {
        "time": "10:30 AM",
        "title": "Gate Opens & Clear Customs",
        "category": "Transport",
        "desc": "Woodlands Train Checkpoint immigration clearance.",
        "link": None,
        "link_text": None
    },
    {
        "time": "11:00 AM",
        "title": "Train Departs for JB",
        "category": "Transport",
        "desc": "KTM Shuttle Tebrau from Woodlands to JB Sentral.",
        "link": None,
        "link_text": None
    },
    {
        "time": "11:05 AM",
        "title": "Arrive at JB & Grab to Mount Austin for Lunch",
        "category": "Transport",
        "desc": "Grab to Mount Austin (~25 mins drive).",
        "link": None,
        "link_text": None
    },
    {
        "time": "11:45 AM",
        "title": "Lunch at Edward's Urban Fish & Chips - Muslim Friendly",
        "category": "Food",
        "desc": "Group lunch at Mount Austin. Booking made",
        "link": "https://share.google/BpjvtCCCfYlwHPuJc",
        "link_text": "📍 Open in Google Maps"
    },
    {
        "time": "1:30 PM",
        "title": "Boardgames (Teambuilding)",
        "category": "Activity",
        "desc": "Life Boardgames - 桌游馆 (~8 mins drive from lunch). Booking made.",
        "link": "https://share.google/nsbKARz0HP1lNV0zI",
        "link_text": "📍 Open in Google Maps"
    },
    {
        "time": "3:15 PM",
        "title": "Grab to Mid Valley Southkey",
        "category": "Transport",
        "desc": "Travel from Mount Austin to The Mall, Mid Valley Southkey (~15 mins drive).",
        "link": "https://share.google/dEvu8Z1kcm4GgZkzX",
        "link_text": "📍 Open in Google Maps"
    },
    {
        "time": "4:00 PM",
        "title": "Free & Easy / Massage at Siam Oasis",
        "category": "Activity",
        "desc": "Be there 10mins earlier. Staggered massage slots scheduled (see breakdown below). LCCD booking under Doreen, WPPD booking under Lynna. Go direct to Siam Oasis and make payment for your own massage.",
        "link": "https://share.google/0cOG5zLtevZpKAzZg",
        "link_text": "📍 Open Siam Oasis Location",
        "massage_slots": True
    },
    {
        "time": "6:30 PM",
        "title": "Dinner at Madam Kwan's Mid Valley Southkey  ",
        "category": "Food",
        "desc": "Group dinner. Booking made.",
        "link": "https://share.google/NmpCYyl1PIurTs8hx",
        "link_text": "📍 Open in Google Maps"
    },
    {
        "time": "8:15 PM",
        "title": "Grab to JB Train Station",
        "category": "Transport",
        "desc": "Head back to JB Sentral (~15 mins drive).",
        "link": "https://share.google/2Xm7vUUWh9mvbQ3lT",
        "link_text": "📍 Open in Google Maps"
    },
    {
        "time": "9:00 PM",
        "title": "Gate Opens",
        "category": "Transport",
        "desc": "JB Sentral gate opens for boarding and customs clearance.",
        "link": None,
        "link_text": None
    },
    {
        "time": "9:30 PM",
        "title": "Train Back to Singapore",
        "category": "Transport",
        "desc": "KTM Shuttle Tebrau departs JB Sentral.",
        "link": None,
        "link_text": None
    },
    {
        "time": "9:35 PM",
        "title": "Arrive in Singapore",
        "category": "Transport",
        "desc": "Arrive at Woodlands Train Checkpoint. Home sweet home!",
        "link": None,
        "link_text": None
    }
]

# Sidebar Filters & Quick Checklist
with st.sidebar:
    st.header("🔍 Filter Schedule")
    selected_categories = st.multiselect(
        "Show categories:",
        options=["Transport", "Food", "Activity"],
        default=["Transport", "Food", "Activity"]
    )
    
    st.divider()
    st.header("🎒 Quick Checklist")
    st.checkbox("Physical Passport (>6 mos validity)", value=False)
    st.checkbox("Malaysia Digital Arrival Card (MDAC)", value=False)
    st.checkbox("KTM Train Ticket QR / Passport linked", value=False)
    st.checkbox("MYR Cash / YouTrip / Wise Card", value=False)
    st.checkbox("Roaming Data / eSIM enabled", value=False)

# Render Timeline
filtered_items = [item for item in itinerary if item["category"] in selected_categories]

if not filtered_items:
    st.warning("Select at least one category in the sidebar to view the schedule.")
else:
    for item in filtered_items:
        cat_class = item["category"].lower()
        link_html = f'<a href="{item["link"]}" target="_blank" style="text-decoration:none; font-weight:600; color:#2563eb;">{item["link_text"]}</a>' if item["link"] else ""
        
        st.markdown(f"""
        <div class="event-card {cat_class}">
            <span class="category-tag">{item["category"]}</span>
            <div class="time-badge">🕒 {item["time"]}</div>
            <div class="event-title">{item["title"]}</div>
            <div class="event-desc">{item["desc"]}</div>
            {link_html}
        </div>
        """, unsafe_allow_html=True)

        # Dedicated expander for the Siam Oasis Massage Slots
        if item.get("massage_slots"):
            with st.expander("💆 View Siam Oasis Massage Schedule", expanded=True):
                col1, col2, col3 = st.columns(3)
                col1.metric("4:00 PM", "Hui Chun, Doreen, Ai Lin, Chew Ling, Jabar")
                col2.metric("4:30 PM", "Jolene")
                col3.metric("5:00 PM", "Wai Yee, Celine, Lynna, Stacy")

st.divider()
st.caption("LCCDxWPPD Teambuilding • Built with Streamlit")
