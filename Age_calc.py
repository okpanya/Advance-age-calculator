
import streamlit as st
from datetime import date, datetime, time
import calendar

st.set_page_config(
    page_title="Advanced Age Calculator",
    page_icon="🎂",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #f4f6fb;
}
.block-container {
    max-width: 900px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #5268df, #8665d9);
    width: 100%;
    min-height: 150px;
    box-sizing: border-box;
    padding: 40px 20px;
    border-radius: 22px;
    text-align: center;
    color: white;
    margin-top: 20px;
    margin-bottom: 30px;
    overflow: visible;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}.

.hero h1 {
    font-size: 38px;
    line-height: 1.3;
    margin: 0;
    padding: 0;
    color: white;
    overflow: visible;
}
.hero p {
    font-size: 16px;
    margin-top: 10px;
    color: #eeeeff;
}
.section {
    background: white;
    padding: 22px;
    border-radius: 17px;
    margin-bottom: 20px;
    border: 1px solid #e8eaf2;
}
.result-card {
    background: white;
    padding: 20px 10px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #e5e9f3;
    box-shadow: 0 3px 12px rgba(30,50,100,0.05);
}
.result-number {
    font-size: 30px;
    font-weight: 800;
    color: #5268df;
}
.result-label {
    font-size: 13px;
    color: #718096;
}
.stButton > button {
    background: linear-gradient(120deg, #5268df, #8665d9);
    color: white;
    border: none;
    border-radius: 12px;
    height: 50px;
    font-size: 16px;
    font-weight: bold;
}
.stButton > button:hover {
    color: white;
    border: none;
    opacity: 0.9;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🎂 AGE CALCULATOR</h1>
    <p>Discover your life in numbers</p>
</div>
""", unsafe_allow_html=True)

#st.subheader("📅 Enter Your Birth Details")
st.markdown(
    "<h3 style='text-align: center;'>📅 Enter Birth Details</h3>",
    unsafe_allow_html=True
)

dob = st.date_input(
    "Date of Birth",
    value=date(2000, 1, 1),
    min_value=date(1900, 1, 1),
    max_value=date.today()
)

birth_time = st.time_input(
    "Time of Birth",
    value=time(0, 0)
)

calculate = st.button(
    "✨ CALCULATE MY AGE",
    use_container_width=True
)
st.markdown('</div>', unsafe_allow_html=True)

if calculate:
    now = datetime.now()
    birth = datetime.combine(dob, birth_time)

    if birth > now:
        st.error("Your birth date and time cannot be in the future.")

    else:
        years = now.year - birth.year
        if (now.month, now.day, (now.hour, now.minute, now.second)) < (
            dob.month, dob.day, (birth.hour, birth.minute, birth.second)
        ):
            years -= 1

        anniversary_year = dob.year + years
        anniversary_day = min(
            dob.day,
            calendar.monthrange(anniversary_year, dob.month)[1]
        )
        last_birthday = datetime.combine(
            date(anniversary_year, dob.month, anniversary_day),
            birth_time
        )

        next_year = anniversary_year + 1
        next_day = min(
            dob.day,
            calendar.monthrange(next_year, dob.month)[1]
        )
        next_birthday = datetime.combine(
            date(next_year, dob.month, next_day),
            birth_time
        )

        remaining = now - last_birthday
        months = 0
        cursor = last_birthday

        while True:
            candidate_month = cursor.month + 1
            candidate_year = cursor.year
            if candidate_month > 12:
                candidate_month = 1
                candidate_year += 1

            candidate_day = min(
                dob.day,
                calendar.monthrange(candidate_year, candidate_month)[1]
            )
            candidate = cursor.replace(
                year=candidate_year,
                month=candidate_month,
                day=candidate_day
            )

            if candidate > now:
                break

            cursor = candidate
            months += 1

        days = (now - cursor).days
        elapsed = now - birth

        total_seconds = int(elapsed.total_seconds())
        total_days = elapsed.days
        total_weeks = total_days // 7
        total_hours = total_seconds // 3600
        total_minutes = total_seconds // 60
        total_months = years * 12 + months

        birthday_countdown = (next_birthday - now).days

        st.markdown("---")
        st.subheader("🎉 Your Exact Age")

        cols = st.columns(3)
        for col, number, label in zip(
            cols,
            [years, months, days],
            ["YEARS", "MONTHS", "DAYS"]
        ):
            with col:
                st.markdown(f"""
                <div class="result-card">
                    <div class="result-number">{number}</div>
                    <div class="result-label">{label}</div>
                </div>
                """, unsafe_allow_html=True)

        st.write("")
        st.subheader("🌍 Your Life Statistics")

        stats = [
            ("📆 Total Days", f"{total_days:,}"),
            ("🗓️ Total Weeks", f"{total_weeks:,}"),
            ("📅 Total Months", f"{total_months:,}"),
            ("⏰ Total Hours", f"{total_hours:,}"),
            ("⌛ Total Minutes", f"{total_minutes:,}"),
            ("⏱️ Total Seconds", f"{total_seconds:,}")
        ]

        for i in range(0, 6, 2):
            cols = st.columns(2)
            for col, item in zip(cols, stats[i:i+2]):
                with col:
                    st.metric(item[0], item[1])

        st.write("")
        st.subheader("🎁 Your Next Birthday")

        st.markdown(f"""
        <div class="result-card">
            <div class="result-number">🎂 {birthday_countdown}</div>
            <div class="result-label">DAYS UNTIL YOUR NEXT BIRTHDAY</div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.subheader("📖 Birth Information")

        st.info(f"""
        **Date of Birth:** {dob.strftime("%A, %d %B %Y")}

        **Day You Were Born:** {dob.strftime("%A")}

        **Birth Time:** {birth_time.strftime("%I:%M %p")}
        """)

        st.balloons()

st.markdown("---")
st.markdown(
    "<center>❤️ Developed by Okpanya Dominic | Advanced Age Calculator</center>",
    unsafe_allow_html=True
)
