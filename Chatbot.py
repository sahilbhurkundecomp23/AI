# Elementary Customer Support Chatbot

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! Welcome to ShopEasy Customer Support. How can I help you?"

    elif "order" in user_input:
        return "You can track your order from the 'My Orders' section."

    elif "return" in user_input:
        return "You can return a product within 7 days of delivery."

    elif "refund" in user_input:
        return "Refunds are processed within 5 to 7 working days."

    elif "payment" in user_input:
        return "We support UPI, debit card, credit card, and net banking."

    elif "delivery" in user_input:
        return "Delivery usually takes 3 to 5 working days."

    elif "contact" in user_input:
        return "You can contact our support team at support@shopeasy.com."

    elif "bye" in user_input or "exit" in user_input:
        return "Thank you for contacting ShopEasy. Have a nice day!"

    else:
        return "Sorry, I did not understand. Please ask about order, return, refund, payment, or delivery."


# Main Program
print("ShopEasy Chatbot")
print("Type 'bye' or 'exit' to stop chatting.")

while True:
    user_input = input("\nYou: ")

    response = chatbot_response(user_input)
    print("Bot:", response)

    if "bye" in user_input.lower() or "exit" in user_input.lower():
        break