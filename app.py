import streamlit as st
import random
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Space Explorer Pro", page_icon="🚀", layout="centered")

# --- INITIALIZING SESSION STATE ---
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'health' not in st.session_state:
    st.session_state.health = 100
if 'level' not in st.session_state:
    st.session_state.level = 1
if 'game_over' not in st.session_state:
    st.session_state.game_over = False

# --- GAME FUNCTIONS ---
def reset_game():
    st.session_state.score = 0
    st.session_state.health = 100
    st.session_state.level = 1
    st.session_state.game_over = False

def encounter_enemy():
    st.warning("🚨 WARNING: An Alien ship appeared!")
    action = st.radio("Choose your action:", ["Attack", "Shield", "Escape"])
    
    if st.button("Confirm Action"):
        outcome = random.randint(1, 10)
        if action == "Attack":
            if outcome > 4:
                st.success("🎯 Direct Hit! You destroyed the enemy.")
                st.session_state.score += 50
            else:
                st.error("💥 You missed! The enemy hit you back.")
                st.session_state.health -= 20
        elif action == "Shield":
            st.info("🛡️ Shield activated. Minimal damage taken.")
            st.session_state.health -= 5
        elif action == "Escape":
            if outcome > 7:
                st.success("💨 Successful escape!")
            else:
                st.error("🛑 Escape failed! You took damage.")
                st.session_state.health -= 15

# --- USER INTERFACE ---
st.title("🌌 Space Explorer: The Lost Galaxy")
st.markdown(f"**Pilot:** Mahmoud | **Current Level:** {st.session_state.level}")

# Sidebar Stats
st.sidebar.header("Dashboard")
st.sidebar.metric("Health", f"{st.session_state.health}%")
st.sidebar.metric("Score", st.session_state.score)

if st.session_state.health <= 0:
    st.session_state.game_over = True

if not st.session_state.game_over:
    st.write("---")
    st.write("### Mission Log")
    st.write("You are navigating through a dangerous asteroid belt. What is your next move?")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Explore Deep Space"):
            with st.spinner("Searching..."):
                time.sleep(1)
                event = random.choice(["treasure", "enemy", "nothing"])
                if event == "treasure":
                    st.balloons()
                    st.success("💎 You found Space Crystals! +100 Points")
                    st.session_state.score += 100
                elif event == "enemy":
                    encounter_enemy()
                else:
                    st.info("The sector is quiet... keep moving.")
    
    with col2:
        if st.button("Repair Ship"):
            if st.session_state.score >= 50:
                st.session_state.health = min(100, st.session_state.health + 20)
                st.session_state.score -= 50
                st.success("🔧 Repairs complete! +20 Health")
            else:
                st.error("❌ Not enough score points to repair (Need 50).")

    # Level Up Logic
    if st.session_state.score >= (st.session_state.level * 300):
        st.session_state.level += 1
        st.info(f"🎊 Level Up! You are now Level {st.session_state.level}")

else:
    st.error("💀 GAME OVER! Your ship was destroyed.")
    st.write(f"Final Score: {st.session_state.score}")
    if st.button("Restart Mission"):
        reset_game()
        st.rerun()

st.write("---")
st.caption("Developed by Mahmoud | Powered by Python & Streamlit")
