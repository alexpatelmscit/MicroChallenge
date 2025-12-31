import streamlit as st
import random
import datetime
import io

st.set_page_config(page_title="Micro-Challenge Hub", page_icon="🎯", layout="wide")

# ---------------------------
# Version stamp for tracking
# ---------------------------
if "streak" not in st.session_state:
    st.session_state.streak = 0
if "last_date" not in st.session_state:
    st.session_state.last_date = None

current_date = datetime.date.today()
if st.session_state.last_date != current_date:
    st.session_state.streak += 1
    st.session_state.last_date = current_date

st.caption(f"Daily streak: {st.session_state.streak} days")

# ---------------------------
# Pools of challenges
# ---------------------------
mindset_pool = [
    "Write down 3 things you’re grateful for",
    "Visualize your top goal for 2 minutes",
    "Replace one negative thought with a positive one"
]

physical_pool = [
    "Do 20 squats before lunch",
    "Hold a plank for 60 seconds",
    "Stretch for 5 minutes"
]

learning_pool = [
    "Read 2 pages of a technical article",
    "Watch a 5-minute tutorial",
    "Learn one new keyboard shortcut"
]

nutrition_pool = [
    "Drink a glass of water before every meal",
    "Eat one fruit today",
    "Avoid sugary snacks for the day"
]

tech_pool = [
    "Try one new Git command",
    "Explore a Python library you haven’t used",
    "Read about Docker basics"
]

social_pool = [
    "Send a thank-you message to a colleague",
    "Call a friend you haven’t spoken to in a while",
    "Compliment someone sincerely"
]

# ---------------------------
# Helper function
# ---------------------------
def pick_one(pool):
    return random.choice(pool)

# ---------------------------
# Shuffle button
# ---------------------------
if st.button("🔄 Shuffle Challenges"):
    st.session_state.shuffle = True

# ---------------------------
# Generate picks
# ---------------------------
picks = {
    "💡 Mindset Challenge": pick_one(mindset_pool),
    "🏋️ Physical Challenge": pick_one(physical_pool),
    "📚 Learning Challenge": pick_one(learning_pool),
    "🍎 Nutrition Challenge": pick_one(nutrition_pool),
    "💻 Tech Skill Challenge": pick_one(tech_pool),
    "🌍 Social Challenge": pick_one(social_pool),
}

# ---------------------------
# Display cards
# ---------------------------
for category, item in picks.items():
    st.markdown(f"<div style='background:#fff;padding:15px;border-radius:10px;box-shadow:0 2px 6px rgba(0,0,0,0.1);margin-bottom:15px;'>"
                f"<h3>{category}</h3><p>{item}</p></div>", unsafe_allow_html=True)

# ---------------------------
# Save & Share
# ---------------------------
output = io.StringIO()
for category, item in picks.items():
    output.write(f"{category}: {item}\n")

st.download_button(
    label="💾 Save My Challenges (TXT)",
    data=output.getvalue(),
    file_name="daily_challenges.txt",
    mime="text/plain"
)

st.text_area("📤 Share My Challenges", output.getvalue(), height=150)
