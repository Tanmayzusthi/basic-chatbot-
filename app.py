print("🤖 KaiHealthBot: Hello! I am your simple health assistant.")
print("Type 'exit' anytime to quit.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["exit", "quit", "bye", "stop"]:
        print("🤖 KaiHealthBot: Take care! Stay healthy 💙")
        break

    elif any(word in user for word in ["hello", "hi", "hey"]):
        print("🤖 KaiHealthBot: Hi! How can I help with your health today?")

    elif "fever" in user:
        print("🤖 KaiHealthBot: Drink warm fluids, rest, and take paracetamol if needed. "
              "If fever lasts more than 2 days, see a doctor.")

    elif "cold" in user or "cough" in user:
        print("🤖 KaiHealthBot: Try warm water, steam inhalation, and honey + warm water. "
              "Avoid cold foods. If cough lasts > 1 week, consult doctor.")

    elif "throat" in user:
        print("🤖 KaiHealthBot: Gargle with warm salt water, drink warm fluids, and avoid spicy foods.")

    elif "stomach" in user or "gas" in user:
        print("🤖 KaiHealthBot: Drink warm water, avoid heavy oily foods, and eat light meals. "
              "If pain is severe, seek medical help.")

    elif "headache" in user:
        print("🤖 KaiHealthBot: Drink water, rest your eyes for 15 min, avoid screens. "
              "Dehydration is the #1 cause of headaches.")

    elif "diet" in user:
        print("🤖 KaiHealthBot: Eat high-protein foods (chicken, eggs, fish), "
              "avoid sugar, drink 2-3L water daily, and include fruits/salads.")

    elif "weight" in user or "fat" in user:
        print("🤖 KaiHealthBot: Calorie deficit + 10k steps + high protein = weight loss. "
              "Avoid junk, sugary drinks, and late-night eating.")

    
    elif "gym" in user or "workout" in user:
        print("🤖 KaiHealthBot: Push/Pull/Legs is best for beginners. "
              "Sleep 7–8 hours, eat protein-rich food, and stay consistent.")

    elif "stress" in user or "anxiety" in user:
        print("🤖 KaiHealthBot: Take deep breaths, drink water, go for a 10-min walk, "
              "and avoid overthinking. You’re stronger than you think. 💪")

    elif "sleep" in user:
        print("🤖 KaiHealthBot: Avoid screens 30 min before bed, keep your room dark/cool, "
              "and don’t drink caffeine after 6 PM.")

    elif "water" in user:
        print("🤖 KaiHealthBot: Minimum 2–3 liters daily. If you workout, increase to 3–4 liters.")

    else:
        print("🤖 KaiHealthBot: I’m not fully sure about that. "
              "Try asking about symptoms, diet, fitness, sleep, or stress.")
