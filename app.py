"""
Birthday Countdown Calendar for My Beloved Wife ❤️
A special interactive calendar counting down to December 5th
"""

from datetime import date

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Birthday Countdown ❤️",
    page_icon="🎄",
    layout="wide",
)

# Custom CSS for the advent calendar
st.markdown(
    """
<style>
.main-header {
    font-size: 3rem;
    color: #d63384;
    text-align: center;
    margin-bottom: 2rem;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
}
.week-header {
    font-size: 1.5rem;
    color: #198754;
    text-align: center;
    margin: 1.5rem 0 1rem 0;
    font-weight: bold;
}
.calendar-button {
    background: linear-gradient(45deg, #ff6b6b, #ee5a52);
    color: white;
    border: none;
    border-radius: 15px;
    padding: 20px;
    font-size: 1.2rem;
    font-weight: bold;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    width: 100%;
    height: 80px;
}
.calendar-button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(0,0,0,0.3);
}
.opened-button {
    background: linear-gradient(45deg, #28a745, #20c997) !important;
}
.message-box {
    background: linear-gradient(135deg, #ffeef8, #f8d7da);
    border: 2px solid #d63384;
    border-radius: 15px;
    padding: 20px;
    margin: 10px 0;
    text-align: center;
    font-size: 1.1rem;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}
.love-message {
    font-size: 1.3rem;
    color: #d63384;
    font-weight: bold;
    line-height: 1.8;
    text-align: left;
    max-width: 100%;
    word-wrap: break-word;
}
</style>
""",
    unsafe_allow_html=True,
)

# Birthday countdown messages - customize these for your wife!
BIRTHDAY_MESSAGES = {
    # Week 1 - Nov 5 & 8 (30 days out)
    (
        5,
        "November",
    ): "Hi honey! Welcome to your birthday advent calendar hehe. We've been through a lot lately, and I just wanted to celebrate the most important woman in my life. I cherish you so much, and each day with you is a blessing and a joy. You make me better everyday and I cannot imagine life without you.\n\n Here's how your advent calendar is gonna work ok - we are gonna count down the weeks to your birthday, and every week will have 2 messages that you can open. One message will be a little note from me, and the other message will be a little gift from me to you hehe. I love you so so much and I want you to know that you are my love, joy and blessing always. Here's to you hun. BIRTHDAY MONTH BEGINS NOW!!! ❤️",
    (
        8,
        "November",
    ): "Your gift for this week is: A full body massage from your husband free of charge, anytime you want! 💆‍♀️ Show this message to me to redeem! Love youuu",
    # Week 2 - Nov 12 & 15
    (
        12,
        "November",
    ): "Welcome to another week closer to your birthday honey! You are amazing and I am so grateful for you in my life. I want to recognise you and tell you how much I appreciate you, for all the sacrifice and hard work that you endure to care and take care of our family. I know sometimes you feel like you don't get enough recognition for all that you do, and that sometimes people only see me and say good things about me but don't see the things that you do. But I see you, and I want to tell you that you matter. You get to also have the nice and good things that you want (I have seen all the times you deny yourself the things you want by gaslighting yourself HAHA). Well tell you what - Clari does deserve to have what she wants too! Which is why for this week (and also due to time pressure ahem Korea) I am giving you a special gift combined with this message! \n\nHint: did Jesus really take away that thing that you really wanted? 🤔",
    (
        15,
        "November",
    ): "For your gift this week, you get to redeem: A candlelight dinner date cooked by me hehe 🍽️❤️",
    # Week 3 - Nov 19 & 22
    (19, "November"): "No peeking!",
    (22, "November"): "No peeking!",
    # Week 4 - Nov 26 & 29
    (26, "November"): "No peeking!",
    (29, "November"): "No peeking!",
    # Final Week - Dec 2 & 5
    (2, "December"): "No peeking!",
    (5, "December"): "No peeking!",
}
# Initialize session state for opened days
if "opened_days" not in st.session_state:
    st.session_state.opened_days = set()


def get_week_dates():
    """Get dates organized by weeks counting down to birthday on Dec 5"""
    # Birthday countdown calendar - starting from Nov 5th
    # Each entry is (day, month, emoji)
    birthday_dates = {
        "Week 1 - Week of Nov 5 🍂": [(5, "November", "🍂"), (8, "November", "🍂")],
        "Week 2 - Week of Nov 12 🍁": [(12, "November", "🍁"), (15, "November", "🍁")],
        "Week 3 - Week of Nov 19 (Thanksgiving Week) 🦃": [
            (19, "November", "🦃"),
            (22, "November", "🦃"),
        ],
        "Week 4 - Week of Nov 26 (Korea time) ❄️": [
            (26, "November", "❄️"),
            (29, "November", "❄️"),
        ],
        "🎂 BIRTHDAY WEEK - DECEMBER! 🎉": [
            (2, "December", "🎂"),
            (5, "December", "🎉"),
        ],
    }
    return birthday_dates


