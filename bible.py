print("🌟 WELCOME TO THE KIDS BIBLE QUIZ! 🌟")
print("Answer the questions by typing the letter of the correct option.\n")

score = 0  # Keep track of correct answers

# List of questions, options, and answers
quiz = [
    {
        "question": "1. What is the first book of the Old Testament?",
        "options": ["A. Genesis", "B. Exodus", "C. Leviticus", "D. Numbers"],
        "answer": "a"
    },
    {
        "question": "2. Who built the ark to survive the flood?",
        "options": ["A. Moses", "B. Noah", "C. Abraham", "D. David"],
        "answer": "b"
    },
    {
        "question": "3. Who was thrown into the lion's den?",
        "options": ["A. Daniel", "B. Jonah", "C. Joseph", "D. Samuel"],
        "answer": "a"
    },
    {
        "question": "4. Who led the Israelites out of Egypt?",
        "options": ["A. Joshua", "B. Moses", "C. Aaron", "D. Caleb"],
        "answer": "b"
    },
    {
        "question": "5. What did David use to defeat Goliath?",
        "options": ["A. Sword", "B. Sling and stone", "C. Spear", "D. Bow and arrow"],
        "answer": "b"
    },
    {
        "question": "6. Who was swallowed by a big fish?",
        "options": ["A. Peter", "B. Jonah", "C. Elijah", "D. Paul"],
        "answer": "b"
    },
    {
        "question": "7. How many days and nights did it rain during the flood?",
        "options": ["A. 20", "B. 30", "C. 40", "D. 50"],
        "answer": "c"
    },
    {
        "question": "8. Who was the mother of Jesus?",
        "options": ["A. Elizabeth", "B. Mary", "C. Martha", "D. Ruth"],
        "answer": "b"
    },
    {
        "question": "9. What is the shortest verse in the Bible?",
        "options": ["A. Jesus wept", "B. Pray without ceasing", "C. God is love", "D. Love your neighbor"],
        "answer": "a"
    },
    {
        "question": "10. Who interpreted Pharaoh’s dreams?",
        "options": ["A. Moses", "B. Joseph", "C. Daniel", "D. Samuel"],
        "answer": "b"
    },
    {
        "question": "11. What did Jesus feed 5000 people with?",
        "options": ["A. Bread and fish", "B. Water and wine", "C. Manna", "D. Olives"],
        "answer": "a"
    },
    {
        "question": "12. Who betrayed Jesus for 30 pieces of silver?",
        "options": ["A. Peter", "B. Judas", "C. John", "D. Thomas"],
        "answer": "b"
    }
]

# Loop through each question
for q in quiz:
    while True:
        print(q["question"])
        for option in q["options"]:
            print(option)
        user_answer = input("Your answer (A/B/C/D): ").strip().lower()
        if user_answer == q["answer"]:
            print("✅ Correct!\n")
            score += 1
            break
        else:
            print("❌ Incorrect, try again.\n")

print(f"🎉 Great job! You got {score} out of {len(quiz)} correct!")