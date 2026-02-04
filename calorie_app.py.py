import streamlit as st

food_calories = {
    "rice": 1.3, "chapati": 1.2, "idli": 0.4, "dosa": 1.60,
    "banana": 1.05, "apple": 0.95, "milk": 1.50, "egg": 0.78,
    "chicken": 2.50, "burger": 3.00, "fish": 1.0
}
available_foods = list(food_calories.keys())

st.title("🍽️ Smart Calorie Counter")

# Session state for total and log
if 'total_calories' not in st.session_state:
    st.session_state.total_calories = 0
if 'food_log' not in st.session_state:
    st.session_state.food_log = []

# Sidebar for inputs
with st.sidebar:
    st.header("Add Food")
    food = st.selectbox("Select food:", [""] + available_foods)
    quantity = st.number_input("Quantity (grams):", min_value=1.0, step=1.0)
    
    if st.button("Add to Log") and food:
        calories = food_calories[food] * quantity
        st.session_state.total_calories += calories
        st.session_state.food_log.append({
            "food": food.capitalize(), "quantity": quantity, "calories": calories
        })
        st.success(f"Added {food.capitalize()}: {calories:.1f} cal")
    elif st.button("Add to Log"):
        st.error("Please select a food!")

# Main display
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Calories", f"{st.session_state.total_calories:.1f}")
with col2:
    if st.button("🔄 Reset"):
        st.session_state.total_calories = 0
        st.session_state.food_log = []
        st.rerun()

st.subheader("Food Log")
if st.session_state.food_log:
    st.dataframe(st.session_state.food_log)
else:
    st.info("No foods added yet!")

# Reset button
if st.button("💾 Download Log (CSV)"):
    import pandas as pd
    df = pd.DataFrame(st.session_state.food_log)
    st.download_button("Download", df.to_csv(index=False), "calorie_log.csv")