def create_calendar_button(date_info, message):
    """Create a calendar button for a specific day"""
    day, month_name, emoji = date_info
    is_opened = day in st.session_state.opened_days
    button_class = "opened-button" if is_opened else "calendar-button"

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button(
            f"{emoji} {month_name} {day} {emoji}"
            if not is_opened
            else f"✅ {month_name} {day} - Opened!",
            key=f"day_{day}_{month_name}",
            help=f"Click to reveal your message for {month_name} {day}!",
        ):
            st.session_state.opened_days.add(day)
            st.rerun()

    # Show message if day is opened
    if is_opened:
        # Convert line breaks to HTML br tags for proper display
        formatted_message = message.replace("\n", "<br>")
        st.markdown(
            f'<div class="message-box"><div class="love-message">{formatted_message}</div></div>',
            unsafe_allow_html=True,
        )


def main():
    # Main title
    st.markdown(
        '<h1 class="main-header">🎄 Clari\'s Birthday Month Advent Calendar 🎂</h1>',
        unsafe_allow_html=True,
    )

    # Sweet intro message
    st.markdown(
        """
        <div style="text-align: center; font-size: 1.2rem; color: #6c757d; margin-bottom: 2rem; font-style: italic;">
        ✨ To my special little squishy - Lots of love, Tris ✨
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Progress indicator
    # Calculate current date and days remaining
    current_date = date.today()
    birthday_date = date(2025, 12, 5)  # December 5, 2025
    days_remaining = (birthday_date - current_date).days

    # Calculate countdown progress (from Nov 5 to Dec 5 = 30 days total)
    countdown_start = date(2025, 11, 5)  # November 5, 2025
    total_countdown_days = (birthday_date - countdown_start).days
    days_elapsed = (current_date - countdown_start).days
    countdown_progress = (days_elapsed / total_countdown_days) * 100

    st.markdown("---")

    # Progress indicator with center alignment
    st.markdown(
        """
        <style>
        .progress-container {
            text-align: center;
            margin: 2rem 0;
        }
        .progress-container [data-testid="metric-container"] {
            background-color: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 10px;
            padding: 1rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Create a container div for centering
    st.markdown('<div class="progress-container">', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📅 Today's Date", current_date.strftime("%B %d, %Y"))
    with col2:
        if days_remaining > 0:
            st.metric("⏰ Days to Birthday", f"{days_remaining} days")
        elif days_remaining == 0:
            st.metric("🎉 Birthday Status", "TODAY! 🎂")
        else:
            st.metric("🎂 Birthday", "Celebrated! ✨")
    with col3:
        st.metric("🎯 Countdown Progress", f"{countdown_progress:.0f}%")

    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")

    # Create the calendar
    week_dates = get_week_dates()

    for week_name, days in week_dates.items():
        # Check if the week should be visible based on current date
        if len(days) > 0:
            # Get the first date of the week to determine if week should be shown
            first_day, first_month, _ = days[0]

            # Create date object for the first day of the week
            if first_month == "November":
                week_start_date = date(2025, 11, first_day)
            else:  # December
                week_start_date = date(2025, 12, first_day)

            # Only show the week if current date is on or after the week start date
            if current_date >= week_start_date:
                st.markdown(
                    f'<div class="week-header">{week_name}</div>',
                    unsafe_allow_html=True,
                )

                # Handle different week layouts
                if len(days) == 1:
                    # Special single day (birthday) - center it
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        day_num, month_name, _ = days[
                            0
                        ]  # Extract day and month from tuple
                        message_key = (day_num, month_name)
                        create_calendar_button(days[0], BIRTHDAY_MESSAGES[message_key])
                else:
                    # Regular week with 2 days
                    col1, col2 = st.columns(2)

                    with col1:
                        if len(days) > 0:
                            day_num, month_name, _ = days[
                                0
                            ]  # Extract day and month from tuple
                            message_key = (day_num, month_name)
                            create_calendar_button(
                                days[0], BIRTHDAY_MESSAGES[message_key]
                            )

                    with col2:
                        if len(days) > 1:
                            day_num, month_name, _ = days[
                                1
                            ]  # Extract day and month from tuple
                            message_key = (day_num, month_name)
                            create_calendar_button(
                                days[1], BIRTHDAY_MESSAGES[message_key]
                            )

                st.markdown("<br>", unsafe_allow_html=True)

    # Special completion message
    total_messages = len(BIRTHDAY_MESSAGES)
    opened_count = len(st.session_state.opened_days)
    if opened_count == total_messages:
        st.balloons()
        st.markdown(
            """
            <div style="background: linear-gradient(135deg, #ff6b6b, #feca57); color: white; padding: 30px; 
                        border-radius: 20px; text-align: center; font-size: 1.5rem; font-weight: bold; 
                        margin: 30px 0; box-shadow: 0 10px 30px rgba(0,0,0,0.2);">
                � HAPPY BIRTHDAY, MY LOVE! �<br>
                You've unlocked all your birthday countdown messages!<br>
                I hope your special day is as wonderful as you are! ❤️�✨
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Footer with love
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #d63384; font-size: 1.1rem; font-style: italic; margin-top: 2rem;'>
            Made with endless love for my love, joy and blessing ❤️😊💫<br>
            🎉 Happy birthday honey! 🎉
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
