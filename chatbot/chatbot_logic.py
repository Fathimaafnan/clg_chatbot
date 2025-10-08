# chatbot_logic.py

def get_bot_response(user_query):
    user_query = user_query.lower()

    # --------- GREETINGS ----------
    greetings = ["hello", "hi", "hey","hy", "good morning", "good afternoon", "good evening"]
    if any(word in user_query for word in greetings):
        return (
            "👋 Welcome to IVY Chatbot of College of Engineering Vadakara!<br>"
            "How can I help you today? 🤖"
        )

    # --------- ADMISSION QUERIES ----------
    if "admission" in user_query or "apply" in user_query or "enroll" in user_query or "join" in user_query:
        return (
            '📢 Admissions for 2025 batch are open!<br>'
            '👉 B.Tech programs start in August 2025.<br>'
            '👉 MCA program also available.<br><br>'
            '✅ Admission Process:<br>'
            '1. Visit our official website: <a href="https://www.cev.ac.in/en/admission-2.html" target="_blank">https://www.cev.ac.in/en/admission-2.html</a><br>'
            '2. Check eligibility & fill online application.<br>'
            '3. Submit documents & pay fees online.<br><br>'
        )

    # --------- COURSES ----------
    elif "course" in user_query or "courses" in user_query or "program" in user_query:
        return (
            '📚 Our college offers the following programs:<br><br>'
            '1. B.Tech IT - 4 years - ₹4.83 Lakhs - 60 seats<br>'
            '2. B.Tech Civil Engineering - 4 years - ₹4.83 Lakhs - 60 seats<br>'
            '3. B.Tech ECE - 4 years - ₹4.83 Lakhs - 60 seats<br>'
            '4. B.Tech EEE - 4 years - ₹4.83 Lakhs - 60 seats<br>'
            '5. MCA - 2 years - ₹1.08 Lakhs - 60 seats<br><br>'
            '👉 Full details: <a href="https://collegedunia.com/college/55236-college-of-engineering-vadakara-cev-kozhikode/courses-fees" target="_blank">https://collegedunia.com/college/55236-college-of-engineering-vadakara-cev-kozhikode/courses-fees</a><br>'
        )

    # --------- FEES ----------
    elif "fee" in user_query or "fees" in user_query or "tuition" in user_query:
        return (
            '💰 Fee Structure:<br>'
            '- All B.Tech Programs: ₹4.83 Lakhs (total)<br>'
            '- MCA Program: ₹1.08 Lakhs (total)<br><br>'
            '👉 Details: <a href="http://cev.ac.in/course.html" target="_blank">http://cev.ac.in/course.html</a><br>'
        )

    # --------- PLACEMENTS ----------
    elif "placement" in user_query or "job" in user_query or "career" in user_query:
        return (
            '💼 Our students are placed in top companies every year.<br>'
            '👉 Placement details: <a href="https://www.cev.ac.in/en/placement-2024.html" target="_blank">https://www.cev.ac.in/en/placement-2024.html</a><br>'
        )

    # --------- WEBSITE ----------
    elif "website" in user_query or "college link" in user_query:
        return (
            '🌐 Official website: <a href="https://www.cev.ac.in/en/" target="_blank">https://www.cev.ac.in/en/</a><br>'
        )
    
    # ---------LOCATION --------------
    elif "location" in user_query or "root map" in user_query:
        return (
            'The nearest railway station, Vadakara is 14 Km away from the campus.<br>'
            'for correct location: <a href="https://maps.app.goo.gl/nCxMmaPW3J4sFaf67" target="_blank">https://maps.app.goo.gl/nCxMmaPW3J4sFaf67</a><br>'
        )


    # --------- DEFAULT RESPONSE ----------
    else:
        return "Sorry, I did not understand your question. Please try again."
