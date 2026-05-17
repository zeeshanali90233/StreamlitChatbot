import streamlit as st


st.title("Zeta AI Chatbot")
st.header("This is st.header")
st.subheader("This is st.subheader")
st.caption("This is st.caption � small grey text")

st.divider()

st.subheader("Text")

st.text("Enter uoru Query yo use this CHabto")

st.write("st.write � works with text, numbers, dicts, dataframes and more")

st.divider()

# form

# Name Input
st.text_input("Name", placeholder="Enter your name here")
# Email Input
st.text_input("Email", placeholder="Enter your email here")
# Message Input
st.text_area("Message", placeholder="Type your message here")
# Age
st.number_input("Age", min_value=1, max_value=120, value=25)
# Country
st.selectbox("Country", ["Pakistan", "USA", "UK", "India", "Other"])
# Hobbies
st.multiselect("Hobbies", ["Reading", "Gaming", "Cooking", "Sports", "Music"])


# spinneer
st.spinner("Loading...")  # Show spinner with message
st.success("Data loaded successfully!")  # Show success message after loading


# Percentage Calculatore
obt_marks = st.number_input("Obtained Marks", min_value=0, value=0)
total_marks = st.number_input("Total Marks", min_value=1, value=100)

if st.button("Calculate Percentage"):
    percentage = (obt_marks / total_marks) * 100
    st.write(f"Your Percentage: {percentage:.2f}%")












# -----------------------------------------
# 3. INPUT WIDGETS (standalone)
# -----------------------------------------
st.subheader("Input Widgets")

name = st.text_input("Your Name", placeholder="e.g. Alice")

bio = st.text_area("Short Bio", placeholder="Tell us about yourself...")

age = st.number_input("Your Age", min_value=1, max_value=120, value=25)

password = st.text_input("Password", type="password")

country = st.selectbox("Country", ["Pakistan", "USA", "UK", "India", "Other"])

hobbies = st.multiselect("Hobbies", ["Reading", "Gaming", "Cooking", "Sports", "Music"])

gender = st.radio("Gender", ["Male", "Female", "Prefer not to say"], horizontal=True)

agree = st.checkbox("I agree to the Terms and Conditions")

dark_mode = st.toggle("Enable Dark Mode")

experience = st.slider("Years of Experience", 0, 30, 2)

dob = st.date_input("Date of Birth")

fav_color = st.color_picker("Favourite Color", "#FF4B4B")

st.divider()

# -----------------------------------------
# 4. FORM (batch submission)
# -----------------------------------------
st.subheader("Form � all inputs submit together")

with st.form("registration_form"):
    st.markdown("### Registration Form")

    f_name  = st.text_input("First Name")
    l_name  = st.text_input("Last Name")
    f_email = st.text_input("Email", placeholder="you@example.com")
    f_age   = st.number_input("Age", min_value=1, max_value=120, value=18)
    f_city  = st.selectbox("City", ["Karachi", "Lahore", "Islamabad", "Other"])
    f_skill = st.multiselect("Skills", ["Python", "SQL", "Excel", "Machine Learning"])
    f_level = st.radio("Experience Level", ["Beginner", "Intermediate", "Advanced"])
    f_agree = st.checkbox("I agree to the terms")

    submitted = st.form_submit_button("Register")

if submitted:
    if not f_name or not l_name or not f_email:
        st.error("Please fill in Name and Email before submitting.")
    elif not f_agree:
        st.warning("You must agree to the terms to register.")
    else:
        st.success(f"Welcome, {f_name} {l_name}! Registration complete.")
        st.write({
            "Email": f_email,
            "Age": f_age,
            "City": f_city,
            "Skills": f_skill,
            "Level": f_level,
        })
