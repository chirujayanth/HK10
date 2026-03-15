import streamlit as st

# Title
st.title("🎓 Student Help Desk Chatbot")

st.write("Hello! I am a Student Help Desk Chatbot. Ask me about admissions, courses, fees, exams, library, or contact details.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Function for chatbot response
def get_response(user_input):

    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"

    elif "admission" in user_input:
        return "Admissions are open! You can apply through the official college website or visit the admission office."

    elif "course" in user_input or "courses" in user_input:
        return "We offer BCA, BBA, BCom, and MBA programs."

    elif "fee" in user_input or "fees" in user_input:
        return "Fee details are available at the admissions office or on the college website."

    elif "exam" in user_input or "exams" in user_input:
        return "Exams are conducted at the end of every semester."

    elif "library" in user_input:
        return "The library is open from 9 AM to 6 PM from Monday to Friday."

    elif "contact" in user_input:
        return "You can contact the college office at 9876543210."

    elif "bye" in user_input:
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I didn't understand that. Please ask about admissions, courses, exams, fees, library, or contact."

# User input
user_input = st.chat_input("Type your question here...")

if user_input:
    
    # Save user message
    st.session_state.messages.append(("You", user_input))
    
    # Get bot response
    bot_response = get_response(user_input)
    
    # Save bot response
    st.session_state.messages.append(("Bot", bot_response))

# Display chat history
for sender, message in st.session_state.messages:
    
    if sender == "You":
        st.chat_message("user").write(message)
    else:
        st.chat_message("assistant").write(message)