
import streamlit as st

st.title(":rainbow[Daily Habit Tracker]")

st.markdown("### :green[**Welcome to your journey of becoming a better version of yourself!**]")

# 1. Dictionary of habits and sub sections

habits = {
    "💧 Drink Water": ["Morning", "Afternoon", "Evening"],
    
    "🏃 Exercise": ["Gym", "Yoga", "Walking", "Cycling"],
    
    "📚 Study": ["Communication Skills", "Coding Practice", "Interview Preparation", "Read Current Affairs"],
    
    "🌿 Healthy Lifestyle": ["Sleep for 8 hours", "Reduce Screen Time"],
    
    "🥗 Healthy Food": ["Eat fruits", "Eat vegetables", "No Junk"],
    
    "💻 Productivity": ["Make To-Do List", "Learn New Skills", "Plan My Day"],
    
    "🧴 Personal Care": ["Skincare", "Haircare", "Clean My Room"]
}

# 2. Empty list

completed = []

# 3. Display checkboxes

st.subheader("My Daily Goals 💪")

for habit, sub_habits in habits.items():

    st.write(f"**{habit}**")

    for sub_habit in sub_habits:

        status = st.checkbox(sub_habit)

        if status:
            completed.append(sub_habit)

# 4. Calculate progress

total = sum(len(sub_habits) for sub_habits in habits.values())

done = len(completed)

progress = done / total

percentage = (done / total) * 100

# 5. Display progress

st.subheader("📊 Your Progress")

st.markdown(f":green[**{percentage:.0f}%**]")

st.progress(progress)

st.write(f"✅ Completed: {done} activities")

st.write(f"⏳ Remaining: {total - done} activities")


# 6. Submit button

if st.button("Submit My Progress", type="primary"):

    if done == total:

        st.success("Amazing! You have completed all your habits!")

        st.balloons()

    else:

        st.warning(f"You completed {done} out of {total} activities.")

        st.info(f"{total - done} activities remaining. Keep going!")

