import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    [r"(hi|hello|hey)", ["Hello! 👋 How can I assist you today?"]],
    [r"(.*)(your name|who are you)(.*)", ["I'm SupportBot 🤖 — here to help you!"]],
    [r"(.*)(order|status|track)(.*)", ["Please provide your order ID for tracking."]],
    [r"(.*)(refund|return)(.*)", ["You can request a refund in your profile > orders."]],
    [r"(.*)(thank you|thanks)(.*)", ["You're welcome! 😊"]],
    [r"quit", ["Goodbye! Have a great day! 🌟"]],
]

chatbot = Chat(pairs, reflections)

def get_response(user_input):
    response = chatbot.respond(user_input)
    return response if response else "🤔 Sorry, I didn’t quite understand that. Could you please rephrase?"
