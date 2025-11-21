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
    (
        19,
        "November",
    ): "Hi hun, I know its been a rough couple of weeks as we are overwhelmed with work and stressing about korea. I just wanted to say that you are such a strong and persevering person, and I admire your resilience and determination. Thank you for the times where you remain strong even when im weak, when you have to cover for me when i am tired or sick. I promise you that I will always do my best and continue improving so that i can lessen your mental burdens. I may not like to cook, but I do want to learn and practice more and make it a habit to cook for you because i love you v v much and i want you to be able to take some time off to relax. Anyway, you might be reading this while we are on the way to korea or alread in korea (cos im late this week sorry heh). Cant wait to enjoy some fun and adventuring with you. Love you very much my lil bean.",
    (
        22,
        "November",
    ): "Your gift for this week is: shall we make a gingerbread house together hehehe",
    # Week 4 - Nov 26 & 29
    (
        26,
        "November",
    ): "Hey hun, for this note, i wanted to do a little bit of reminiscing, and remind you of how i felt when i first starting falling for you. I remember vividly when i started catching feelings for you, the butterflies in my stomach, the nervousness when you asked me whats up hahaha. The more time i spent with you, the more i realised who you were - kind, thoughtful, caring, always putting others before yourself. You were always very gentle and warm with me, and i knew then that i couldnt not do anything for you were special. So sorry, even if you didnt ask me what was up on 20 april i would have still very much let you know that i had feelings for you after exams and kulim for you hehehe. What a wonderful joy it is that i get to have you as my wife. I really dont deserve you, and sometimes the mistakes i make really show that, but yknow God has shown me much grace and mercy that i throw that whole deserving logic out the window. I love you so very much, and i will continue to love you and cherish you each and every day. Love you silly.",
    (
        29,
        "November",
    ): "A BANOFFEE PIE for you (this time without any whipped cream ok) (when im back in SG) LOVE YOU",
    # Final Week - Dec 2 & 5
    (
        2,
        "December",
    ): "Birthday week!!! Do you think we'll be able to find an advent calendar here in korea? Im going to make it my objective to find a nice one for you (if i havent already revealed that im looking for one tadaa yes im looking for one). I want to do more things with you, spend more time with you, and properly make time for you hun. Starting this month, im gonna make sure that each week from now onwards will have AT LEAST one date night or special time reserved just for you and me. Lets find ways to have more fun together, to rest together, and to just enjoy each other. Im sure we can do this without much money (i know the joint therapy is gonna be ex, but we are gonna be ok :) ). Looking forward to your birthday week honey, love you so very very much.",
    (
        5,
        "December",
    ): "Happy birthday honey!!! You are the bestest wife, the bestest friend, my love, joy and blessing, and i am so very very grateful and happy that you are my wife and that you are in my wife. I know youve been stressing about your birthday and have been feeling down, but i hope today will be a nice special day for you, where you get to do all the nice things that you wanna do! You are the greatest thing to ever happen to me in my life (aside from receiving the Lord), and i want you to be joyful always. I thank God for your life thus far, and i know that come what may, His faithfulness will continue as you embark on new, weirder, more novel adventures. Rooting for you always my lil bean, love you always, in His name. \n\nYour gift for today is: we are gonna book you an appointment at Studio HHFZ for you to make a nice modern cheongsam top ok (this is the last expensive thing DONT WORRY WE ARE OK LOVE YOU)",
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
