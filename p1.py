# 1. The Knowledge Base (Dictionary with 5+ intents)
responses = {
    "hello": "Hi there! Welcome to the AI desk.",
    "services": "We build AI WhatsApp agents and smart CRMs.",
    "pricing": "Our systems start at 4000 EGP for setup.",
    "time": "Projects usually take 2 to 3 weeks to complete.",
    "contact": "You can reach us on WhatsApp at this number."
}

# 2. The Infinite Loop (The Heartbeat)
while True:
    # 3. Input & Sanitization
    raw_input = input("You: ")
    clean_input = raw_input.lower().strip()
    
    # 4. The Kill Command (Exit Strategy)
    if clean_input == 'exit':
        print("Bot: System shutting down. Goodbye!")
        break
        
    # 5. Intent Matching & Fallback
    reply = responses.get(clean_input, "I do not understand. Please try asking about 'services', 'pricing', or 'time'.")
    print("Bot:", reply)